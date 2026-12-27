#!/usr/bin/env python3
"""gym.py - Einen Testraum fuer eine Spielmechanik erzeugen.

    python3 gym.py spiel/gym            # Sprung-Testraum mit Reglern
    python3 gym.py spiel/gym --name Hupf

Erzeugt einen Ordner mit index.html: eine Figur, Plattformen, feste
Zeitschritte, Coyote-Time, Sprung-Puffer, variables Springen, Debug-Anzeige
und Schieberegler fuer alle Zahlen, die das Gefuehl machen.
"""
import argparse
import os
import sys

TEMPLATE = r"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>__NAME__ - Testraum</title>
<style>
  :root { color-scheme: dark; }
  body { margin: 0; background: #12141a; color: #e8e8ea;
         font: 14px/1.4 ui-monospace, monospace; }
  header { padding: 12px 16px; }
  canvas { display: block; width: 100%; max-width: 960px; margin: 0 auto;
           background: #1b1f28; border-radius: 8px; image-rendering: pixelated; }
  .panel { max-width: 960px; margin: 12px auto 40px; padding: 0 16px;
           display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 10px; }
  label { display: block; font-size: 12px; opacity: .8; }
  input[type=range] { width: 100%; }
  .hint { max-width: 960px; margin: 0 auto; padding: 0 16px; opacity: .65; font-size: 12px; }
</style>
</head>
<body>
<header><strong>__NAME__</strong> - Pfeiltasten bewegen, Leertaste springen, R neu starten.
  Die Regler unten veraendern das Gefuehl, ohne neu zu bauen.</header>
<canvas id="c" width="960" height="540"></canvas>
<div class="panel" id="panel"></div>
<p class="hint">Zum Ausprobieren: dreimal kurz hintereinander springen, vom Rand
springen, gegen die Wand laufen, im letzten Moment vor der Landung druecken.</p>
<script>
const CFG = {
  speed: 320,      // Hoechstgeschwindigkeit px/s
  accel: 2400,     // Beschleunigung px/s^2
  airAccel: 1400,
  gravity: 1900,
  jump: 640,       // Absprunggeschwindigkeit px/s
  cut: 0.45,       // Rest beim Loslassen waehrend des Steigflugs
  coyote: 0.10,    // Sekunden Gnadenfrist nach Randkontakt
  buffer: 0.12     // Sekunden Vorabdruecken
};
const P = { x: 120, y: 380, w: 30, h: 40, vx: 0, vy: 0, grounded: false,
            coyote: 0, buffer: 0, sx: 1, sy: 1 };
const PLATFORMS = [
  { x: 0,   y: 500, w: 960, h: 40 },
  { x: 300, y: 400, w: 140, h: 16 },
  { x: 520, y: 320, w: 140, h: 16 },
  { x: 740, y: 240, w: 140, h: 16 },
  { x: 80,  y: 300, w: 90,  h: 16 }
];
const keys = {};
let jumpHeld = false, fps = 0, acc = 0, last = 0, frames = 0, fpsTimer = 0;

const c = document.getElementById('c');
const g = c.getContext('2d');

addEventListener('keydown', e => {
  if (e.repeat) return;
  if (['ArrowLeft','ArrowRight','ArrowUp',' '].includes(e.key)) e.preventDefault();
  keys[e.key] = true;
  if (e.key === ' ' || e.key === 'ArrowUp') {
    jumpHeld = true;
    P.buffer = CFG.buffer;
  }
  if (e.key === 'r' || e.key === 'R') reset();
});
addEventListener('keyup', e => {
  keys[e.key] = false;
  if (e.key === ' ' || e.key === 'ArrowUp') {
    jumpHeld = false;
    if (P.vy < 0) P.vy *= CFG.cut;
  }
});
addEventListener('blur', () => { for (const k in keys) keys[k] = false; });

function reset() {
  P.x = 120; P.y = 380; P.vx = 0; P.vy = 0; P.grounded = false;
  P.coyote = 0; P.buffer = 0; P.sx = 1; P.sy = 1;
}

function step(dt) {
  const want = (keys['ArrowRight'] ? 1 : 0) - (keys['ArrowLeft'] ? 1 : 0);
  const a = P.grounded ? CFG.accel : CFG.airAccel;
  P.vx += want * a * dt;
  if (!want) P.vx *= P.grounded ? 0.80 : 0.985;
  P.vx = Math.max(-CFG.speed, Math.min(CFG.speed, P.vx));

  P.coyote = Math.max(0, P.coyote - dt);
  P.buffer = Math.max(0, P.buffer - dt);
  if (P.buffer > 0 && (P.grounded || P.coyote > 0)) {
    P.vy = -CFG.jump;
    P.grounded = false;
    P.coyote = 0;
    P.buffer = 0;
    P.sx = 0.8; P.sy = 1.25;
  }

  P.vy += CFG.gravity * dt;
  P.x += P.vx * dt;
  P.y += P.vy * dt;

  if (P.x < 0) { P.x = 0; P.vx = 0; }
  if (P.x + P.w > c.width) { P.x = c.width - P.w; P.vx = 0; }

  const wasGrounded = P.grounded;
  P.grounded = false;
  for (const p of PLATFORMS) {
    const overlapsX = P.x + P.w > p.x && P.x < p.x + p.w;
    const feet = P.y + P.h;
    if (overlapsX && P.vy >= 0 && feet >= p.y && feet <= p.y + p.h + 24) {
      P.y = p.y - P.h;
      P.vy = 0;
      P.grounded = true;
    }
  }
  if (P.grounded) P.coyote = CFG.coyote;
  if (P.grounded && !wasGrounded) { P.sx = 1.25; P.sy = 0.78; }

  P.sx += (1 - P.sx) * Math.min(1, dt * 18);
  P.sy += (1 - P.sy) * Math.min(1, dt * 18);

  if (P.y > c.height + 200) reset();
}

function draw() {
  g.clearRect(0, 0, c.width, c.height);
  g.fillStyle = '#2c3342';
  for (const p of PLATFORMS) g.fillRect(p.x, p.y, p.w, p.h);

  const w = P.w * P.sx, h = P.h * P.sy;
  g.fillStyle = P.grounded ? '#8fd6a0' : '#6fb6ff';
  g.fillRect(P.x + (P.w - w) / 2, P.y + (P.h - h), w, h);

  g.fillStyle = '#e8e8ea';
  g.font = '13px ui-monospace, monospace';
  const info = [
    'fps ' + fps.toFixed(0),
    'vx ' + P.vx.toFixed(0) + '  vy ' + P.vy.toFixed(0),
    'boden ' + (P.grounded ? 'ja' : 'nein'),
    'coyote ' + P.coyote.toFixed(2) + '  puffer ' + P.buffer.toFixed(2)
  ];
  info.forEach((t, i) => g.fillText(t, 14, 24 + i * 17));
}

function frame(t) {
  const now = t / 1000;
  if (!last) last = now;
  let delta = Math.min(0.1, now - last);
  last = now;
  acc += delta;
  const dt = 1 / 60;
  while (acc >= dt) { step(dt); acc -= dt; }

  frames++; fpsTimer += delta;
  if (fpsTimer >= 0.5) { fps = frames / fpsTimer; frames = 0; fpsTimer = 0; }

  draw();
  requestAnimationFrame(frame);
}

const panel = document.getElementById('panel');
for (const key of Object.keys(CFG)) {
  const wrap = document.createElement('div');
  const label = document.createElement('label');
  const input = document.createElement('input');
  const max = { gravity: 4000, speed: 900, accel: 8000, airAccel: 8000,
                jump: 1200, cut: 1, coyote: 0.4, buffer: 0.4 }[key] || 100;
  const min = key === 'cut' ? 0 : 0;
  const stepv = key === 'coyote' || key === 'buffer' || key === 'cut' ? 0.01 : 10;
  Object.assign(input, { type: 'range', min, max, step: stepv, value: CFG[key] });
  const show = () => { label.textContent = key + ': ' + Number(CFG[key]).toFixed(2); };
  input.addEventListener('input', () => { CFG[key] = Number(input.value); show(); });
  show();
  wrap.append(label, input);
  panel.append(wrap);
}

requestAnimationFrame(frame);
</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description="Testraum fuer eine Mechanik erzeugen")
    ap.add_argument("folder", help="Zielordner, z.B. spiel/gym")
    ap.add_argument("--name", default="Sprung-Testraum")
    args = ap.parse_args()

    os.makedirs(args.folder, exist_ok=True)
    target = os.path.join(args.folder, "index.html")
    if os.path.exists(target):
        print("Existiert schon, nichts ueberschrieben: %s" % target)
        print("Erst umbenennen oder loeschen, wenn ein neuer Raum soll.")
        return 1

    with open(target, "w", encoding="utf-8") as f:
        f.write(TEMPLATE.replace("__NAME__", args.name))

    print("Angelegt: %s" % target)
    print("Oeffnen, spielen, an den Reglern drehen. Werte, die passen, notieren.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
