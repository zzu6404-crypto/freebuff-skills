#!/usr/bin/env bash
# Klont Claude-Code-Game-Studios nach ./skills/claude-code-game-studios, falls nicht vorhanden.
set -euo pipefail
DIR="skills/claude-code-game-studios"
if [ ! -d "$DIR/.claude" ]; then
  mkdir -p skills
  git clone --depth 1 https://github.com/Donchitos/Claude-Code-Game-Studios.git "$DIR"
fi
echo "Bereit: $DIR"
