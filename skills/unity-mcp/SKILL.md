---
name: unity-mcp
description: "Unity MCP / MCP for Unity (CoplayDev/unity-mcp, MIT): Brücke zwischen KI-Agent und Unity Editor – Szenen, GameObjects, C#-Skripte, Assets, Tests und Builds. Plugin 4 aus dem Reel DglFHf3hBou, inkl. Skill unity-mcp-skill."
---

# Unity MCP (MCP for Unity)

Quelle: https://github.com/CoplayDev/unity-mcp (MIT). Plugin 4 aus dem Reel DglFHf3hBou. Es ist ein MCP-Server plus der Skill `unity-mcp-skill`.

## Wo es liegt
- Vollständig geklont: `skills/unity-mcp/` (47 MB)
- Agent-Anleitung: `skills/unity-mcp/unity-mcp-skill/SKILL.md` (17 KB) mit `references/`
- Setup: `skills/unity-mcp/README.md`; Server unter `Server/`, Unity-Paket unter `MCPForUnity/`
- Fehlt es: `setup.sh` ausführen oder `git clone --depth 1 https://github.com/CoplayDev/unity-mcp.git skills/unity-mcp`

## Benutzung
- Voraussetzungen: Unity Editor 2021.3 LTS bis 6.x, Python 3.10 oder neuer mit `uv`. Kein Unity-Abo nötig, keine Anmeldung.
- Installation in Unity: Window → Package Manager → + → Add package from git URL (URL steht in `README.md`), dann Window → MCP for Unity → „Configure All Detected Clients“.
- Danach den Agenten mit `skills/unity-mcp/unity-mcp-skill/SKILL.md` arbeiten lassen: erst Editor-Zustand lesen, dann Tools wie `manage_gameobject`, `create_script`, `batch_execute`, danach Konsole prüfen.

## Grenzen
- In dieser Cloud gibt es keinen Unity Editor → der Server ist hier nicht ausführbar, nur heruntergeladen und dokumentiert.
- Auf dem Rechner des Nutzers mit installiertem Unity nutzbar.
