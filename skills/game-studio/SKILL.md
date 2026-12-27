---
name: game-studio
description: "Ein spielbares Spiel aus einer Idee bauen: Brief statt Blindstart, erster Build im Browser, im Headless-Browser prüfen, dann Feature für Feature wachsen lassen. Arbeitsteilung nach dem Modell von Claude-Code-Game-Studios."
---

# Game Studio — von der Idee zum spielbaren Spiel

Vorbild: `Donchitos/Claude-Code-Game-Studios`, MIT — 49 Agentenrollen, 75 Skills, ein Template-Repo. Diese Fassung übernimmt die **Arbeitsweise**, nicht dessen Hakensystem: die Rollen übernehme ich selbst, Schritt für Schritt.

## Ehrliche Einordnung vorweg

- „Einmal Ja sagen und das Spiel ist auf Steam" ist falsch. Steam verlangt 100 US-Dollar pro Spiel, Identitäts- und Steuerprüfung, Store-Freigabe und eine Build-Prüfung. Neue Entwickler haben zusätzlich Wartefristen. Das wird gesagt, bevor jemand darauf baut.
- 49 Agenten sind 49 spezialisierte Rollen mit Anweisungen, keine 49 Menschen. Das Ergebnis ist ein Prototyp, kein Studio-Release.

## Ablauf

1. **Idee anhören, dann fragen.** Eine Runde, maximal vier Fragen, jeweils mit einer üblichen Antwort, damit „nimm du" funktioniert: Wie soll es sich anfühlen? Wie sieht es aus? Wie schwer? Was ist das Ziel? Bei vagen Ideen („ein Rennspiel") erst zwei, drei Einzeiler-Pitches zur Auswahl.
2. **Einseitiger Brief** als `design/game-brief.md`: die Worte des Nutzers wörtlich, Look, erste Minute, Herausforderung, Features, und ausdrücklich was später kommt. Kurz zeigen, dann bauen — nicht auf Freigabe warten, wenn der Auftrag klar war.
3. **Erster Build** als Browser-Spiel in `prototypes/<name>/`, per Doppelklick startbar. Selbst gezeichnete Figuren (Canvas/SVG), keine Emoji-Kunst, keine Kopie eines bekannten Spiels, nicht trivial leicht.
4. **Prüfen, bevor es übergeben wird.** Headless-Browser: öffnet ohne Fehler, reagiert auf Tastendrücke. Text, der zu klein, überlappend oder außerhalb des Bildes liegt, und einfrierende Bildschirme werden in einer Runde behoben. Jede Zeile des Briefs wird als gebaut, fehlend oder defekt markiert — oder als nicht geprüft.
5. **Änderungen per Zuruf.** Jede Änderung gegen „behalten" und „vermeiden" aus dem Brief prüfen. Nach jeder angenommenen Änderung einen Checkpoint setzen, zu dem zurückgegangen werden kann.
6. **Teilen.** Eine saubere Kopie ohne Arbeitsdateien, bereit für itch.io oder einen Link.
7. **Wachsen.** Wenn es gefällt: echtes Web-Projekt (Vite + TypeScript, Werte in Datendateien, Tests, Build), dann ein Feature pro Sitzung — bauen, prüfen, committen.
8. **Fertig machen.** Vorschlagen, was gestrichen wird, plus Politurliste.

## Engines

| Engine | Wann |
|---|---|
| Web (Canvas/three.js/Phaser/PixiJS) | Standard für den Anfang, läuft überall |
| Godot 4 | wenn klar ist, dass es ein richtiges Spiel wird |
| Unity / Unreal 5 | nur wenn ausdrücklich gewünscht — Build-Kette hier nicht garantiert |

Ohne Engine-Entscheidung zuerst im Browser bauen, spielen, dann entscheiden.

## Arbeitsintensität

Drei Stufen, Standard ist die leichte: **minimal** (kein Design-Dokument nötig, knappe Notizen, ein Review), **standard** (fünf Pflichtabschnitte im GDD), **full** (acht Abschnitte, vollständige QA je Feature). Höher drehen, wenn das Projekt wächst — nicht von Anfang an.

## Was hier gilt

- Kein Claude Code, keine Hooks, kein `/prototype`-Befehl. Ich mache die Rollen selbst: Designer, Programmierer, Tester, Release-Manager.
- Prüfen heißt wirklich prüfen: Seite im Browser öffnen, Konsole lesen, Tasten drücken. Nicht „sieht gut aus" behaupten.
- Der Nutzer spielt am Ende. In der Übergabe steht, was geprüft wurde, was offen ist und was geraten war.
- Wenn ein Spiel als Video oder Trailer gebraucht wird: `hyperframes` für Motion Graphics, `video-schnell` für gesprochene Fassung.

## Melden

Was gebaut wurde, wo es liegt, wie man es startet, was geprüft wurde und was nicht. Drei bis fünf Zeilen.
