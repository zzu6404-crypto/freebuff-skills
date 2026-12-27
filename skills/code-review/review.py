#!/usr/bin/env python3
"""review.py - Die mechanische Vorpruefung einer Codepruefung.

    python3 review.py .                    # Bericht auf der Konsole
    python3 review.py src/ --out REVIEW.md
    python3 review.py . --only kritisch

Findet, was ein Mensch beim Ueberfliegen uebersieht: Geheimnisse im Code,
eval, SQL-Zusammbau, XSS, verschluckte Fehler, abgeschaltete Tests.
Urteilt nicht ueber Design - das bleibt der zweite Durchgang.
"""
import argparse
import os
import re
import sys

EXT = (".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".go", ".rb",
       ".php", ".java", ".cs", ".sh", ".sql", ".html", ".env.example")
SKIP = {"node_modules", ".git", "dist", "build", ".next", "venv", ".venv",
        "__pycache__", "vendor", "target", "coverage"}

# (id, regex, schwere, kategorie, was zu tun ist)
RULES = [
    ("secret", r"(?i)(api[_-]?key|secret|token|passw(or)?d)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]",
     "kritisch", "Sicherheit", "Geheimnis im Code: in eine Umgebungsvariable, Wert rotieren."),
    ("private-key", r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----",
     "kritisch", "Sicherheit", "Privater Schluessel im Repo: sofort entfernen und neu erzeugen."),
    ("eval", r"\beval\s*\(|new\s+Function\s*\(",
     "kritisch", "Sicherheit", "eval/Function fuehrt beliebigen Code aus: durch Parser oder Mapping ersetzen."),
    ("shell", r"shell\s*=\s*True|os\.system\s*\(|child_process\.exec\(",
     "hoch", "Sicherheit", "Shell-Aufruf mit zusammengebautem Text: Argumentliste statt String."),
    ("sql-concat", r"(?i)(select|insert|update|delete)[^;]{0,80}([\"']\s*\+|\+\s*[\"']|%\s*\(|\.format\(|f[\"'])",
     "kritisch", "Sicherheit", "SQL aus Text zusammengebaut: Parameter verwenden, nie Strings."),
    ("xss", r"innerHTML\s*=|dangerouslySetInnerHTML|document\.write\s*\(",
     "hoch", "Sicherheit", "Ungeprueftes HTML: textContent oder Sanitizer benutzen."),
    ("tls-off", r"verify\s*=\s*False|rejectUnauthorized\s*:\s*false|InsecureSkipVerify\s*:\s*true",
     "kritisch", "Sicherheit", "Zertifikatspruefung abgeschaltet: wieder einschalten."),
    ("pickle", r"pickle\.loads?\s*\(|yaml\.load\s*\((?!.*Loader)",
     "hoch", "Sicherheit", "Unsicheres Einlesen: yaml.safe_load, kein pickle aus fremden Quellen."),
    ("http", r"http://(?!localhost|127\.0\.0\.1)",
     "mittel", "Sicherheit", "Unverschluesselte Adresse: https verwenden."),
    ("swallow", r"except\s*:\s*(pass|\.\.\.)|except\s+Exception\s*:\s*(pass|\.\.\.)|catch\s*(\([^)]*\))?\s*\{\s*\}",
     "hoch", "Korrektheit", "Fehler wird verschluckt: mindestens protokollieren oder weiterreichen."),
    ("test-off", r"\.only\s*\(|xit\s*\(|xdescribe\s*\(|@pytest\.mark\.skip|\.skip\s*\(",
     "hoch", "Tests", "Test abgeschaltet: wieder einschalten oder loeschen, nicht liegen lassen."),
    ("debug-on", r"(?i)(debug\s*=\s*True|DEBUG\s*=\s*True|app\.run\([^)]*debug\s*=\s*True)",
     "hoch", "Betrieb", "Debug-Modus an: in Produktion aus."),
    ("todo", r"\b(TODO|FIXME|XXX|HACK)\b",
     "niedrig", "Wartbarkeit", "Offener Merker: Ticket daraus machen oder entfernen."),
    ("log", r"\bconsole\.log\s*\(|\bprint\s*\(",
     "niedrig", "Wartbarkeit", "Streu-Ausgabe: im Code belassen oder durch Logger ersetzen."),
    ("weak-random", r"\brandom\.(random|randint|choice)\s*\(", 
     "mittel", "Sicherheit", "Zufall ist hier nicht sicher: secrets verwenden."),
    ("long-line", r"^.{161,}$",
     "niedrig", "Lesbarkeit", "Sehr lange Zeile: umbrechen."),
]

SEV_ORDER = {"kritisch": 0, "hoch": 1, "mittel": 2, "niedrig": 3}

