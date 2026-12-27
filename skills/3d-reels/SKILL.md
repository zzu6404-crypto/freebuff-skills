---
name: 3d-reels
description: "Gilt, wenn ein Reel/Video mit 3D-Animation komplett aus Code entstehen soll (kein Blender, kein Stock, kein Videomodell): elf fertige Stile von Exploded View über PS1-Low-Poly und Voxel bis Kurzgesagt-Weltraum, lokal als 1080x1920-MP4 gerendert — inklusive der Umgebungsgriffe, die in dieser Linux-Umgebung wirklich nötig sind."
---

# 3D-Reels aus Code (artemnovitckii/claude-animation-skills)

Quelle: https://github.com/artemnovitckii/claude-animation-skills (MIT). Jedes Bild ist Code (three.js / GSAP), gerendert mit HyperFrames in headless Chrome zu MP4. Kein Blender, kein Stockmaterial.

Getestet in dieser Umgebung: `breakdown` (Handy-Explosionszeichnung) 1080x1920, 30 fps, 4,2 s, 2,4 MB, Render 1 min 55 s. Ergebnis: korrekt — Header, sechs Labels mit Führungslinien, Lock-Screen 9:41.

## Stile (Ordnername in `skills/`)

| Ordner | Was es macht | Renderzeit |
|---|---|---|
| `breakdown` | 3D-Explosionszeichnung, jedes Teil mit Führungslinie und Label | ~2 min |
| `low-poly` | PS1-Look: grobe Pixel, wackelige Kanten, Dithering | ~2 min |
| `minecraft` | Voxel-Haus baut sich Block für Block auf | ~2 min |
| `map-route` | weiße 3D-Stadt, Route zeichnet sich, Pin, ETA | ~1,5 min |
| `kurzgesagt` | flache Vektor-Planeten, Sterne, Label-Tags | ~10 s |
| `graph`, `minimalistic-graphics`, `dan-koe` | 2D: Linien-Diagramm, Strichzeichnung, Teilungsbaum | ~10 s |
| `zach-3d-films` / `stick-figure` | ganze Erklär-Reels mit Stimme und Timing (eigene Engine, Playwright) | Arbeits-Session |

Jeder Stilordner enthält `SKILL.md` (Spec-Felder, Geschmacksregeln), `build.py` (Spec → HTML → MP4) und `template.html`.

## Einmal einrichten

```bash
git clone --depth 1 https://github.com/artemnovitckii/claude-animation-skills.git ~/anim-skills
cd ~/anim-skills/kit
npm install --no-audit --no-fund                # three + playwright in kit/node_modules
mkdir -p vendor && curl -fsSL https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js -o vendor/gsap.min.js
# HyperFrames lokal installieren, NICHT per npx: der npx-Weg bricht beim CUDA-Download ab
npm install hyperframes@0.8.34 --onnxruntime-node-install-cuda=skip --no-audit --no-fund
```

Drei Umgebungsfallen, die sonst zu einem stummen, leeren Video führen:

1. **Schriften fehlen.** Ohne Systemschriften bleibt jeder Text unsichtbar (Breite 0), die 3D-Objekte rendern trotzdem. Fix: DejaVu-TTFs nach `~/.local/share/fonts/` legen (z. B. aus dem Paket `fonts-dejavu-core` per `dpkg-deb -x`, ohne root).
2. **Chrome-Bibliotheken fehlen.** `ldd` auf `~/.cache/hyperframes/chrome/*/chrome-headless-shell` zeigt „not found". Die fehlenden Pakete (libatk1.0-0t64, libatk-bridge2.0-0t64, libatspi2.0-0t64, libxkbcommon0, libXcomposite1, libXdamage1, libXfixes3, libxrandr2, libasound2t64, libxi6, libxrender1, libnspr4, libnss3) per `dpkg-deb -x` nach `~/sysroot` entpacken und beim Rendern `LD_LIBRARY_PATH=$HOME/sysroot/usr/lib/x86_64-linux-gnu` setzen.
3. **three.js wird unvollständig verlinkt.** `kit/anim.py` kopiert nur `three.module.js`, das aktuelle three zieht aber `three.core.js` nach → „NetworkError" und leeres Bild. Fix in `anim.py` in `prepare()`:
   ```python
   for f in (t / 'build').glob('*.js'):
       link(f, work / 'vendor' / 'three' / f.name)
   ```

HyperFrames-Aufruf: `HYPERFRAMES_BIN=~/anim-skills/kit/node_modules/.bin/hyperframes` setzen und in `hyperframes()` benutzen statt `npx`.

## Rendern

```bash
cd ~/anim-skills
export PATH="$HOME/bin:$PATH" \
       LD_LIBRARY_PATH="$HOME/sysroot/usr/lib/x86_64-linux-gnu" \
       HYPERFRAMES_BIN="$HOME/anim-skills/kit/node_modules/.bin/hyperframes"

# erst ein Standbild prüfen (schnell, ~1 min)
python3 skills/breakdown/build.py mein-spec.json --snap 3.8

# dann das Video (1080x1920, 30 fps, MP4 + Kontaktabzug mit Instagram-Safe-Area)
python3 skills/breakdown/build.py mein-spec.json
```

Spec-Beispiel (`breakdown`): `{"title":"Handy","subtitle":"Auseinandergebaut","labels":[["Glas","gehärtet · 0,6 mm"],...6 Stück...],"time":"9:41","date":"Samstag 1. November","accent":"#F08A5D"}`. Felder und Grenzen stehen in `skills/<stil>/SKILL.md`.

## Prüfen, bevor es rausgeht

- Kontaktabzug (`*.sheet.jpg`) ansehen: Steht Text da? Sitzen Labels rechts und in der roten Safe-Area?
- Leeres Video mit nur Hintergrund = Font- oder three-Link-Problem, nicht „fertig".
- `hyperframes validate <workdir>` nennt JS-Fehler; „browserGpuMode → software" ist normal (SwiftShader).

## Harte Grenzen

- Lange Renders (2 min pro 4-Sekunden-Clip) im Hintergrund laufen lassen und Log prüfen, nicht blind warten.
- `npx playwright install chromium` kann hängen — nur nötig für die zwei Erklär-Reel-Engines, nicht für die schnellen Stile.
- Deutsche Umlaute funktionieren (Spec ist UTF-8), aber Labelnamen ≤ 16 Zeichen halten.
