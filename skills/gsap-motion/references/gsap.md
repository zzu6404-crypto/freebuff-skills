# GSAP - Fakten und Regeln

Stand: November 2026, geprueft an README und Lizenzseite.

## Was es ist
Framework-unabhaengige JavaScript-Animationsbibliothek, keine Abhaengigkeiten.
Animiert CSS, SVG, Canvas, WebGL, Farben, Strings, Objekte. Seit 2012, auf
ueber 12 Millionen Seiten.

## Lizenz
Standard "No Charge" GSAP License. Seit GSAP 3.13 (30. April 2025) kostenlos,
auch fuer kommerzielle Nutzung, inklusive der frueheren Club-Plugins.
Es bleibt eine Lizenz, keine Gemeinfreiheit:
- erlaubt: Websites, Web-Apps, Spiele, Kundenarbeit, KI-generierter Code
- verboten: GSAP in einem visuellen No-Code-Animationsbaukasten verwenden,
der Webflow Konkurrenz macht; GSAP dafuer zurueckentwickeln; Hinweise entfernen

## Einbau
CDN:
```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15/dist/gsap.min.js"></script>
```
NPM:
```js
import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";
gsap.registerPlugin(ScrollTrigger);
// oder: import { gsap, ScrollTrigger } from "gsap/all";
```
React: `npm i @gsap/react`, dann `useGSAP(() => {...}, { scope: ref })`.

## Kern-API
```js
gsap.to(target, { x: 100, duration: 0.5, ease: "power2.out" });
gsap.from(target, { opacity: 0, y: 20, duration: 0.4 });
gsap.fromTo(target, { opacity: 0 }, { opacity: 1, duration: 0.4 });
gsap.set(target, { scale: 1.1 });

const tl = gsap.timeline({ defaults: { duration: 0.4, ease: "power3.out" } });
tl.to(a, { x: 0 }).to(b, { opacity: 1 }, "-=0.2").add(label);

// Steuerung
tl.play(); tl.pause(); tl.reverse(); tl.timeScale(2); tl.progress(0.5);
tl.kill(); gsap.killTweensOf(target);

// Werkzeuge
gsap.utils.toArray(".card");
gsap.utils.random(0, 100, 5);
gsap.utils.interpolate(0, 100, 0.5); // 50
gsap.matchMedia().add("(min-width: 800px)", () => { /* ... */ });
```

## Eigenschaften
- Transform-Kurzformen: `x`, `y`, `rotation`, `scale`, `scaleX`, `scaleY`, `skewX`, `transformOrigin`
- CSS: `opacity`, `backgroundColor`, `filter`, beliebige CSS-Eigenschaften in camelCase
- SVG: `attr: { d: "..." }`, `drawSVG: "100%"`, `morphSVG: "#other"`
- Versatz: `stagger: 0.06` oder `stagger: { each: 0.06, from: "center" }`
- Wiederholung: `repeat: -1`, `yoyo: true`, `repeatDelay: 0.2`
- Callbacks: `onStart`, `onUpdate`, `onComplete`, `onRepeat`
- `overwrite: true` gegen kaempfende Tweens
- `clearProps: "all"` beim Zuruecksetzen

## Eases
`none`, `power1..4.out|in|inOut`, `back.out(2)` (Ueberschwingen),
`elastic.out(1, 0.4)`, `bounce.out`, `steps(5)`, `expo.out`.
Faustregel: herein `*.out`, hinaus `*.in`, Hin-und-zurueck `*.inOut`.

## Plugins (alle kostenlos)
ScrollTrigger, ScrollSmoother, SplitText, Flip, Draggable, Inertia,
MotionPath, MotionPathHelper, DrawSVG, MorphSVG, Observer, ScrambleText,
Physics2D, PhysicsProps, CustomBounce, CustomWiggle, GSDevTools.

## Startwerte, die funktionieren
| Zweck | Dauer | Ease | Sonst |
|---|---|---|---|
| Einblenden | 0.35-0.5 s | power3.out | Weg 12-24 px, stagger 0.05 |
| Ausblenden | 0.2-0.3 s | power2.in | kuerzer als herein |
| Knopf druecken | 0.08-0.12 s | power2.out | scale 0.94, Rueckweg back.out(3) |
| Karte wechseln | 0.5-0.7 s | power2.inOut | |
| Scroll-Reveal | 0.4-0.6 s | power2.out | start "top 85%", einmal |
| Text Wort fuer Wort | 0.3-0.4 s | power2.out | stagger 0.02-0.05 |

## Haeufige Fehler
- `width`, `height`, `top`, `left` animieren statt `scale`, `x`, `y`
- `delay`-Ketten statt Timeline
- Einblendungen ueber 0,6 s: wirkt wie eine Diashow
- `prefers-reduced-motion` ignoriert
- ScrollTrigger ohne `once` oder ohne `revert` beim Abbau
- In React ohne Aufraeumen: alte Tweens laufen weiter
