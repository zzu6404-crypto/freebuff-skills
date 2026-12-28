---
name: cartoon-2d-animation
description: "Make short hand-drawn style 2D cartoon clips (storytime animation, 5-20 s, 1080p, 24 fps, with voice, lip sync and sound) from an idea. Any image tool that accepts a reference picture makes the drawings; the agent writes the code that moves them. Use when asked for a 2D animation, cartoon clip, storytime video, animated character, or to animate a drawn character. Source: sanskarprajapati/claude-2D-animation (MIT)."
---

# 2D animation from generated drawings

Source: [sanskarprajapati/claude-2D-animation](https://github.com/sanskarprajapati/claude-2D-animation) (MIT, Copyright (c) 2026 sanskarprajapati). Freebuff adaptation: the account skill holds the workflow and a small bootstrap resource. On first use, the bootstrap fetches the complete pinned MIT source folder (scripts, references, character sheets, mouth charts and one-shot example) from GitHub. All craft and animation rules below are from the original.

## First use in each chat

`SKILL` below means `files/tools/2d-animation` in the current workspace.

1. Read `bootstrap.py` from this account skill with `cloud_read_skill(name="cartoon-2d-animation", resource="bootstrap.py")`. Write its content unchanged to `files/tools/2d-animation-bootstrap.py`.
2. Run `python3 files/tools/2d-animation-bootstrap.py`. It downloads only `skills/2d-animation/` and `LICENSE` from commit `7a4483b8a42da8a548b5bb510c349a2e7f255b46` with a sparse git checkout (about 4.5 MB) into `files/tools/2d-animation`, checks the commit and is idempotent. Do not ask permission for this routine, reversible download.
3. Then follow the steps below. The original `SKILL.md`, all scripts, references, binary assets and the example are now in `SKILL`.

If `SKILL` is read-only, copy `examples/one-shot` elsewhere and set `sys.path` in `shot.py` to `SKILL/scripts`.

**The idea:** an image model is good at drawing and bad at staying consistent over time. Code is exact but draws poorly. So the image tool makes a small number of key drawings from one locked character sheet, and Python plays them like a real animator would: held poses, wind-ups, in-betweens, overshoot, blinks, lip sync, sound. No video model and no training.

`SKILL` means the folder of this skill. The user's project is the folder you work in. Scripts read and write paths relative to the project.

```
project/  story.md   art/ (drawings)   audio/   shots/ (code)   tmp/   out/ (finished clip)
```

## Steps

Do them in this order. Each one saves you from redoing the next.

1. **Check the tools.** Make a venv in the project (`python3 -m venv .venv && source .venv/bin/activate`), run `pip install -r SKILL/requirements.txt`, then `python SKILL/scripts/doctor.py`. Needed: Python 3.10+, ffmpeg, opencv, numpy, pillow. The rest is optional (`references/setup.md`).
2. **Pick the image tool.** Use whatever the user already has: an MCP server or connector, an API key, or a website where they paste prompts and save the pictures. It must accept a reference picture. Read `references/image-tools.md`. If pictures cost money, tell the user the expected number and price, and get a yes before the first one.
3. **Write the story** in `story.md`: 3 to 5 shots, one joke or turn, few words, a different framing in each shot. The payoff must be *seen*, not only said. Ask the user only if the idea is missing.
4. **Lock the character.** Make 2 or 3 designs, let the user choose, then make the model sheet (4 views, 8 expressions). Prompts: `references/prompts.md`. The user may bring their own character, or use the two in `SKILL/assets/` (Theo, Dolly).
5. **Record the voice first**, one WAV per line. `scripts/voice.py` is free and local; any other voice works. Then `scripts/lips.py LINE.wav LINE.json` gives a mouth for every frame and prints when each word starts. Put the pose changes on those words.
6. **Make the drawings**, shot by shot. First picture of a shot: from the sheet. Every next picture: *edit the first one*, "same camera, same position, same size, only this changes". That keeps the drawings lined up. Look at every picture at full size and throw out the bad ones (list below).
7. **Animate.** Copy the pattern from `examples/one-shot/shot.py`. Read `references/motion.md` for timing and `references/engine.md` for the functions. Test with single frames before you render the whole shot.
8. **Sound.** `scripts/sfx.py` has soft effects, room tone and a mixer.
9. **Check, fix, check again.** `scripts/check.py out/clip.mp4`, then `scripts/frames.py` for contact sheets of **all** frames and big stills of every pose. Read the pictures. Two rounds at least.
10. **Fresh eyes.** Give the finished clip, and nothing about how it was made, to a new agent with the brief in `references/review.md`. Fix what is serious. Stop when a round gains little.

Then show the user the clip, and say plainly what is still weak. You can measure sound but not hear it: ask them to listen.

## Rules that make the difference

- **More drawings beat more warping.** A big pose change needs 1 to 3 drawn in-betweens. Plan 30 to 45 pictures for a first version of a 15 s clip, and 70 to 100 with several rounds of repairs. Quote the user these numbers.
- **Never** slide or zoom a still as the only motion, cross-fade between poses, or let everything wobble all the time.
- **Hold strong poses**, then change fast: hold, wind-up, in-between, new pose with overshoot, hold.
- **Same camera in one shot, same character in all shots.** Head size, number of leaves on the plant, side of the door handle, position of the sign: write them down and check them. These are the faults viewers call "AI".
- **Throw a picture out** when it has wrong fingers, a changed face, hair or clothes, another head size, extra lines, or gradients in a flat style.
- **Original characters only.** Do not make a character look like an existing cartoon, channel or person, do not put someone else's frames in the clip, and do not upload them as a reference. Studying craft (line, timing, framing) is fine.
- **Privacy.** Send no names, emails or file paths to image services. Never print or save API keys.
- **Money.** Never buy credits or change an account. Stop and tell the user when credits run out.

## Quick test

```bash
cd SKILL/examples/one-shot && python shot.py
```

Four drawings become a 3.5 s shot with lip sync, blinks, a wind-up, overshoot and sound. If that works, the engine works. If the skill folder is read-only, copy `examples/one-shot` elsewhere and set `sys.path` in `shot.py` to `SKILL/scripts`.
