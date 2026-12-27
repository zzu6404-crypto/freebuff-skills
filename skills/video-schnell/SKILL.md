---
name: video-schnell
description: "Gilt immer, wenn ein Video entstehen soll: der schnellste Weg von der Idee zum fertigen 720p-MP4 — feste Choreografie, gemessene Zeiten, keine Rückfragen, kein Storyboard-Loop."
---

# Video, so schnell wie möglich

Gilt ab der ersten Sekunde jedes Video-Wunsches. Ziel: **MP4 in unter ~3 Minuten Rechenzeit**, ohne Rückfragen, ohne Qualitätsverlust, den man sieht.

## Die einzige Regel, die zählt
Tempo kommt aus **Vorlage, nicht aus Abkürzen bei der Qualität**: gleiche Choreografie wie beim letzten Mal, wiederverwendete Shots, 720p, Korn aus — und ich schreibe nicht 16 neue Szenen, ich fülle 10 bekannte.

## Gemessene Zahlen (8 Kerne, diese Maschine — nicht schätzen, das sind Messungen)
| Variante | 26-s-Episode |
|---|---|
| 1920×1080, Korn an, concurrency 8 | 190–239 s |
| 1920×1080, Korn aus, concurrency 8 | 190 s |
| **1280×720 nativ, Korn aus, c8** | **94 s** |
| 960×540 (scale 0.5), Korn aus, c8 | 52 s |
| nur Rooftop-Shots, 120 Frames @1080p | 70 s (1,7 fps — der teuerste Set) |

Folgerungen, die fest eingestellt sind und so bleiben: `studio.config.ts` = **1280×720**, `defineEpisode(..., { grain: false })`, `--concurrency 8`. Rooftop/City nur so viele Sekunden wie nötig, nicht als Dauerbrenner.

## Ablauf, in dieser Reihenfolge, parallel wo möglich
1. **Ordner prüfen**: `what-if/what-if-studio` da? Wenn nein, einmal provisionieren (siehe unten), das kostet ~3 Min und ist dann für alle folgenden Videos gratis.
2. **Gleichzeitig starten** (ein Tool-Block, nicht hintereinander):
   - `episode.json` schreiben (Skript + `shots` + `edit` + `fx`),
   - `../.venv/bin/python voice_edge.py <slug>` laufen lassen.
3. **`plan.py <slug>`** → `timeline.json` (Schnitte auf Wörtern, Tempo-Bericht).
4. **`shots.tsx` aus der Vorlage kopieren** (`src/episodes/last-student/shots.tsx`) und nur Text, Zahlen und Requisiten tauschen. Die Komponenten `S1…S15` bleiben strukturell gleich. `npx tsc --noEmit`.
5. **Render im Hintergrund starten** (`nohup … > render.log &`), nicht im Vordergrund warten.
6. **Während der Render läuft**: `sfx_lib.py` (Ton aus `library/sfx/`) und die 720p-Kopie für die App vorbereiten.
7. **Master**: `master.py <slug> --skip-render` (rendert nicht neu, nur Loudnorm auf −14 LUFS).
8. **Eine** Kontrolle: Kontaktbogen `ffmpeg -vf "fps=1/2.4,scale=470:-1,tile=4x3"` ansehen. Fällt etwas Grobes auf: nur diesen einen Shot neu, nicht alles.
9. Ausliefern (Datei und/oder App), Ergebnis in 3 Zeilen melden.

## Die 10-Shot-Vorlage (nicht neu erfinden)
`S1` wide Raum mit leerer Kulisse · `S2` Insert auf die Requisite · `S3` zweiter Set, Charakter im Bild · `S4` Tafel/Board-Nahaufnahme · `S5` Titel auf dem Rooftop · `S5B` Push-in mit gehaltenem Titel · `S6`–`S12` Schematic mit großen Zahlen (ein Shot pro Zahl, das gibt Tempo) · `S13` Close-up Gesicht · `S14`–`S15` Rooftop mit `red`, `blackout`, `lightsOut`.
Cues im `edit` immer als Wort aus dem Skript (`"at": "acht"`), nie als Framezahl.

