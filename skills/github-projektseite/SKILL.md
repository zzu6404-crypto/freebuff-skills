---
name: github-projektseite
description: "Immer wenn ein Projekt auf GitHub veröffentlicht wird (App, APK, Webseite): Startseite im Stil großer Projekte bauen — Banner, echte Screenshots, Video, Download NUR unter Releases. Gilt bei „auf GitHub stellen\", „Projekt auf GitHub\", „Release mit APK\"."
---

# GitHub-Projektseite

Der Nutzer will jede Veröffentlichung so: oben eine ruhige Startseite mit Beschreibung und Bildern, unten erst die Downloads. APK und andere Dateien liegen **nur** unter Releases. Nie direkt im README verlinken.

## 1. Reihenfolge der Startseite (README)

Feste Reihenfolge, nicht abweichen:

1. **Banner** – `<p align="center"><img src="docs/banner.svg" width="100%"></p>`. Banner als SVG von Hand schreiben (1280×400, dunkler Verlauf in der Markenfarbe, Name groß, ein Satz darunter, 2–3 kleine Labels). SVG ist Text und geht immer hoch. Kein erfundener Screenshot im Banner.
2. **Titel + ein Satz** – `<h1 align="center">`, darunter fett die Kurzbeschreibung, dann eine Zeile „kein Konto, keine Werbung, kein Netz" o. Ä.
3. **Badges** – shields.io, `style=for-the-badge`, Markenfarbe: Plattform, Sprache, Größe, Preis.
4. **Download-Knopf** – shields.io-Badge, verlinkt auf `../../releases/latest`. Kein direkter Dateilink.
5. **Kurzbeschreibung** – 2 bis 3 kurze Absätze. Was macht es, für wen, was macht es nicht.
6. **Funktionen** – Tabelle mit zwei Spalten, linke Spalte fett das Stichwort.
7. **Screenshots** – 3 Bilder in einer Tabelle,<!-- --> volle Breite, je 720 px breit als JPG in `docs/`. Echte Screenshots, nie nachgebaut.
8. **Download** – nur der Verweis auf die Releases plus die Installationsschritte.
9. **Technik** – Trigger/API, Build-Anleitung in `<details>`, Projektbaum.
10. **Hinweis** – Grenzen und rechtliche Sätze.

Trennlinien `---` zwischen den großen Blöcken. Keine Emoji-Überschriften.

## 2. Bilder, die wirklich existieren

- Screenshots **selbst erzeugen**, nicht behaupten. Android: Emulator starten, APK installieren, `adb exec-out screencap -p`. Webseite: Playwright.
- Prüfen, dass die Datei nicht leer ist, und das Bild ansehen. Ein Bild, das niemand gesehen hat, ist nicht abgenommen.
- Als JPG auf 720 px Breite und `quality=82` verkleinern, dann nach `docs/` mit sprechenden Namen: `01-light.jpg`, `02-run.jpg`, `03-dark.jpg`.
- Reihenfolge: Bild zuerst im Repo, **danach** die Bild-Tabelle im README. Nie tote Bild-Links stehen lassen.
- Wenn Bilddateien nicht hochgeladen werden können: Dateien im Chatordner bereitstellen, im Chat klar sagen, dass sie fehlen, und die fertige Bild-Tabelle zum Einsetzen mitgeben. Keine Base64-Paste-Bastelei, das zerstört die Datei.

## 3. Video

- Kurz halten: 8 bis 15 Sekunden, nur der wichtigste Ablauf. Android: `adb shell screenrecord --time-limit 12 /sdcard/demo.mp4`, dann `adb pull`.
- MP4 in `docs/` legen und im README als `<video src="docs/demo.mp4" controls width="320"></video>` einbinden. Funktioniert GitHub nicht überall: dann zusätzlich ein GIF (max. 10 MB) mit `ffmpeg -i demo.mp4 -vf "fps=12,scale=360:-1" demo.gif`.
- Video auch nur zeigen, wenn es wirklich aufgenommen wurde.

## 4. Download nur unter Releases

- APK nie per `raw`- oder Blob-Link im README. Immer `../../releases/latest`.
- APK auf GitHub bauen lassen, damit der Download wirklich existiert: Workflow `.github/workflows/release.yml` auf `push: tags: v*` und `release: published`, `permissions: contents: write`, `gradle assembleRelease`, dann `softprops/action-gh-release@v2` mit `files: dist/*.apk`.
- Release anlegen erzeugt den Tag und startet den Bau.
- **Prüfen** mit `GITHUB_GET_A_RELEASE_BY_TAG_NAME`: `assets` muss die APK mit Größe enthalten. Ohne Datei ist der Download nicht fertig.
- Release-Text kurz halten: was neu ist, was die App kann, Installationsschritte. Keine Bild-Tabelle im Release, wenn die Bilder nicht im Repo liegen.

## 5. Abschluss

- Prüfen: alle relativen Pfade existieren, keine toten Links, Asset-Größe plausibel.
- Dem Nutzer den Repo-Link und den Release-Link geben, in dieser Reihenfolge.
- Ehrlich sagen, was fehlt (Bilder, Video, Handy-Test).
