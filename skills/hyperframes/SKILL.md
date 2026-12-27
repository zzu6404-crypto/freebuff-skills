---
name: hyperframes
description: "HTML wird Video: mit HyperFrames (heygen-com/hyperframes, Apache-2.0) Motion-Graphics, Reels, Titel, Captions und Overlays bauen und zu MP4 rendern. Zuerst lesen, wenn ein Video nicht aus vorgerenderten Szenen, sondern aus animiertem HTML entstehen soll."
---

# HyperFrames — HTML rein, MP4 raus

Quelle: `heygen-com/hyperframes`, Apache-2.0, offizieller Skill `/hyperframes`. Diese Fassung ist auf die hiesige Umgebung angepasst. Werkzeug: HyperFrames rendert HTML/CSS/JS, indem es eine pausierte Timeline Bild für Bild abfährt — deterministisch, gleiche Eingabe ergibt gleiche Datei.

## Wann dieser Skill gilt

Wenn ein Video aus **animiertem HTML** entstehen soll: Motion Graphics, kinetische Typo, Titel, Captions, Overlays, Zahlen- und Diagramm-Animation, Produkt-Intro, Erklär-Clip. Nicht für gesprochene Erklärvideos mit vorhandenen Szenen — dafür gilt `video-schnell`. Beide dürfen zusammen gelten: HyperFrames baut das Bild, `videos-app` liefert aus.

## Einmal einrichten

1. **Node ≥ 22** prüfen: `node -v`. Drunter: nicht raten, sondern melden.
2. **FFmpeg**: System-FFmpeg nur, wenn vorhanden. Sonst den Weg aus `video-schnell` nehmen (statischer Build in `<projekt>/bin`, `PATH` setzen) oder `imageio-ffmpeg` und dessen Verzeichnis auf den `PATH` legen — HyperFrames sucht `ffmpeg` im Pfad.
3. **Chrome/Chromium** für die Aufnahme. Startet es nicht (Exit 127), fehlen `libnss3` und `libnspr4`; wie in `video-schnell` per `.deb` entpacken und `LD_LIBRARY_PATH` setzen.
4. **Skills des Tools** (optional, bringt Referenzdateien): `npx hyperframes skills update` im Projektordner. Ohne diesen Schritt funktioniert der Vertrag unten trotzdem — er steht hier vollständig.
5. **Wichtig für den ersten Lauf:** einen Kurztest rendern (2 s, eine Szene), bevor eine lange Komposition gebaut wird. So fallen fehlende Chrome-Bibliotheken in zwei Minuten auf statt nach zwanzig.

## Projekt anlegen und rendern

```
npx hyperframes init <ordner> --skip-skills
cd <ordner>
npx hyperframes preview              # Browser-Vorschau mit Live-Reload
npx hyperframes check --json         # Vertragsprüfung, liefert "Fix:"-Zeilen
npx hyperframes render -o out.mp4    # MP4
```

Nützliche Flags: `--fps 30`, `--quality high` (Standard ist `looks`, CRF 16), `--format webm` für Transparenz, `--composition <datei>`, `--docker` für deterministische Läufe.

Aufbau: `index.html` ist die Wurzel-Komposition und deklariert die Variablen des Videos, eine Szene pro Unterkomposition aus `compositions/`. Medien und Fonts liegen in `assets/`.

## Der Vertrag — die 12 Regeln, gegen die `check` prüft

