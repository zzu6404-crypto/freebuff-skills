# Video-App — Ablauf für neue Chats

Diese Dateien sind eine Sicherung der privaten Video-App. Ein neuer Chat hat einen
eigenen, leeren Projektordner: erst hierher zurückbauen, dann Videos ergänzen.

## Was wohin gehört

| Skill-Datei | Ziel im Projekt |
|---|---|
| `worker.js` | `deploy/worker.js` |
| `index.html` | `site/index.html` |
| `app.js` | `site/app.js` |
| `app.css` | `site/app.css` |
| `manifest.webmanifest` | `site/manifest.webmanifest` |
| `build_site.py` | `build_site.py` |
| `deploy.json` | `deploy.json` |
| `restore.py` | `restore.py` |

## Reihenfolge

1. Dateien an die Ziele kopieren, `site/apk/`, `site/videos/`, `site/posters/` anlegen.
2. `.venv` anlegen und `imageio-ffmpeg` installieren.
3. `VIDEO_APP_PASSWORD=… ./.venv/bin/python restore.py` — holt alle vorhandenen Videos,
   die APK und die Icons. Passwort vom Nutzer erfragen, nie speichern.
4. Die ausgegebenen `META`-Einträge in `build_site.py` übernehmen.
5. Neues Video bauen, ins Projekt-Root legen, `./.venv/bin/python build_site.py`.
6. `du -sm site` — muss unter 10 MB bleiben.
7. Deployen: Site-ID `82873dee-5190-410d-b27c-b47de6e2e237`, `preview`, `deploy.json`.
8. Prüfen: Login, `/api/videos`, Range 206, `?dl=1` volle Byte-Zahl, Poster 200.

## Was hier nicht drin ist

- Die Videos selbst (zu groß) — die kommen über `restore.py`.
- Passwörter, Schlüssel, Tokens — niemals in Dateien oder Skills.
- Die APK im Original — wird ebenfalls von der Live-Seite geholt.
