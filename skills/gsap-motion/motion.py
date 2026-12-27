#!/usr/bin/env python3
"""motion.py - Eine GSAP-Demoseite erzeugen, an der man Bewegung einstellen kann.

    python3 motion.py bewegung            # legt bewegung/index.html an
    python3 motion.py bewegung --version 3.15

Die Seite laedt GSAP vom CDN, zeigt fuenf Bewegungs-Rezepte (Einblenden,
Kaskade, Timeline, Scroll, Text) und laesst sie per Klick wiederholen.
"""
import argparse
import os
import sys

TEMPLATE = r"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bewegung mit GSAP</title>
<style>
  :root { color-scheme: dark; --bg:#101318; --card:#1a1f28; --line:#2b323e;
          --text:#e9eaec; --dim:#96a0ae; --accent:#8fb8ff; }
  * { box-sizing: border-box; }
  body { margin:0; background:var(--bg); color:var(--text);
         font:16px/1.55 ui-sans-serif, system-ui, sans-serif; }
  main { max-width: 880px; margin: 0 auto; padding: 40px 20px 80px; }
  h1 { font-size: clamp(28px, 5vw, 44px); line-height:1.1; margin: 0 0 8px; }
  p.lead { color: var(--dim); margin: 0 0 28px; max-width: 60ch; }
  .row { display:flex; flex-wrap:wrap; gap:8px; margin-bottom:28px; }
  button { background:var(--card); color:var(--text); border:1px solid var(--line);
           border-radius:999px; padding:9px 16px; font:inherit; font-size:14px;
           cursor:pointer; transition: border-color .2s, background .2s; }
  button:hover { border-color:var(--accent); }
  section { border-top:1px solid var(--line); padding:28px 0; }
  h2 { font-size:15px; font-weight:600; letter-spacing:.08em; text-transform:uppercase;
       color:var(--dim); margin:0 0 16px; }
  .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:12px; }
  .box { background:var(--card); border:1px solid var(--line); border-radius:12px;
         padding:22px 18px; font-size:14px; }
  .stack { display:flex; flex-direction:column; gap:10px; }
  .bar { height:14px; border-radius:999px; background:linear-gradient(90deg,#8fb8ff,#5d7fd6); }
  .headline { font-size: clamp(22px,4vw,34px); font-weight:650; margin:0; max-width:22ch; }
  .reveal { opacity:0; transform:translateY(18px); }
  .hint { color:var(--dim); font-size:13px; }
</style>
</head>
<body>
<main>
  <h1>Bewegung, die man einstellen kann</h1>
  <p class="lead">Jeder Knopf spielt ein Rezept. Werte stehen oben im Skript in
    <code>MOTION</code> — dort drehen, neu laden, vergleichen.</p>

  <div class="row">
    <button data-play="stagger">Kaskade</button>
    <button data-play="timeline">Timeline</button>
    <button data-play="text">Text</button>
    <button data-play="press">Knopf-Gefuehl</button>
    <button data-play="scroll">Scroll</button>
    <button data-play="all">Alles zuruecksetzen</button>
  </div>

  <section>
    <h2>Kaskade</h2>
    <div class="grid" id="cards">
      <div class="box">Eins</div>
      <div class="box">Zwei</div>
      <div class="box">Drei</div>
      <div class="box">Vier</div>
      <div class="box">Fuenf</div>
      <div class="box">Sechs</div>
    </div>
  </section>

  <section>
    <h2>Timeline</h2>
    <div class="stack" id="bars">
      <div class="bar" style="width:30%"></div>
      <div class="bar" style="width:55%"></div>
      <div class="bar" style="width:80%"></div>
      <div class="bar" style="width:45%"></div>
    </div>
    <p class="hint">Erst nacheinander, dann gleichzeitig mit Versatz — der Unterschied
      zwischen gebaut und animiert.</p>
  </section>

  <section>
    <h2>Text</h2>
    <p class="headline" id="headline">Ein Satz, der Wort fuer Wort ankommt statt auf einmal.</p>
  </section>

  <section>
    <h2>Scroll</h2>
    <div class="grid">
      <div class="box reveal">Beim Scrollen</div>
      <div class="box reveal">kommt jede Karte</div>
      <div class="box reveal">einzeln herein</div>
    </div>
    <p class="hint">Nach unten scrollen.</p>
  </section>
</main>

<script src="https://cdn.jsdelivr.net/npm/gsap@__VERSION__/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@__VERSION__/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@__VERSION__/dist/SplitText.min.js"></script>
<script>
// Alle Zahlen, die das Gefuehl machen, an einer Stelle.
const MOTION = {
  duration: 0.45,     // wie lange eine Bewegung dauert (Sekunden)
  stagger: 0.06,      // Versatz zwischen Karten
  distance: 18,       // wie weit etwas hereinrutscht (px)
  ease: 'power3.out', // Einblenden: ausklingen. Ausblenden: power2.in
  press: 0.94         // wie weit ein Knopf beim Druecken schrumpft
};

gsap.registerPlugin(ScrollTrigger, SplitText);
const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function resetAll() {
  gsap.set('#cards .box, .reveal, .bar', { clearProps: 'all' });
  gsap.set('.reveal', { opacity: 0, y: 18 });
}

function play(name) {
  if (reduce) { resetAll(); return; }

  if (name === 'stagger' || name === 'all') {
    gsap.fromTo('#cards .box',
      { opacity: 0, y: MOTION.distance },
      { opacity: 1, y: 0, duration: MOTION.duration,
        stagger: MOTION.stagger, ease: MOTION.ease, overwrite: true });
  }

  if (name === 'timeline' || name === 'all') {
    const tl = gsap.timeline({ defaults: { ease: MOTION.ease, duration: MOTION.duration } });
    tl.fromTo('#bars .bar', { scaleX: 0, transformOrigin: 'left center' },
                          { scaleX: 1, stagger: MOTION.stagger });
  }

  if (name === 'text' || name === 'all') {
    const el = document.getElementById('headline');
    try {
      const split = SplitText.create(el, { type: 'words' });
      gsap.from(split.words, {
        opacity: 0, y: MOTION.distance, duration: MOTION.duration,
        stagger: MOTION.stagger, ease: MOTION.ease, overwrite: true
      });
    } catch (e) {
      gsap.fromTo(el, { opacity: 0 }, { opacity: 1, duration: MOTION.duration });
    }
  }

  if (name === 'scroll' || name === 'all') {
    gsap.utils.toArray('.reveal').forEach(el => {
      gsap.to(el, {
        opacity: 1, y: 0, duration: MOTION.duration, ease: MOTION.ease,
        scrollTrigger: { trigger: el, start: 'top 88%', once: true }
      });
    });
  }
}

document.querySelectorAll('[data-play]').forEach(btn => {
  btn.addEventListener('click', () => {
    const name = btn.dataset.play;
    if (name === 'all') { resetAll(); gsap.delayedCall(0.1, () => play('all')); }
    else play(name);
  });

  // Knopf-Gefuehl: sofort reagieren, nicht erst beim Loslassen.
  btn.addEventListener('pointerdown', () => {
    if (!reduce) gsap.to(btn, { scale: MOTION.press, duration: 0.08, ease: 'power2.out' });
  });
  const up = () => gsap.to(btn, { scale: 1, duration: 0.22, ease: 'back.out(3)' });
  btn.addEventListener('pointerup', up);
  btn.addEventListener('pointerleave', up);
});

document.addEventListener('keydown', e => {
  if (e.key === 'r' || e.key === 'R') { resetAll(); gsap.delayedCall(0.1, () => play('all')); }
});

resetAll();
play('all');
</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description="GSAP-Demoseite erzeugen")
    ap.add_argument("folder", help="Zielordner, z.B. bewegung")
    ap.add_argument("--version", default="3.15", help="GSAP-Version vom CDN")
    args = ap.parse_args()

    os.makedirs(args.folder, exist_ok=True)
    target = os.path.join(args.folder, "index.html")
    html = TEMPLATE.replace("__VERSION__", args.version)

    if os.path.exists(target):
        with open(target, "r", encoding="utf-8") as f:
            if f.read() == html:
                print("Schon aktuell: %s" % target)
                return 0
        backup = target + ".bak"
        os.replace(target, backup)
        print("Alte Fassung gesichert: %s" % backup)

    with open(target, "w", encoding="utf-8") as f:
        f.write(html)
    print("Angelegt: %s" % target)
    print("Oeffnen, Knoepfe druecken, Zahlen in MOTION drehen, neu laden.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