1. Jedes zeitgesteuerte Element hat `class="clip"`, `data-start` und `data-duration` in Sekunden und ist über `[start, start+duration)` sichtbar. Endzustand kurz vor Schluss setzen. `data-track-index` ist nur eine Studio-Spur; Malreihenfolge ist `z-index`.
2. Die Länge des Videos ist `data-duration` der Wurzel. Überlauf wird abgeschnitten, ein frühes Ende hält das letzte Bild.
3. Jede Komposition baut **eine pausierte** Timeline und registriert sie **nach** den Tweens: `window.__timelines["<data-composition-id>"] = tl`.
4. Kein `Date.now()`, kein ungesetztes `Math.random()`, keine Netzwerk-Fetches, keine Timer, kein `repeat: -1`. Alles Sichtbare ist eine Funktion der Timeline-Zeit.
5. Niemals `display`, `visibility` oder `autoAlpha` auf einem `.clip` tweenen — ein Kind animieren.
6. Kein CSS-`transform` auf einem Element, das GSAP transformiert. Transformationen animieren, nicht `left`/`top`/`width`/`height`.
7. Medien nie `play()`, `pause()` oder seeken. Ein `<video>` behält Ton nur mit `data-has-audio="true"`, sonst `muted`. Musik, Stimme und Ersatzton sind ein separates `<audio>`.
8. Jedes `<audio>` braucht eine `id`, sonst fällt es aus dem Mix. Kein `crossorigin` an Medien. Das `<video>` takten, nie seinen Wrapper.
9. Nur die mitgelieferten Fonts lösen über den Namen auf. Jede andere Familie braucht `@font-face` auf eine Datei in `assets/fonts/`.
10. Asset-Pfade immer `assets/...`, ohne führenden Schrägstrich — auch in Unterkompositionen.
11. Grading, Korn, Blur und Vignette auf Footage über `npx hyperframes media-treatment`, nie über CSS-Filter.
12. Eine Szenendatei legt Styles, Markup und Skripte in `<template>` und stylt ihre Wurzel als `#root`. Gewollter Überlauf oder Überlappung: `data-layout-allow-overflow`, `data-layout-allow-overlap`.

## Standard hier: Hochformat-Reel

- **1080×1920, 30 fps** für Instagram/Reels, sofern nicht anders verlangt. Querformat nur, wenn der Anlass es verlangt.
- Länge 20–30 s, Schnitt auf den Takt. Musik und Ton auf sichtbare Aktionen, wenn nicht ausdrücklich Stille gewünscht ist.
- Inhalt in der 90-%-Aktionssicherheit, Captions und Kernaussagen in der 80-%-Titelsicherheit. Hilfslinien zeichnet die Vorschau, nicht das Projekt.
- Echtes zeigen, wo es welches gibt: Produkt-Screens, Logo, echte Bilder. Gezeichnet wird nur, was keins hat.
- Keine Stimme und keine Captions ungefragt dazuerfinden, keine zusätzlichen Seitenverhältnisse. Was gefragt ist, wird gebaut.

## Arbeitsweise

1. Bestehendes Projekt: `npx hyperframes timeline --json` zeigt, was wann läuft; `npx hyperframes history --since mine` zeigt, was der Nutzer seit dem letzten Mal geändert hat. Darauf aufbauen, nicht überschreiben.
2. Neues kurzes Video: Szenen direkt schreiben. Längeres erzählendes Video: erst drei Storylines in Worten, Nutzer wählt, dann die Shots mit Frame-Zahlen.
3. Jedes Mal: `check --json`, alle Fehler beheben, Warnungen abwägen. Bei einem Film `snapshot --review` und den Kontaktbogen ansehen; bei einer kleinen Änderung nur die geänderte Stelle.
4. Erst rendern, wenn der Nutzer es freigibt oder ausdrücklich „ohne Rückfragen" will.

## Ausliefern

- Master ins Projekt-Root, sprechender Name mit Unterstrichen (`mein_thema.mp4`).
- Für die Video-App eine 720p-Kopie, `crf 30`: die App hat insgesamt 10 MB. Vor dem Deploy `du -sm site` prüfen. Rest wie in `videos-app` / `video-schnell` beschrieben (META-Eintrag, `build_site.py`, `sites_deploy`, neuer requestId).
- Kurz nach einem Deploy kann ein 404 kommen (Verteilung) — einmal wiederholen, bevor ein Fehler gemeldet wird.

## Melden

Titel, Länge, Auflösung, Dateigröße, Renderzeit, was geprüft wurde. Ehrlich sagen, wenn Optik oder Ton nicht selbst beurteilt wurden. Den Pfad zur MP4 nennen und, wenn vorhanden, den Projektordner, damit weitergearbeitet werden kann.

## Nicht

- Keine Telemetrie-Aufrufe nötig.
- Kein `npx skills add` als Selbstzweck — dieser Skill enthält den Vertrag bereits.
- Keine fremden Szenenpakete blind ausführen; Skripte vor dem ersten Lauf lesen.
