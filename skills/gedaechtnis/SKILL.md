---
name: gedaechtnis
description: "Gedächtnis über Chats hinweg, als Ersatz für claude-mem: bei Chatbeginn die Notizen lesen, am Ende einer Sitzung fortschreiben. Enthält memory.md mit dem, was über den Nutzer und seine Projekte bekannt ist."
---

# Gedächtnis

Ersatz für `thedotmack/claude-mem`. Das Original läuft als Plugin mit Hooks, Hintergrund-Worker und SQLite auf dem eigenen Rechner und schreibt automatisch mit. Das gibt es hier nicht. Was hier geht: dieses Skill ist der Speicher. Es bleibt über Chats und Geräte erhalten, weil es in deinem Konto liegt.

## Bei jedem Chatbeginn

Lies `memory.md` (Ressource dieses Skills), bevor du antwortest. Besonders, wenn der Nutzer „wie letztes Mal", „das Projekt von gestern" oder „du weißt doch" sagt. Wenn dort etwas steht, benutze es — nicht neu fragen.

## Wann geschrieben wird

- **Sofort**, wenn der Nutzer eine Entscheidung trifft, die später zählt: ein Projektname, ein Geschmacksurteil („das Blau ist falsch"), ein „so nicht noch mal".
- **Am Ende** einer Sitzung, in der etwas gebaut, verworfen oder gelernt wurde: drei bis fünf Zeilen, datiert.
- **Nie** mitten in der Arbeit ausführlich — erst arbeiten, dann eine Zeile.

## Was hineingehört

- Wer der Nutzer ist: Sprache, Ton, was ihn nervt, wie er Entscheidungen trifft.
- Projekte: Name, Stand, wo es liegt, was als Nächstes dran ist.
- Fehler, die schon einmal passiert sind — damit sie nicht wieder passieren. Das ist der wertvollste Teil.
- Offene Fragen, die auf ihn warten.

Nicht hinein: Passwörter, Schlüssel, lange Codeblöcke, Zusammenfassungen von Dingen, die in Dateien stehen.

## Format

Oben ein kurzer Index (max. 15 Zeilen, das ist die Ebene, die du immer liest). Darunter die Einträge, neueste zuerst, jede Zeile mit Datum:

```
- 2026-11-19 — Spiel „Drift": er will das Fahrgefühl zuerst, Grafik später.
```

Wenn `memory.md` über etwa 150 Zeilen wächst: alte, erledigte Einträge zusammenfassen oder streichen. Ein Gedächtnis, das alles behält, ist so nutzlos wie keins.

## Wie gespeichert wird

`cloud_manage_skills` mit `action: "save"`, gleicher Name, `files: [{path: "memory.md", contents: ...}]` mit dem vollständigen neuen Inhalt. Vorher den alten Inhalt lesen (`cloud_read_skill` mit `resource: "memory.md"`), nie blind überschreiben. Das löst ein Erlauben-Fenster aus — deshalb sammle Änderungen und speichere einmal, nicht nach jeder Zeile.

## Ehrlich dazu

Das ist kein automatisches Mitschreiben. Es hängt daran, dass ich es tue. Wenn der Nutzer das echte claude-mem will — automatisch, mit Suche über die ganze Historie — braucht er Claude Code auf seinem Rechner und `npx claude-mem install`. Sag das, statt so zu tun, als wäre es hier eingebaut.
