---
name: threejs-materials-lighting
description: "Lights and shades three.js r187 scenes: standard, physical and unlit materials, lights, shadows, HDR environment lighting and tone mapping; fixes black or washed-out meshes and EffectComposer darkening."
---

Quelle: gamedev-skills/awesome-gamedev-agent-skills (Apache-2.0), skills/web-engines/threejs-materials-lighting. Unverändert übernommen.

# three.js materials and lighting

Makes three.js surfaces read correctly: the right material, a light rig, working shadows and image-based lighting (IBL). Patterns target **r187**. Lighting has been physically based since r155, so intensities from older tutorials look far too dark.

## When to use

- A mesh renders black or flat, a material choice is needed, lights or shadows are being added, or environment reflections (IBL) are being set up.
- Code constructs `MeshStandardMaterial`, `DirectionalLight` and similar, or sets `renderer.shadowMap.enabled`, `scene.environment` or `renderer.toneMapping`.
- Not for the renderer, camera and loop (`threejs-scene-setup`), loading models (`threejs-gltf-loading`), or custom GLSL shaders.

## Workflow

1. **Rule out geometry first.** Swap the material for `MeshNormalMaterial`. If the mesh is still missing, the problem is the camera, scale or loading, not lighting.
2. **Default to `MeshStandardMaterial`.** It reacts to lights and `scene.environment` and matches glTF's PBR model. Use `MeshPhysicalMaterial` only for clearcoat, transmission or sheen, and `MeshBasicMaterial` for unlit UI, sprites and flat colour.
3. **Light the scene**: an environment map or a hemisphere fill, plus one directional key light. Start the key at about 2 to 3.
4. **Turn on shadows in three places**: the renderer, the light, and each mesh's `castShadow` / `receiveShadow`. Then fit the light's shadow camera to the play area.
5. **Tag colour textures sRGB** and leave data maps (normal, roughness, metalness) linear.
6. **Choose a tone mapping curve** once, and finish any post-processing chain with `OutputPass`.
7. **Verify**.

## Patterns

### 1. PBR material under a key and fill

```js
import * as THREE from 'three';
const material = new THREE.MeshStandardMaterial({ color: 0xcc4444, roughness: 0.5, metalness: 0.0 });
scene.add(new THREE.HemisphereLight(0xbbddff, 0x443322, 1.0));
const key = new THREE.DirectionalLight(0xffffff, 2.5);
key.position.set(5, 10, 7);
scene.add(key);
```

### 2. Unlit material with a colour texture

```js
const tex = new THREE.TextureLoader().load('assets/logo.png');
tex.colorSpace = THREE.SRGBColorSpace;
const logo = new THREE.MeshBasicMaterial({ map: tex, transparent: true });
```

### 3. Shadows with a fitted shadow camera

```js
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFShadowMap;      // soft since r182
const sun = new THREE.DirectionalLight(0xffffff, 3);
sun.position.set(8, 12, 6);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
const cam = sun.shadow.camera;
cam.near = 1; cam.far = 40;
cam.left = -15; cam.right = 15; cam.top = 15; cam.bottom = -15;
scene.add(sun);
mesh.castShadow = true;
ground.receiveShadow = true;
```
For a level larger than the shadow frustum, move the light and its `target` with the player each frame instead of growing the frustum. Add the target to the scene (`scene.add(sun.target)`).

### 4. PBR texture set

```js
const loader = new THREE.TextureLoader();
const colorMap = loader.load('assets/brick_color.jpg');
colorMap.colorSpace = THREE.SRGBColorSpace;
const brick = new THREE.MeshStandardMaterial({
  map: colorMap,
  normalMap: loader.load('assets/brick_normal.jpg'),   // data maps stay linear
  roughnessMap: loader.load('assets/brick_rough.jpg'),
  metalness: 0,
});
```

### 5. Image-based lighting

```js
import { HDRLoader } from 'three/addons/loaders/HDRLoader.js';
new HDRLoader().load('assets/studio.hdr', (hdr) => {
  hdr.mapping = THREE.EquirectangularReflectionMapping;
  scene.environment = hdr;
});
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.0;
```
No HDR file? Use `RoomEnvironment` through `PMREMGenerator`.

## Verify

Probe the running build through Playwright: at least one light or an environment, `shadowMap: true` with a shadow-casting light, at least one caster when shadows are wanted, and no colour map missing `SRGBColorSpace`. Then take a screenshot and check that highlights face the key light and shadows land under objects.

## Gotchas

- **Mesh is pure black** → a lit material with no light and no `scene.environment`. Add one.
- **Too dark even with lights** → intensities from pre-r155 tutorials. Raise the key light to about 2 to 3 or add an environment map.
- **No shadows** → one of the three switches is missing: `renderer.shadowMap.enabled`, `light.castShadow`, or mesh `castShadow` / `receiveShadow`.
- **Shadows cut off or blocky** → fit the directional light's orthographic shadow camera, raise `shadow.mapSize`.
- **Shadow acne or floating shadows** → tune `shadow.bias` (small negative) and `shadow.normalBias`.
- **Colours washed out or too bright** → colour textures need `colorSpace = THREE.SRGBColorSpace`; data maps stay linear.
- **Dark and untoned once post-processing is added** → end the `EffectComposer` chain with `OutputPass`.
- **Environment light too strong or weak** → scale it with `scene.environmentIntensity`.
- **`PCFSoftShadowMap` logs a warning** → since r182 `PCFShadowMap` is already soft.
- **Point-light shadows tank the frame rate** → each renders the scene six times. Keep one shadow-casting directional light and fake the rest.

## Related skills

- `game-visuals` helps identify which highlight, reflection or shadow the player wants.
- `threejs-scene-setup`: renderer, camera and loop.
- `threejs-gltf-loading`: inspect materials in an imported model.
- `shader-programming`: custom shader effects.

## Version notes

Last verified: 2026-11-11 against three r187. r155 made physically based lighting the default; r163 added `scene.environmentIntensity`; r180 deprecated `RGBELoader` in favour of `HDRLoader`; r182 made `PCFShadowMap` soft; r183 repositioned `RoomEnvironment`; r187 rebuilt PMREMs on cube render targets. Shadow `mapSize` still defaults to 512 in r187.
