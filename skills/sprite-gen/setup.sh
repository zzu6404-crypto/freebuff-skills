#!/usr/bin/env bash
# Klont Sprite Gen nach ./skills/sprite-gen, falls nicht vorhanden.
set -euo pipefail
DIR="skills/sprite-gen"
if [ ! -f "$DIR/SKILL.md" ]; then
  mkdir -p skills
  git clone --depth 1 https://github.com/aldegad/sprite-gen.git "$DIR"
fi
echo "Bereit: $DIR"
