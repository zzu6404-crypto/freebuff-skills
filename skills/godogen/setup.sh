#!/usr/bin/env bash
# Klont Godogen nach ./skills/godogen, falls nicht vorhanden.
set -euo pipefail
DIR="skills/godogen"
if [ ! -d "$DIR/skills/engine-guide" ]; then
  mkdir -p skills
  git clone --depth 1 https://github.com/htdt/godogen.git "$DIR"
fi
echo "Bereit: $DIR"
