---
name: claude-code-game-studios
description: "Komplettes KI-Game-Studio (Donchitos/Claude-Code-Game-Studios, MIT): 49 Agenten, 75 Skills, Hooks und Vorlagen für Claude Code – aus einer Spielidee wird Brief, Prototyp, Test und fertiges Spiel. Aus dem Instagram-Reel DglFHf3hBou."
---

# Claude Code Game Studios

Quelle: https://github.com/Donchitos/Claude-Code-Game-Studios (MIT). Plugin 1 aus dem Reel DglFHf3hBou von agi_point.

## Wo es liegt
- In diesem Projekt vollständig geklont: `skills/claude-code-game-studios/` (13 MB)
- Fehlt es: `setup.sh` ausführen oder `git clone --depth 1 https://github.com/Donchitos/Claude-Code-Game-Studios.git skills/claude-code-game-studios`
- Inhalt: `.claude/skills/` (75 Skills), `.claude/agents/` (49 Agenten), `.claude/docs/`, `design/`, `production/`, `project.yaml`, `README.md`

## Benutzung
1. Für ein neues Spiel: `.claude/` und die Vorlagen in das Zielprojekt kopieren (oder das Repo als Vorlage nehmen), dann Claude Code im Projekt starten.
2. Einstieg: `/help` listet alle Befehle; `/prototype <Idee>` stellt eine kurze Fragerunde, schreibt `design/game-brief.md` und baut einen spielbaren Browser-Prototyp in `prototypes/<name>/`.
3. Weiter: `/next-step`, `/brainstorm`, `/create-stories` → `/dev-story` → `/story-done`, `/playtest-report`, `/cut`, `/launch-checklist`.
4. Jeden Befehl gibt es als Skill: vor Benutzung `.claude/skills/<name>/SKILL.md` lesen.
5. Dieses Projekt (Oberpfalz Ride) ist three.js/Vite. Engine-Setup-Passagen für Godot/Unity gelten hier nicht; Design-, QA- und Review-Skills schon.

## Grenzen
- Für Claude Code gebaut (Slash-Befehle, Hooks). In Freebuff gibt es keine Slash-Befehle: Skill als Anleitung lesen und die Schritte selbst ausführen.
- Kein Ersatz für den bestehenden Konto-Skill `game-studio` (Kurzfassung); dieser hier ist die ungekürzte Sammlung.
