---
name: threejs-scene-setup
description: "Sets up and debugs a plain three.js r187 game or 3D scene: import maps, Scene, PerspectiveCamera and WebGLRenderer, setAnimationLoop with Timer, resize, OrbitControls and WebGPURenderer."
---

Quelle: gamedev-skills/awesome-gamedev-agent-skills (Apache-2.0), skills/web-engines/threejs-scene-setup. Unverändert übernommen.

# three.js scene setup

Builds the base every three.js game needs: module loading, the scene, camera and renderer, one render loop, resize handling, and a resolution budget. Patterns target **r187**. Read the installed `three` version first; addons, defaults and deprecations move every release.

## When to use

- Bootstrapping a three.js scene, fixing a black or blank canvas, making the canvas responsive, setting up the loop, adding `OrbitControls`, or choosing between `WebGLRenderer` and `WebGPURenderer`.
- `package.json` depends on `three`, or code does `import * as THREE from 'three'`.
- Not for models and animation (`threejs-gltf-loading`), surface look, lights and shadows (`threejs-materials-lighting`), or React Three Fiber.

## Workflow

1. **Read `three` from `package.json` or the import map.** An existing project keeps its release unless the user asks to upgrade.
2. **Resolve `three` and `three/addons/`** with a bundler or an import map; addons live under `three/addons/...`.
3. **Create the scene, camera and renderer**, with the camera moved back from the origin and the pixel ratio capped.
4. **Prove the pipeline with an unlit mesh first** (`MeshNormalMaterial`). Only then switch to lit materials and add lights.
5. **Drive everything from `renderer.setAnimationLoop`** with a `Timer` and a clamped delta. Keep game state in plain objects and copy it onto meshes each frame. Meshes then stay a view, and state can be saved and tested without a GPU.
6. **Handle resize** (aspect, projection matrix, renderer size) and add `OrbitControls` while developing.
7. **Verify** with the Verify section.

## Patterns

### 1. Import map (no bundler)

```html
<canvas id="c"></canvas>
<script type="importmap">
{ "imports": { "three": "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js", "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.187.0/examples/jsm/" } }
</script>
<script type="module" src="./main.js"></script>
```
With Vite or webpack, `npm i three` and the same imports resolve without a map.

### 2. Scene, camera and renderer

```js
import * as THREE from 'three';
const canvas = document.querySelector('#c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.5));
renderer.setSize(window.innerWidth, window.innerHeight);
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x101018);
const camera = new THREE.PerspectiveCamera(60, window.innerWidth / window.innerHeight, 0.1, 100);
camera.position.set(3, 2, 5);
camera.lookAt(0, 0, 0);
const cube = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshNormalMaterial());
scene.add(cube);
Object.assign(window, { renderer, scene });
```

### 3. Render loop with Timer

```js
const timer = new THREE.Timer();        // replaces the deprecated THREE.Clock (r183+)
timer.connect(document);                // optional: no huge delta after a hidden tab
renderer.setAnimationLoop(() => {
  timer.update();                      // use performance.now(), like visibility reset
  const dt = Math.min(Math.max(timer.getDelta(), 0), 0.1);
  cube.rotation.x += dt;
  renderer.render(scene, camera);
});
```

### 4. Resize

```js
window.addEventListener('resize', () => {
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight);
});
```

### 5. OrbitControls

```js
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
// In the loop, before render: controls.update();
```

### 6. WebGPURenderer, only when needed

Stay on `WebGLRenderer` by default. Switch when the project needs TSL node materials or compute shaders; `WebGPURenderer` falls back to a WebGL 2 backend where WebGPU is missing. Custom GLSL (`ShaderMaterial`, `RawShaderMaterial`, `onBeforeCompile`) and `EffectComposer` passes do not carry over.

## Verify

1. `npm run build` (or `npx tsc --noEmit` with `@types/three` matching the `three` version) passes.
2. Using `WebGLRenderer`, run a headless browser check against the dev server. Wait until `renderer.info.render.calls > 0` and the frame counter advances, read `pageerror` and console errors, and take a screenshot.
3. Inspect the screenshot. An advancing frame counter and nonzero draw calls do not prove that textures and effects survived.

## Gotchas

- **`Failed to resolve module specifier "three"`** → no import map or bundler. Map both `"three"` and `"three/addons/"`; the addons entry must end with `/`.
- **Black canvas, no errors** → the camera sits inside or behind the object, or a lit material has no light. Move the camera back and test with `MeshNormalMaterial`.
- **Stretched view after resize** → the renderer was resized but `camera.aspect` and `updateProjectionMatrix()` were not updated.
- **Slow or hot on HiDPI and phones** → pixel ratio 2 draws four times the pixels of 1. Start at 1.25 to 1.5 and offer a resolution setting.
- **Simulation freezes after the tab returns** → in r186 and r187 a loop timestamp passed to `timer.update(time)` can precede the visibility reset and give a negative delta. Call `update()` with no argument and clamp.
- **`THREE.Clock: This module has been deprecated`** → since r183; use `THREE.Timer`.
- **Old tutorials use `<script src="three.min.js">` or `examples/js/...`** → removed in r148/r161. Use modules and an import map.
- **OrbitControls feel dead** → with `enableDamping` on, `controls.update()` must run every frame.
- **Canvas goes black after a GPU reset** → WebGL context lost; `WebGLRenderer` rebuilds its state on restore; test with `WEBGL_lose_context`.
- **`.render() called before the backend is initialized`** (WebGPURenderer) → `await renderer.init()` first.

## Version notes

Last verified: 2026-12-14 against three r187 (npm `three@0.187.0`).
- `Timer.update()` is unchanged between r186 and r187.
- Sources: r187 release notes, Migration Guide, r187 Timer.js, responsive rendering manual, WebGLRenderer.js context handling.
