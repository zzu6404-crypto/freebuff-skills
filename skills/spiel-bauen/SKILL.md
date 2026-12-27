---
name: spiel-bauen
description: "Ein Spiel so bauen, dass es kein Tech-Demo wird: erst ein spielbarer Testraum mit Reglern erzeugen (Sprung, Schwerkraft, Tempo live drehbar plus Debug-Anzeige), der Nutzer spielt, Feedback wörtlich notieren, justieren, erst dann die nächste Mechanik."
---

# Spiel bauen, das sich nicht wie eine Demo anfühlt

Der Grund, warum Spiele nach Tech-Demo aussehen: alles auf einmal bauen, nie selbst spielen, zu großer Umfang, zu dünner Auftrag. Diese Reihenfolge verhindert das.

## 1. Ein Satz Auftrag, dann bauen
Ziel in einem Satz, und **eine** Mechanik. Nicht drei. Der Rest kommt später, wenn die eine Spaß macht.

## 2. Testraum mit Reglern statt Spiel
Das Werkzeug liegt als Ressource `gym.py` bei:
1. `cloud_read_skill(name="spiel-bauen", resource="gym.py")`
2. nach `files/tools/gym.py` schreiben
3. `python3 files/tools/gym.py spiel/gym --name "Sprung"`

Erzeugt `spiel/gym/index.html`: Figur, Plattformen, feste Zeitschritte, Coyote-Time, Sprung-Puffer, variables Springen, Debug-Anzeige (fps, vx, vy, Boden, Puffer) und Schieberegler für Tempo, Beschleunigung, Schwerkraft, Sprunghöhe, Kürzung, Coyote, Puffer. Kein Menü, keine Story, keine Punkte. Nur die Mechanik.

## 3. Selbst spielen lassen
Dev-Server starten, `cloud_show_dev_server`, und **drei bis fünf Dinge nennen, die er ausprobieren soll** („dreimal kurz hintereinander springen", „im letzten Moment vor der Landung drücken", „vom Rand springen"). Er spielt, ich nicht.

## 4. Feedback wörtlich
In `spiel/GEFUEHL.md` schreiben, was er sagt — seine Worte, nicht meine Zusammenfassung, mit Datum und den Reglerwerten. Erst danach ändern.

## 5. Justieren, dann wachsen
Nur diese eine Mechanik drehen, bis er sagt, es fühlt sich gut an. Erst dann die zweite Mechanik im selben Testraum. Jede Stufe ein eigener Zustand, damit man zurück kann.

## 6. Ablage
- `spiel/index.html` — das Spiel
- `spiel/gym/index.html` — Testraum
- `spiel/NOTIZEN.md` — was gebaut ist, was fehlt
- `spiel/GEFUEHL.md` — Feedback wörtlich, mit Datum

## 7. Ehrlich bleiben
Kein „fühlt sich gut an", das ich nicht von ihm gehört habe. Kein Umfang, den ein Testlauf nicht trägt. Lieber eine Mechanik, die sitzt.