# Muster ueber mehrere Zeilen: verschluckte Fehler stehen fast immer auf zwei Zeilen.
BLOCK_RULES = [
    ("swallow", re.compile(r"except[^\n]{0,40}:[^\n]{0,20}\n\s*(pass|\.\.\.)\b"),
     "hoch", "Korrektheit", "Fehler wird verschluckt: mindestens protokollieren oder weiterreichen."),
    ("swallow", re.compile(r"catch\s*(\([^)]*\))?\s*\{\s*(\/\/[^\n]*)?\s*\}"),
     "hoch", "Korrektheit", "Fehler wird verschluckt: mindestens protokollieren oder weiterreichen."),
    ("bare-except", re.compile(r"except\s*:\s*\n"),
     "mittel", "Korrektheit", "Pauschales except: nur den erwarteten Fehler abfangen."),
]


def files(root):
    for base, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith(".git")]
        for n in names:
            if n.endswith(EXT) or n == "Dockerfile":
                yield os.path.join(base, n)


def scan_text(rel, text, only=None):
    """Einzelne Datei pruefen: zeilenweise Regeln plus mehrzeilige Muster."""
    hits = []
    lines = text.splitlines()
    for i, line in enumerate(lines, 1):
        if len(line) > 400:
            continue  # Minified/Datenzeilen ignorieren
        for rid, pat, sev, cat, msg in RULES:
            if only and sev != only:
                continue
            if re.search(pat, line):
                hits.append((SEV_ORDER[sev], rid, sev, cat, rel, i, msg, line.strip()[:110]))
    for rid, pat, sev, cat, msg in BLOCK_RULES:
        if only and sev != only:
            continue
        for m in pat.finditer(text):
            line_no = text.count("\n", 0, m.start()) + 1
            snippet = text[m.start():m.end()].replace("\n", " ").strip()[:110]
            hits.append((SEV_ORDER[sev], rid, sev, cat, rel, line_no, msg, snippet))
    return hits


def scan(root, only=None):
    hits = []
    big = []
    count = 0
    for path in files(root):
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()
        except OSError:
            continue
        count += 1
        rel = os.path.relpath(path, root)
        lines = text.splitlines()
        if len(lines) > 600:
            big.append((rel, len(lines)))
        hits.extend(scan_text(rel, text, only))
    return hits, big, count


def report(root, hits, big, count):
    out = ["# Code-Pruefung: %s" % os.path.abspath(root), ""]
    out.append("Geprueft: %d Dateien. Mechanischer Durchgang, kein Ersatz fuer das Lesen." % count)
    out.append("")

    crit = [h for h in hits if h[2] == "kritisch"]
    other = [h for h in hits if h[2] != "kritisch"]

    out.append("## Kritisch")
    if not crit:
        out.append("Nichts gefunden. Heisst nicht, dass nichts da ist.")
    else:
        out.append("| # | Datei | Zeile | Befund | Regel |")
        out.append("|---|---|---|---|---|")
        for i, h in enumerate(sorted(crit), 1):
            out.append("| %d | %s | %d | %s | %s |" % (i, h[4], h[5], h[6], h[1]))
        out.append("")
        out.append("Beispiele:")
        seen = set()
        for h in sorted(crit):
            if h[1] in seen:
                continue
            seen.add(h[1])
            out.append("```")
            out.append("%s:%d  %s" % (h[4], h[5], h[7]))
            out.append("```")
    out.append("")

    out.append("## Weitere Befunde")
    if not other:
        out.append("Keine.")
    else:
        out.append("| Datei | Zeile | Schwere | Kategorie | Befund |")
        out.append("|---|---|---|---|---|")
        for h in sorted(other)[:80]:
            out.append("| %s | %d | %s | %s | %s |" % (h[4], h[5], h[2], h[3], h[6]))
        rest = len(other) - 80
        if rest > 0:
            out.append("")
            out.append("... und %d weitere." % rest)
    out.append("")

    if big:
        out.append("## Grosse Dateien")
        for rel, n in sorted(big, key=lambda x: -x[1])[:10]:
            out.append("- %s (%d Zeilen) - aufteilen?" % (rel, n))
        out.append("")

    out.append("## Was jetzt zu tun ist")
    out.append("1. Kritisch zuerst, jede Zeile einzeln ansehen - nicht blind ersetzen.")
    out.append("2. Danach die zweite Runde: Absicht, Randfaelle, Fehlerwege, Tests.")
    out.append("3. Urteil am Ende: freigeben, Aenderungen verlangen oder besprechen.")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Mechanische Vorpruefung von Code")
    ap.add_argument("root", nargs="?", default=".", help="Ordner oder Datei")
    ap.add_argument("--out", help="Bericht als Markdown schreiben")
    ap.add_argument("--only", choices=list(SEV_ORDER), help="nur diese Schwere")
    args = ap.parse_args()

    if not os.path.exists(args.root):
        print("Nicht da: %s" % args.root)
        return 1

    if os.path.isfile(args.root):
        try:
            with open(args.root, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()
        except OSError as e:
            print("Nicht lesbar: %s" % e)
            return 1
        hits = scan_text(os.path.basename(args.root), text, args.only)
        big = []
        count = 1
    else:
        hits, big, count = scan(args.root, args.only)

    text = report(args.root, hits, big, count)
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print("\nGeschrieben: %s" % args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
