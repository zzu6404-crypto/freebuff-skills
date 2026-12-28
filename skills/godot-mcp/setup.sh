#!/usr/bin/env bash
# Klont Godot MCP nach ./skills/godot-mcp, falls nicht vorhanden.
set -euo pipefail
DIR="skills/godot-mcp"
if [ ! -f "$DIR/package.json" ]; then
  mkdir -p skills
  git clone --depth 1 https://github.com/Coding-Solo/godot-mcp.git "$DIR"
fi
echo "Bereit: $DIR"
