---
name: gsap-motion
description: "Bewegung mit GSAP statt CSS-Gefummel: erzeugt eine Demoseite, an der sich Dauer, Versatz, Weg und Ease live drehen lassen, und hält die Regeln für Bewegung fest, die nicht nach Vorlage aussieht. Gilt bei Animationen, Scroll-Effekten, Einblenden, Spielgefühl im Browser und „das wirkt steif\"."
---

# Bewegung mit GSAP

GSAP ist eine Animationsbibliothek, keine Skill-Sammlung — aber eine, mit der sich „wirkt gebaut" in „wirkt gemacht" verwandeln lässt.

## 1. Erst die Demoseite, dann das Projekt
Das Werkzeug liegt als Ressource `motion.py` bei:
1. `cloud_read_skill(name="gsap-motion", resource="motion.py")`
2. nach `files/tools/motion.py` schreiben
3. `python3 files/tools/motion.py bewegung`
4. Dev-Server starten, `cloud_show_dev_server`, Kaskade, Timeline, Text, Knopf und Scroll durchklicken lassen

In `MOTION` oben im Skript stehen die Zahlen: `duration`, `stagger`, `distance`, `ease`, `press`. Diese Zahlen sind das Gefühl. Erst dort drehen, dann auf das echte Projekt übertragen.

## 2. Einbauen — der kürzeste Weg
```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15/dist/gsap.min.js"></script>
```
```js
gsap.fromTo('.card', { opacity: 0, y: 18 },
  { opacity: 1, y: 0, duration: 0.45, stagger: 0.06, ease: 'power3.out' });
```
Mit Node: `npm install gsap`, dann `import gsap from "gsap"`. Plugins einzeln importieren und `gsap.registerPlugin(...)` nicht vergessen.

## 3. Die Regeln, die den Unterschied machen
- **Nur `transform` und `opacity`** animieren. `width`, `height`, `top`, `left` ruckeln, weil der Browser neu rechnet.
- **Einblenden 0,3–0,5 s, `power3.out`.** Ausblenden kürzer und `power2.in`. Lange Einblendungen wirken wie eine Diashow.
- **Versatz (stagger) 0,03–0,08 s.** Mehr als 0,1 s zerfällt die Gruppe.
- **Nie mehr als 8 Dinge gleichzeitig.** Danach wirkt es wie ein Ladebalken.
- **Ein Gefühl pro Seite.** Hüpfen, Gleiten und Drehen gemischt sieht nach Vorlage aus.
- **Knöpfe reagieren auf `pointerdown`**, nicht auf `click` — 80 ms, `press: 0.94`, Rückweg `back.out(3)`.
- **Timeline statt Kette**: `gsap.timeline({ defaults: {...} })`, dann `.to(...)` in Reihenfolge. Ein `delay`-Friedhof ist kein Timing.
- **`prefers-reduced-motion` respektieren.** `gsap.matchMedia()` oder ein früher Ausstieg wie in der Demoseite.
- **Aufräumen**: in React `useGSAP()` aus `@gsap/react`, sonst `gsap.context(...)` und `revert()` beim Abbau. Sonst animieren Leichen weiter.

## 4. Nützliche Werkzeuge, alle kostenlos
ScrollTrigger (Scrollen), SplitText (Text in Wörter/Zeichen), Flip (Layoutwechsel), Draggable, MotionPath, DrawSVG, MorphSVG, Observer, ScrollSmoother.
Referenz mit Lizenz und API: `cloud_read_skill(name="gsap-motion", resource="references/gsap.md")`.

## 5. Lizenz — kurz und wichtig
Seit 3.13 (30. April 2025) ist GSAP samt aller früheren Bezahl-Plugins **kostenlos, auch kommerziell**. Es bleibt eine Lizenz, keine Gemeinfreiheit: verboten ist nur, damit einen visuellen No-Code-Animations-Baukasten zu bauen, der Webflow Konkurrenz macht, oder GSAP dafür zurückzuentwickeln. Für Websites, Apps, Spiele, Kundenarbeit: frei.

## 6. Prüfen
Kein „sieht flüssig aus" behaupten, ohne es gesehen zu haben. Nach dem Einbau: Demoseite oder Projekt im Vorschaufenster öffnen und dem Nutzer sagen, welche drei Dinge er anklicken soll.
