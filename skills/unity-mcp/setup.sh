#!/usr/bin/env bash
# Klont Unity MCP nach ./skills/unity-mcp, falls nicht vorhanden.
set -euo pipefail
DIR="skills/unity-mcp"
if [ ! -f "$DIR/unity-mcp-skill/SKILL.md" ]; then
  mkdir -p skills
  git clone --depth 1 https://github.com/CoplayDev/unity-mcp.git "$DIR"
fi
echo "Bereit: $DIR"
