---
name: godogen
description: "Godogen (htdt/godogen, MIT): Skills engine-guide und asset-gen – baut Spiele mit Godot 4, Bevy, Babylon.js, three.js oder HTML und erzeugt Bilder, Sprites, 3D-Modelle und Sound. Plugin 2 aus dem Reel DglFHf3hBou."
---

# Godogen

Quelle: https://github.com/htdt/godogen (MIT). Plugin 2 aus dem Reel DglFHf3hBou. Zwei Skills: **engine-guide** und **asset-gen**.

## Wo es liegt
- Vollständig geklont: `skills/godogen/`
- Skill-Dateien: `skills/godogen/skills/engine-guide/SKILL.md` (5 KB) und `skills/godogen/skills/asset-gen/SKILL.md` (8 KB)
- Weitere Dateien: `engine-guide/{godot,godot-gdscript,bevy,babylon,threejs,html,setup}.md`; `asset-gen/{api,motion}.md` und `scripts/`
- Fehlt es: `setup.sh` ausführen oder `git clone --depth 1 https://github.com/htdt/godogen.git skills/godogen`

## Benutzung
- Vor dem Bauen oder Arbeiten an einem Spiel: den passenden Engine-Guide lesen. Für Browser/three.js → `engine-guide/threejs.md`; Godot 4 → `godot.md` oder `godot-gdscript.md`.
- Für Grafik/Audio: `asset-gen/SKILL.md` lesen. Kosten vor der ersten bezahlten Generierung mit dem Nutzer klären.
- Lokal gratis nur mit NVIDIA-GPU (`godogen_assets`); sonst API-Keys nötig: `OPENAI_API_KEY`, `XAI_API_KEY`, `GEMINI_API_KEY`, `TRIPO_API_KEY`. Ohne Key und ohne GPU: keine Generierung, ehrlich sagen.
- Auf bestehendem Projekt (Oberpfalz Ride: three.js 0.187, Vite) ist `threejs.md` die erste Wahl. Nicht umbauen, nur bei Bedarf anwenden.
- Installation laut README: `npx skills add htdt/godogen` (braucht Node), oder das vorhandene Clone nutzen.

## Grenzen
- In dieser Cloud ohne GPU und ohne API-Keys laufen die Generatoren nicht. Die Anleitungen sind lesbar und anwendbar, die Asset-Erzeugung nicht.
