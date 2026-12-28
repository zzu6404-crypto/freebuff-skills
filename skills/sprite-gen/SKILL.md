---
name: sprite-gen
description: "Sprite Gen (aldegad/sprite-gen, Apache-2.0): macht aus einer Zeichnung Sprites, Lauf-/Angriffs-Animationen, Atlanten, GIFs und kurze Videos (Provider: Codex/GPT, Grok, Higgsfield, Gemini u. a.). Plugin 3 aus dem Reel DglFHf3hBou."
---

# Sprite Gen

Quelle: https://github.com/aldegad/sprite-gen (Apache-2.0), laut SKILL.md Version 4.7.0. Plugin 3 aus dem Reel DglFHf3hBou.

## Wo es liegt
- Vollständig geklont: `skills/sprite-gen/` (enthält `SKILL.md`, `docs/`, `scripts/`, `sprite_gen/`, `pyproject.toml`)
- Fehlt es: `setup.sh` ausführen oder `git clone --depth 1 https://github.com/aldegad/sprite-gen.git skills/sprite-gen`

## Benutzung
1. **Zuerst `skills/sprite-gen/SKILL.md` vollständig lesen.** Dort stehen Workflow, Provider-Wahl, Exit-Code 75 (Provider nicht verfügbar → fragen, nicht selbst umschalten) und Cloud-Regeln.
2. Python-Umgebung anlegen: `python3 -m venv .venv && .venv/bin/pip install -e skills/sprite-gen`, dann `.venv/bin/sprite-gen --help` (oder `pip install "sprite-gen"`).
3. Provider braucht Login oder Key: Codex/ChatGPT-Login, Grok, OpenAI, Gemini, Higgsfield oder Antigravity. Ohne Provider wird nichts erzeugt.
4. Zusatzprogramme je nach Aufgabe: `ffmpeg`, `img2webp`, `node`; für Video-Loops optional RIFE (`sprite-gen rife install`, ca. 830 MB Download).
5. `--provider cloud` nur, wenn der Nutzer es ausdrücklich will; es kostet SpriteGen-Guthaben.

## Grenzen
- In dieser Cloud gibt es keinen Provider-Login und keine API-Keys → Generierung hier nicht lauffähig. Der Skill und die Werkzeuge sind heruntergeladen und dokumentiert; auf dem Rechner des Nutzers mit Codex-Login oder API-Key nutzbar.