## Stimme
- Standard, weil gratis und mit Wortzeiten: **edge-tts** `de-DE-ChristophNeural`, `rate="+16%"`, `boundary="WordBoundary"`. Ohne diesen Parameter kommen nur Satzgrenzen — dann gibt es keine Wortschnitte.
- Zusammengezogene Wörter (`"Frau braucht zwei"`) in Einzelwörter mit anteiliger Zeit zerlegen, sonst findet `find_word` sie nicht.
- Bessere Stimme nur auf ausdrücklichen Wunsch (Qwen3-TTS 0.6B, Apache-2.0, Deutsch): Modell-Download 1,8 GB + CPU-Inferenz, das kostet 2–4 Minuten extra. Nicht ungefragt.
- ElevenLabs/MiniMax nur, wenn Guthaben und Key da sind — MiniMax antwortet ohne Guthaben mit „insufficient balance".

## Ton
Kein API-Key nötig: `sfx_lib.py` legt Clips aus `what-if-studio/library/sfx/` an Cue-Zeiten (Ding beim Start, `title_boom` auf den Titel, `pop` auf jede Zahl, `power_down`/`switch_off` beim Blackout) und schreibt `sfx.wav` plus die Pegel in `timeline.json` (voice 1.0, sfx 0.85, music 0.16).

## Provisionieren, wenn der Ordner fehlt (einmalig)
```
mkdir -p what-if && cd what-if
git clone --depth 1 https://github.com/kelano86/what-if-animation .claude/skills/what-if-animation
mkdir -p .opencode/commands && cp .claude/skills/what-if-animation/opencode/commands/what-if.md .opencode/commands/
cp -r .claude/skills/what-if-animation/studio ./what-if-studio && cd what-if-studio && npm install
```
Dazu zwei Umgebungs-Fixes, die sonst Zeit kosten:
- **ffmpeg fehlt** → statische Builds nach `<projekt>/bin/` (johnvansickle.com, `ffmpeg` + `ffprobe`).
- **Chrome startet nicht, Exit 127** → `libnss3` + `libnspr4` als .deb von archive.ubuntu.com holen, mit `dpkg -x` nach `bin/lib` entpacken, `LD_LIBRARY_PATH` setzen. Vor jedem Remotion-Aufruf: `export PATH=<projekt>/bin:$PATH LD_LIBRARY_PATH=<projekt>/bin/lib`.

## Was ich ab jetzt NICHT mehr mache
- Kein Storyboard-Durchlauf mit Einzelprüfung (nur ein Kontaktbogen am Ende).
- Keine neuen Sets, keine neuen Requisiten zeichnen — vorhandene nehmen (classroom, stairwell, study, rooftop, kitchen, schematic, bedroom).
- Kein 1080p, kein 24-MB-Master, kein zweiter Encode. 720p direkt, `crf 30` nur für die App-Kopie.
- Keine Rückfrage nach Stil, Stimme, Länge: 26 s, 60 Wörter, 16 Schnitte, deutsch — das ist der Standard.
- Keine zwei Varianten. Eine Fassung, fertig.

## Ausliefern in die Video-App („Meine Videos")
`META`-Eintrag in `build_site.py`, `./.venv/bin/python build_site.py`, `du -sm site` ≤ 10 MB, dann `sites_deploy` (siteId `82873dee-5190-410d-b27c-b47de6e2e237`, preview, `deploy.json`, neuer requestId). Kommt `site_deployed_from_another_chat`, **einmal** kurz fragen und mit `replaceChat` bestätigen. Danach: `/` 200, `/api/videos` 401 ohne Login, SHA-256 der ausgelieferten MP4 gegen die lokale vergleichen.

## Melden
Ein Absatz: Titel, Länge, Auflösung, Größe, wie lange der Render gedauert hat, was geprüft wurde — und ehrlich, wenn Ton oder Optik nicht selbst beurteilt wurden.
