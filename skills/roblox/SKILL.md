---
name: roblox
description: "Make vertical \"In this town…\" narrator Shorts with glossy toy-like BLOCKY 3D avatars (big rounded head, box body, decal faces, beanies/spiky hair) in real Blender + EEVEE - neon night rooms, DOF, bloom, warm/cool/magenta lighting, the polished \"blocky game cinematic\" look - with OUR OWN characters (no game logos or branding). Includes the avatar builder, face-decal painter (neutral/angry/tired/happy/shock), a tested neon bedroom look scene, post bloom/vignette, and the story format with a repeated sound-word gag (\"push, push, push\" style). Use when the user wants a blocky-avatar / toy-like 3D render, a blocky character in Blender, or to extend this look."
---

# Blocky avatars in Blender (EEVEE look)

Builds vertical "In this town…" narrator Shorts with glossy toy-like BLOCKY 3D characters in real Blender 4.2+. Original characters only: the "NIGHT OWLS 09" kid in a blue knit beanie dribbling a basketball in a neon bedroom, and a tired neighbour in bed at 3:47. Never use game logos, UI or copied characters.

## Files and commands

Keep `scripts/`, `tex/`, `renders/` in the project folder. Requirements: Blender 4.2+, Python 3 with Pillow, ffmpeg (video only).

- `scripts/blocky_studio.py`: toolkit + scenes. `"$B" -b -P scripts/blocky_studio.py -- <kid|kidface|bed> <out.png> [pct] [samples]` (default 50, 48).
- `scripts/make_tex.py`: `python scripts/make_tex.py tex` (Pillow). Writes `face_<mood>_m.png`, `jersey.png`, `patch.png`, `clock.png`, `city.png`, `poster.png`. Finds a heavy font automatically; override with `BLOCKY_FONT=...`.
- `scripts/post.py`: `python scripts/post.py in.png out.jpg` (bloom, colour, vignette).
- Video: post frames to `_post/f_%04d.jpg`, then `ffmpeg -y -framerate 30 -i _post/f_%04d.jpg -i sfx.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -shortest out.mp4` (leave out the audio inputs for silent).

### Cloud / phone (Freebuff cloud, no GPU, no root)

EEVEE cannot start without a GPU. Use CPU Cycles instead:

`python scripts/make_tex.py tex`
`BLOCKY_ENGINE=cycles bash scripts/setup_cloud.sh -b -P scripts/blocky_studio.py -- kid renders/kid.png 50 48`
`python scripts/post.py renders/kid.png renders/kid_post.jpg`

`setup_cloud.sh` downloads Blender 4.2.9 LTS and the needed X/GL libraries to `/tmp` (Ubuntu 24.04, no root), then starts Blender. Tested on 2 cores: 50 % (540x960), 48 samples ≈ 100 s per still; 20 %, 16 samples ≈ 6 s. CPU video frames (30 fps) are too slow; make stills or very short clips. Start long renders with a 4–5 min timeout, one still per call.

## Look recipe

- **Render:** EEVEE raytracing, fast GI, AO (or Cycles CPU with `BLOCKY_ENGINE=cycles`); AgX "Medium High Contrast"; exposure 0.1 (0.6 blows out).
- **Lights:** cool window AREA `#6a7cff` 260 W; warm key ≤ 70 W (over 100 W burns skin); magenta POINT rim `#ff3ad8` 260 W; cyan floor bounce `#3ae0ff` 40 W; warm pendant 60 W.
- **Emissives:** magenta ceiling LED 18, cyan floor LED 14, city plane 2.2, red 3:47 clock. **Floor:** Brick planks (Scale 4, Row Height 0.16, Brick Width 1.4), roughness 0.55.
- **Cameras:** hero 20 mm low at ~0.4 m, f/2.2; face close-up 33 mm; bed from above the foot end 30 mm.

## Code map

- `Avatar(name, skin, shirt, shirt_img, pants, shoes, face, hair=None, beanie=None, sleeves=None, loc, yaw)`. Pivots: root, hips (0.82; ~0.66 for crouch), torso, neck, arms[L,R], legs[L,R]. `pose(arms=, legs=, head=, torso=)` degrees; arm y `+` swings LEFT arm out, `−` RIGHT arm out. Characters face −Y.
- Cylinder head (r 0.3, h 0.56) with 3D glossy eyes/brows and 3D mouth; moods neutral, angry, tired, happy, shock, yell. Knit beanie uses `tex/patch.png` (own owl mark).
- Bed: `root.rotation_euler = (-90°, 0, 0)`, root ~1.8 m before pillow at mattress top + 0.16. Spiky hair grows +Y; shoot from above.
- Dribble loop (to animate): 16 frames at 30 fps, ball under the palm, hip bob, torso sway; keyframe pivots.
- Pitfalls: `emit='img'` skips the colour path; keep the pendant clear of the camera; exposure 0.1 and key ≤ 70 W; no scale argument in `ImageChops.add`.

## Story format ("In this town…")

Rule plus one exception ("In this town everybody sleeps at night… except the kid above me.") → "You see, …" → three escalating failed fixes → twist payoff that turns annoyance into a win → punchline. Sound-word gag ("push, push, push…") on sped-up hard cuts with a big pop caption. ~2.5 words/s, hard cut every 1–2 s, eased push-in, low hero angles plus face close-ups. Captions 2–3 words, heavy condensed font, white with yellow key word, drop shadow. Deep calm narrator; word times via faster-whisper.

## Visual target (supplied reference images)

Hero: low wide crouch facing camera, blue ribbed beanie with white owl patch and pom, black jersey with teal trim and `NIGHT OWLS` / `09`, orange ball between white shoes; neon room with magenta top LED, cyan floor LED, pendant glow, city window left, pink `HOOP DREAMS` poster right. Close-up: 33 mm portrait, knit ribs, glossy angry eyes, teal collar, purple bokeh. Bed: from above the foot end, tired neighbour, spiky hair, eye bags/veins, blue blanket, headboard LED, city window top-left.
