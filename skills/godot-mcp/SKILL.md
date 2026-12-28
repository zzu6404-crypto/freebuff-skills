---
name: godot-mcp
description: "Godot MCP (Coding-Solo/godot-mcp, MIT): MCP-Server, der Godot-Projekte startet, Fehlermeldungen liest und Szenen, Skripte und Projekte steuert. Plugin 5 aus dem Reel DglFHf3hBou."
---

# Godot MCP

Quelle: https://github.com/Coding-Solo/godot-mcp (MIT). Plugin 5 aus dem Reel DglFHf3hBou. Es ist ein MCP-Server (Node/TypeScript), kein SKILL.md-Paket.

## Wo es liegt
- Vollständig geklont: `skills/godot-mcp/` mit `README.md`, `src/`, `scripts/`, `package.json`
- Fehlt es: `setup.sh` ausführen oder `git clone --depth 1 https://github.com/Coding-Solo/godot-mcp.git skills/godot-mcp`

## Benutzung
- Voraussetzungen: Godot Engine installiert, Node.js 18 oder neuer mit npm; ein MCP-fähiger Agent.
- Claude Code: `claude mcp add godot -- npx @coding-solo/godot-mcp`
  Mit Pfad: `claude mcp add godot -e GODOT_PATH=/pfad/zu/godot -- npx @coding-solo/godot-mcp`
- Andere Clients (JSON): `"command": "npx", "args": ["@coding-solo/godot-mcp"]`; vollständige Beispiele in `skills/godot-mcp/README.md`.
- Lokal bauen: `cd skills/godot-mcp && npm install && npm run build`, dann zeigt der Client auf `build/index.js`.
- Werkzeuge u. a.: Projekt starten/stoppen, Godot-Projekt ausführen und Fehler lesen, Szenen erstellen/bearbeiten, Skripte verwalten, Godot-Version abfragen.

## Grenzen
- In dieser Cloud sind weder Godot noch ein Godot-Projekt vorhanden → der Server ist hier nicht nutzbar, nur heruntergeladen und dokumentiert.
- Auf dem Rechner des Nutzers mit Godot und Node nutzbar.
