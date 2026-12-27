---
name: spiel-gefuehl
description: "Spielgefühl reparieren, wenn etwas schwammig, träge, kraftlos oder billig wirkt: erst ein Scan-Programm über den Spielordner laufen lassen, das fehlende Handgriffe mit Datei und Zeile findet, dann in fester Reihenfolge reparieren (Kontrolle vor Politur), mit Startwerten für Coyote-Time, Sprung-Puffer, Hit-Stop, Shake und Tonhöhe."
---

# Spielgefühl reparieren

Reihenfolge ist Gesetz: **Kontrolle vor Politur.** Effekte über eine schwammige Steuerung zu legen macht es schlimmer.

## 0. Erst messen, nicht raten
Das Prüfprogramm liegt als Ressource `scan.py` bei:
1. `cloud_read_skill(name="spiel-gefuehl", resource="scan.py")`
2. nach `files/tools/scan.py` schreiben
3. `python3 files/tools/scan.py spiel/ --out spiel/GEFUEHL-BERICHT.md`

Es sucht in HTML/JS/TS nach Animationsschleife, festen Zeitschritten, Eingabe, Coyote-Time, Sprung-Puffer, variablem Springen, Hit-Stop, Shake, Partikeln, Tonhöhe, Easing, Sound und UI-Rückmeldung — und nennt Datei und Zeile. Was fehlt, steht im Bericht mit Begründung.

## 1. Kontrolle zuerst
- **Eingabe im nächsten Frame**: kein Warten auf Tastendruck-Ende, keine Timer für Bewegung.
- **Feste Zeitschritte** (1/60) mit Akkumulator, gerendert wird dazwischen.
- **Coyote-Time 100 ms**: 0,1 s nach Verlassen des Randes noch springen dürfen.
- **Sprung-Puffer 120 ms**: früh gedrückt zählt bei der Landung.
- **Variables Springen**: Loslassen kürzt den Steigflug (`vy *= 0.45`).
- **Beschleunigung statt Sofortgeschwindigkeit**, Luftkontrolle schwächer als am Boden.

## 2. Dann Einschlag
- **Hit-Stop 40–80 ms** bei Treffern, länger bei schweren.
- **Screenshake über Trauma**: `trauma += 0.3`, pro Frame `trauma *= 0.9`, Versatz `trauma²`.
- **Squash & Stretch**: beim Absprung lang, bei Landung breit, Rückkehr in ~120 ms.

## 3. Dann Ton
- Tonhöhe je Treffer um ±5 % variieren (`playbackRate`), sonst klingt jeder Treffer gleich.
- Kein Ton = halbfertig. Ein einzelner Klick reicht schon.

## 4. Immer
- **Bewegung reduzieren**: Schalter, der Shake und Blitze abschaltet.
- Werte nicht raten: im Testraum drehen, notieren, was besser wurde.

## 5. Was dieses Skill nicht kann
Ob es sich gut anfühlt, entscheidet nur der Spieler. Nach jeder Änderung: drei Dinge nennen, die er ausprobieren soll, sein Feedback wörtlich notieren, dann weiterdrehen. Keine Freigabe erfinden.
