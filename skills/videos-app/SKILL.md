---
name: videos-app
description: "Immer wenn der Nutzer ein Video will: bauen, in die private Video-App hochladen und dort prüfen."
---

Gilt immer, wenn der Nutzer ein Video möchte. Ziel: Das Video liegt am Ende in der privaten Video-App (Freebuff Sites, „Meine Videos") — nicht als Datei im Chat.

## Die App
- Preview (veröffentlicht): https://meine-videos-70875c-preview.freebuff.site
- Site-ID: 82873dee-5190-410d-b27c-b47de6e2e237, Umgebung `preview`. Production ist NICHT veröffentlicht.
- Anmeldung: Konto `Zaher`. Das Passwort beim Nutzer erfragen — niemals in Dateien, Skills oder Befehle schreiben.
- Aufbau: Worker (`deploy/worker.js`) + statische Seite (`site/`) + D1-Datenbank (Binding `DB`).

## Neuer Chat / leerer Ordner
Ein neuer Chat hat einen eigenen leeren Projektordner. Dann zuerst:
1. Dateien aus diesem Skill an ihre Plätze kopieren: `worker.js` → `deploy/worker.js`; `index.html`, `app.js`, `app.css`, `manifest.webmanifest` → `site/`; `build_site.py`, `deploy.json`, `restore.py` ins Projekt-Root.
2. `python3 -m venv .venv && ./.venv/bin/pip install imageio-ffmpeg` (mehr wird für den Build nicht gebraucht).
3. `VIDEO_APP_PASSWORD=… ./.venv/bin/python restore.py` — holt alle vorhandenen Videos, die APK und die Icons von der Live-Seite. **Ohne diesen Schritt ersetzt der Deploy die Seite und alle alten Videos sind weg.**
4. Den von `restore.py` ausgegebenen `META`-Block in `build_site.py` übernehmen.

## Video bauen
- Stimme: `edge-tts` mit `de-DE-ChristophNeural` (weiblich: `de-DE-TanjaNeural`).
- Anrede abwechseln: „Za Herr", „Boss", auch mal ohne. Anfang meist mit Namen, Mitte gern „Boss", Ende oft nur „Tschüss".
- Ausgabe: H.264, yuv420p, 30 fps, 720p, `-movflags +faststart`. Datei ins Projekt-Root, sprechender Name mit Unterstrichen (z. B. `mein_thema.mp4`).
- ffmpeg nur über `imageio-ffmpeg` (`./.venv/bin/python -c "import imageio_ffmpeg as f;print(f.get_ffmpeg_exe())"`), nie das System-ffmpeg.

## Einbinden
`META`-Eintrag in `build_site.py` (Titel, Beschreibung) ergänzen, dann `./.venv/bin/python build_site.py`. Das erzeugt `site/videos/<slug>.mp4`, `site/posters/<slug>.jpg` und `site/videos.json`.

## Platz
Die Seite hat insgesamt 10 MB für Dateien. Vor dem Deploy `du -sm site` prüfen. Zu groß: ältere Videos auf 960×540, crf 30 nachrechnen (spart rund 60 %).

## Deploy
`sites_deploy` mit siteId `82873dee-5190-410d-b27c-b47de6e2e237`, environment `preview`, manifestPath `deploy.json`, neuer requestId `deploy-82873dee-<laufende Nummer>`.

## Prüfen
- Login als `Zaher`, dann: `/api/videos` enthält das Video, Range-Anfrage liefert 206, `?dl=1` liefert die volle Byte-Zahl, Poster 200, ohne Login 401.
- Kurz nach dem Deploy kann ein 404 kommen (Verteilung) — einmal wiederholen, bevor du einen Fehler meldest.

## Melden
Titel, Länge, Größe und was geprüft wurde. Ehrlich sagen, wenn Ton oder Aussehen nicht selbst beurteilt wurden.
