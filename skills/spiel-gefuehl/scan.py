#!/usr/bin/env python3
"""scan.py - Spielgefuehl-Luecken in einem Browser-Spiel finden.

    python3 scan.py spiel/            # Bericht auf der Konsole
    python3 scan.py spiel/ --out spiel/GEFUEHL-BERICHT.md

Sucht nach den Handgriffen, die ein Spiel lebendig machen, und nennt
Datei und Zeile. Ersetzt kein Spielen: es findet nur, was fehlt.
"""
import argparse
import os
import re
import sys

EXT = (".html", ".htm", ".js", ".mjs", ".cjs", ".ts", ".jsx", ".tsx")
SKIP = ("node_modules", ".git", "dist", "build", ".next")

MARKER = {
    "Animationsschleife": ["requestAnimationFrame"],
    "Feste Zeitschritte": ["accumulator", "fixedStep", "FIXED_DT", "fixed_dt"],
    "Eingabe": ["keydown", "keyup", "pointerdown", "touchstart"],
    "Coyote-Time (100 ms)": ["coyote", "Coyote", "graceJump"],
    "Sprung-Puffer (120 ms)": ["jumpBuffer", "bufferJump", "jump_buffer", "bufferTime"],
    "Variables Springen": ["jumpCut", "variableJump", "releaseJump", "cutJump"],
    "Hit-Stop (40-80 ms)": ["hitstop", "hitStop", "hit_stop", "freezeFrame"],
    "Screenshake / Trauma": ["trauma", "screenShake", "shake"],
    "Partikel": ["particle", "Particle", "emit("],
    "Tonhoehe variiert": ["playbackRate", "detune", "pitch"],
    "Easing / Glaettung": ["easeOut", "easeIn", "easing", "lerp"],
    "Sound ueberhaupt": ["AudioContext", "new Audio", "howler", "Howl"],
    "UI-Rueckmeldung": ["active", "scale(0.9", "scale(0.98"],
}

GAPS = {
    "Coyote-Time (100 ms)": "Rand verlassen und trotzdem noch springen - ohne das wirkt jeder Absturz unfair.",
    "Sprung-Puffer (120 ms)": "Frueh druecken und bei der Landung springen - ohne das wirkt die Steuerung tot.",
    "Variables Springen": "Loslassen kuerzt den Sprung - ohne das fehlt Kontrolle.",
    "Hit-Stop (40-80 ms)": "Treffer muss sich anfuehlen wie ein Treffer.",
    "Screenshake / Trauma": "Kamera-Stups bei Einschlag, mit Aus-Schalter.",
    "Partikel": "Sichtbare Spur von Bewegung und Aufprall.",
    "Tonhoehe variiert": "Gleicher Sound bei jedem Treffer klingt billig - +-5 % Tonhoehe.",
    "Sound ueberhaupt": "Ohne Ton wirkt jedes Spiel halbfertig.",
}


def files(root):
    for base, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith(".")]
        for n in names:
            if n.lower().endswith(EXT):
                yield os.path.join(base, n)


def main():
    ap = argparse.ArgumentParser(description="Spielgefuehl-Luecken finden")
    ap.add_argument("root", help="Projektordner des Spiels")
    ap.add_argument("--out", help="Bericht als Markdown hierhin schreiben")
    args = ap.parse_args()

    if not os.path.isdir(args.root):
        print("Kein Ordner: %s" % args.root)
        return 1

    hits = {k: [] for k in MARKER}
    engines = set()
    counted = 0
    for path in files(args.root):
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()
        except OSError:
            continue
        counted += 1
        low = text.lower()
        for eng in ("canvas", "phaser", "pixi", "three.js", "kaboom", "p5.js"):
            if eng in low:
                engines.add(eng)
        for label, pats in MARKER.items():
            for pat in pats:
                for m in re.finditer(re.escape(pat), text):
                    line = text.count("\n", 0, m.start()) + 1
                    hits[label].append((os.path.relpath(path, args.root), line, pat))

    if counted == 0:
        print("Keine Spiel-Dateien gefunden in %s" % args.root)
        return 1

    key_order = list(MARKER)
    lines = []
    lines.append("# Spielgefuehl-Bericht")
    lines.append("")
    lines.append("Geprueft: %d Dateien in `%s`" % (counted, args.root))
    lines.append("Erkannt: %s" % (", ".join(sorted(engines)) if engines else "keine Engine-Signatur"))
    lines.append("")
    lines.append("## Was da ist")
    lines.append("")
    lines.append("| Handgriff | Treffer | Stelle |")
    lines.append("|---|---|---|")
    for label in key_order:
        got = hits[label]
        if got:
            place = ", ".join("%s:%d" % (f, l) for f, l, _ in got[:3])
            lines.append("| %s | %d | %s |" % (label, len(got), place))
    lines.append("")
    lines.append("## Was fehlt")
    lines.append("")
    missing = [l for l in key_order if not hits[l] and l in GAPS]
    if not missing:
        lines.append("Nichts Offensichtliches. Dann liegt es am Feintuning, nicht an fehlenden Teilen.")
    else:
        for label in missing:
            lines.append("- **%s** - %s" % (label, GAPS[label]))
    lines.append("")
    lines.append("## Reihenfolge fuer die Reparatur")
    lines.append("")
    lines.append("1. Eingabe und Latenz: reagiert die Figur im naechsten Frame?")
    lines.append("2. Coyote-Time, dann Sprung-Puffer, dann variables Springen.")
    lines.append("3. Erst danach Effekte: Hit-Stop, Shake, Partikel, Tonhoehe.")
    lines.append("4. Zum Schluss ein Schalter 'Bewegung reduzieren'.")
    lines.append("")
    lines.append("Alle Zahlen sind Startwerte zum Drehen, keine Wahrheiten.")
    lines.append("Ob es sich gut anfuehlt, kann nur der Spieler sagen.")

    report = "\n".join(lines)
    print(report)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(report + "\n")
        print("\nGeschrieben: %s" % args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
