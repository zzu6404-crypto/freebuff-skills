---
name: console-port
description: "PlayStation-2-Spiel auf PC portieren: PS2Recomp übersetzt den Maschinencode in C++, die elfteilige Skill-Sammlung console-skill führt durch Reverse Engineering, Backend, Grafik, Sound, Controller und Mods. Gilt bei „PS2-Spiel nachbauen/portieren\"."
---

# PS2-Spiel auf den PC portieren (console-skill)

Quelle: `Jakeschincariol/console-skill`, MIT, 11 Skills, reine Python-Werkzeuge ohne Installation. Maschinenkern: `ran-j/PS2Recomp`. Methode ursprünglich `hkmodd/ps2-recomp-Agent-SKILL`.

## Was das wirklich ist — vorher klar sagen

**Kein Emulator und kein Ein-Klick-Klon.** PS2Recomp übersetzt den MIPS-Maschinencode des Spiels in C++ und kompiliert daraus ein natives Programm. Von „es kompiliert" bis „es spielt sich" sind es Wochen: Absturzlogs lesen, Funktionen in Ghidra finden, fehlende Konsolenteile in C++ schreiben. Wer „klon mir mal schnell GTA" erwartet, bekommt eine ehrliche Einordnung, keinen Fortschrittsbalken, der nicht kommt. Viele Spiele booten noch gar nicht.

## Rechtlicher Rahmen — nicht verhandelbar

Nur Spiele, die der Nutzer **besitzt**, von **eigener Disc** mit **eigenem Laufwerk** ausgelesen. Keine ISOs, ELFs oder BIOS-Dateien herunterladen, nicht danach suchen, nicht dabei helfen. Nichts vom Spiel wird veröffentlicht: Disc-Image, ELF, Texturen, Audio, Leveldaten und der rekompilierte C++-Code bleiben auf dem Rechner. Geteilt werden nur Patches, Overrides und eigene Assets.

## Voraussetzungen

| Was | Wofür |
|---|---|
| Eigene PS2-Disc + DVD-Laufwerk | ISO selbst auslesen |
| `PS2Recomp`, geklont und gebaut | Recompiler und Runtime (CMake ≥ 3.20, C++20) |
| Ghidra + „EmotionEngine Reloaded" | jede Funktion der ELF abbilden |
| PCSX2 (optional) | Patches testen, Original gegen Port vergleichen |
| Python ≥ 3.8 | alle Werkzeuge, nichts zu installieren |

## Einrichten

```
git clone https://github.com/Jakeschincariol/console-skill
cp -r console-skill/console-* ./skills/     # oder direkt aus dem Repo arbeiten
```

Die Werkzeuge laufen aus dem Repo heraus: `python3 console-reverse/iso.py …`. Alles landet in einem Ordner `console/` im Arbeitsverzeichnis.

## Die elf Rollen und ihre Reihenfolge

1. `console-reverse` — Disc öffnen, `SYSTEM.CNF` lesen, Boot-ELF holen, Serial/Region/beide CRCs fingerprinten, in Ghidra abbilden, PS2Recomp-Config schreiben, rekompilieren, bauen. Legt `console/STATE.md` (Gedächtnis des Ports) und `console/design.md` (wie das Spiel funktioniert) an. **Immer zuerst.**
2. `console-backend` — Syscalls, Kernel-Stubs, Datei- und Disc-I/O, IOP. Macht aus „unimplemented stub" und „syscall TODO" eine priorisierte Liste und arbeitet sie ab.
3. `console-tester` — startet den Port mit hartem Timeout, liest das Log, rankt Abstürze, prüft auf Regressionen. Der Backend↔Tester-Zyklus ist der Großteil der Arbeit.
4. `console-controller` — DualSense, Xbox, Switch Pro, Tastatur, Touch; Layout als Code in der Runtime.
5. `console-graphics` — Texturen dumpen (TIM2), ersetzen, Widescreen-Fix finden, DMA/VIF/GIF-Pakete untersuchen.
6. `console-sound` — VAG-Audio rippen und eigene Musik zurückschreiben.
7. `console-physics` — Zahlen für Tempo, Gravitation, Grip, Sprunghöhe, Framerate finden und stimmen.
8. `console-levels` — Datenarchive der Level kartieren, entpacken, Änderungen einsetzen.
9. `console-mod` — Änderung in normaler Sprache oder vorhandener `.pnach`-Patch wird zu Instruktions-Patches und einem Override-Modul, das die Originaldateien nie anfasst.
10. `console-saves` — Memory-Card-Spielstände übernehmen, sichern, konfliktfrei synchronisieren.
11. `console-anywhere` — Builds für Windows, macOS, Linux, Steam Deck, Android, PS Vita packen; verweigert das Verpacken von Spieldateien.

Jeder Skill liest und schreibt `console/STATE.md` — dadurch ist ein Abbruch über Tage unproblematisch.

## Werkzeugbeispiele

```
python3 console-reverse/iso.py boot game.iso
python3 console-reverse/elf.py info console/disc/SLUS_203.12
python3 console-tester/triage.py scan console/runs/latest.log --map console/functions.csv
python3 console-backend/stubs.py scan console/runs/latest.log --repo ../PS2Recomp
python3 console-physics/tune.py scan console/disc/SLUS_203.12 --value 9.8
python3 console-anywhere/targets.py package --runner out/release/ps2xRuntime/ps2EntryRunner --target linux --out console/dist
```

Alle Werkzeuge haben `--help`, meist `--json`; Exit-Codes 0 ok, 1 Aufmerksamkeit nötig, 2 falsche Eingabe.

## Grenzen in dieser Umgebung

- Kein DVD-Laufwerk, kein Zugriff auf den Rechner des Nutzers. Startpunkt ist ein ISO, das er **selbst** erstellt und in den Chat-Ordner legt. Fehlt es: sagen, wie er es unter Windows/macOS/Linux mit eigenem Laufwerk ausliest, und bis dahin nichts versprechen.
- Wochen Rechenzeit lassen sich hier nicht am Stück erledigen. Sinnvoll ist ein klar begrenzter Auftrag: „Boot-ELF extrahieren, fingerprinten, Funktionsliste erzeugen, erste Stub-Liste" — nicht „das Spiel fertig portieren".
- Ghidra läuft headless (`analyzeHeadless`), die Bedienung in der GUI gibt es hier nicht.

## Melden

Welcher Schritt gelaufen ist, welche Zahlen herauskamen (Serial, Region, CRC, Anzahl Funktionen, Anzahl offener Stubs), was der nächste konkrete Schritt ist. Keine Fortschrittsversprechen ohne Messung.
