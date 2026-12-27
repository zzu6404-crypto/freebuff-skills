---
name: lemo-opuscar
description: "Kurzfilm komplett in Code: 99 Filmstile (Aquarell, Ukiyo-e, Blueprint, Swiss Motion, Daten-Story, Papiermodell, Screencast …) aus der Lemo-Opuscar-Bibliothek wählen und den Film Bild für Bild rendern lassen — mit eigener Stimme, Musik und Schnitt, ohne Videomodell und ohne Stockmaterial. Gilt bei \"mach ein Video/einen Clip/eine Animation im Stil X\", bei Erklärvideos und bei eigenen Stilvarianten."
---

# Lemo-Opuscar

The styles, guides and tools live in the Lemo-Opuscar library (github.com/lemomo-ai/lemo-opuscar). This skill fetches it and hands you over to it.

Author: Lemomo (@lemomo_ai), LemoLab. Code MIT, guides and style prompts CC BY-NC 4.0 with an extra permission to use them for your own films; credit "Lemo-Opuscar by Lemomo (LemoLab)" with a link when you pass the guides on.

1. **Get the library.** In this setup there is no bundled `scripts/` folder next to this file, so clone the repository and run its setup script from there:

```text
git clone --depth 1 https://github.com/lemomo-ai/lemo-opuscar.git
sh lemo-opuscar/plugin/skills/lemo-opuscar/scripts/setup.sh
```

It clones or updates the library (default `~/lemo-opuscar`; a clone the user is standing in is used as it is), lists any missing system tools (Node, ffmpeg, Python) and prints `LIB=<path>` on its last line.
2. **Install the core tools early.** Start `sh lemo-opuscar/plugin/skills/lemo-opuscar/scripts/setup.sh deps` right away, in the background if you can: it takes a few minutes the first time. Add `deps voice` or `deps music` later, only if the film needs them (`$LIB/TECHNIQUE.md` §1). Report missing system tools (Node, ffmpeg, Python) in your one round of questions; don't install system software yourself.
A style marked ✦ also needs an image generator the user provides (`$LIB/AGENTS.md`, Workflow, Brief). Packages a style needs (its `STYLE.md` lists them) you install yourself, into the project folder.
3. **Follow the library.** Read `$LIB/AGENTS.md` and do what it says, starting with **Start** (the user's own styles in `~/lemo-my-styles/`; when they started the skill without writing anything, the language question first, then the ways in): finding the style or making their own, the one round of questions, the treatment, production and delivery.

What changes in skill mode:

| | |
|---|---|
| Project folder | `<name>/` in the folder the user started from (lowercase letters, digits, hyphens; avoid `#` and `?` in the path). Wherever the guides say `films/<name>/`, read this folder |
| Running tools | from `$LIB`, with the project's absolute path: `cd "$LIB" && node core/render/still.mjs "<project>" 1.5 3` |
| Library files in pages | absolute URLs: `/core/lib.js`, `/node_modules/three/…` (the project is served at `/@film/`) |
| Library files in scripts and `build.sh` | `$LIB/…`, with `LIB=<path>` at the top of `build.sh`; never `../..` |
| Demo source | not downloaded. `sh lemo-opuscar/plugin/skills/lemo-opuscar/scripts/setup.sh demo <slug>`, only after your `TREATMENT.md` is written, to read its techniques; it is not meant to be rendered. An Edit & Documentary style is the exception: fetch it before the treatment to use the material tools its `STYLE.md` names in `demo/tools/` (`$LIB/AGENTS.md`, "Treatment first") |

Deliver what `$LIB/DIRECTOR.md` §11 lists, in the project folder, and tell the user where it is.

## Environment notes for this machine

- Node and ffmpeg may be missing or too old. Ubuntu 24.04 ships ffmpeg 6.1, which is too old; use a static ffmpeg build and put it on `PATH`.
- If headless Chrome fails with exit 127, the system libs `libnss3` and `libnspr4` are missing and cannot be installed without root: fetch the matching `.deb` files for the distro release, unpack them with `dpkg -x` into a local folder and set `LD_LIBRARY_PATH` before rendering.
- A film takes an agent roughly 30 to 60 minutes and a lot of tokens. Say that before starting, and keep the first one short.
