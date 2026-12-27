---
name: nacht-betrieb
description: "Unbeaufsichtigt arbeiten mit verdientem Vertrauen: Aufgaben als Tickets, ein Programm führt das Vertrauenskonto pro Aufgabentyp (20 Läufe und 95 Prozent Trefferquote für Alleinbetrieb), frische Prüfkopie testet, ein Befehl entscheidet fertig. Gilt bei „über Nacht allein weiterarbeiten\", „ich geh weg, mach das fertig\"."
---

# Unbeaufsichtigt arbeiten, ohne dass es schiefgeht

Vertrauen wird verdient, nicht behauptet. Und hier gilt die ehrliche Grenze vorweg: In dieser Umgebung läuft nichts weiter, wenn der Chat zu ist. Das Muster ist trotzdem nützlich — für lange Sitzungen, für wiederkehrende Aufgaben und als Ablage.

## 1. Aufgabe als Ticket
Vor dem Laufen eine Datei `agent-os/tickets/T-01.md`:
```
# T-01
Ziel:      ein Satz, prüfbar
Fertig wenn: ein Befehl, der 0 zurückgibt
Nicht dabei: was ausdrücklich nicht gemacht wird
Prüfkopie:  frischer Ordner, keine alten Dateien
```
Ein Ticket ohne prüfbaren „fertig"-Befehl ist kein Ticket.

## 2. Vertrauenskonto führen
Das Programm liegt als Ressource `trust.py` bei:
1. `cloud_read_skill(name="nacht-betrieb", resource="trust.py")`
2. nach `files/tools/trust.py` schreiben
3. `python3 files/tools/trust.py init`
4. Nach jedem Lauf: `python3 files/tools/trust.py record "doku-schreiben" pass` (oder `fail`)
5. Anzeigen: `python3 files/tools/trust.py render`

Ablage: `agent-os/trust.tsv`. Stufen:
- **watch** — unter 10 Läufen oder Quote unter 90 %: alles vorlegen.
- **review** — ab 10 Läufen und 90 %: entwerfen, Mensch nickt.
- **auto** — ab 20 Läufen und 95 %: allein laufen lassen.

Neue Aufgabentypen starten immer auf watch. Ein Fehlschlag zählt voll, auch wenn er „nur einmal" war.

## 3. Prüfkopie, nicht Vertrauen
Erst die Arbeit in einem frischen Ordner nachbauen, dann den fertig-Befehl dort laufen lassen. Was nur im alten Zustand grün ist, ist nicht fertig.

## 4. Ein Befehl entscheidet
`verify.sh` im Projekt: baut, prüft, gibt 0 oder nicht. Kein „sieht gut aus" von mir.

## 5. Bericht am Ende
Was gemacht, was geprüft (mit Befehl und Ergebnis), was offen, was nicht geprüft werden konnte. Nichts als bestanden melden, was nicht lief.

## 6. Was hier nicht geht
Kein Prozess über das Chat-Ende hinaus, kein Zeitplan, kein Aufwachen bei Ereignissen. Wenn ich unbeaufsichtigt arbeiten soll, muss der Chat offen bleiben — das vorher sagen, nicht hinterher.
