#!/usr/bin/env bash
# OBLITERATUS installieren und pruefen.
# Aufruf:  bash setup-obliteratus.sh [ZIELORDNER] [cpu|cu121|cu124]
# Danach:  <ZIELORDNER>/.venv/bin/obliteratus --help
set -euo pipefail

DEST="${1:-$PWD/OBLITERATUS}"
TORCH_VARIANT="${2:-cpu}"

python3 - <<'PY'
import sys
if sys.version_info < (3, 11):
    sys.exit("OBLITERATUS braucht Python >= 3.11 (gefunden: %s)" % sys.version.split()[0])
PY

if [ ! -d "$DEST/.git" ]; then
  git clone --depth 1 https://github.com/elder-plinius/OBLITERATUS.git "$DEST"
fi
cd "$DEST"

if [ ! -x .venv/bin/python ]; then
  python3 -m venv .venv
fi
.venv/bin/pip install -q --upgrade pip setuptools wheel

case "$TORCH_VARIANT" in
  cpu)   .venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu ;;
  cu121) .venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cu121 ;;
  cu124) .venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cu124 ;;
  *) echo "Unbekannte Torch-Variante: $TORCH_VARIANT (cpu|cu121|cu124)" >&2; exit 2 ;;
esac

.venv/bin/pip install -e .

echo "--- Version:"
.venv/bin/obliteratus --version
echo "--- Kommandos:"
.venv/bin/obliteratus --help | head -5
echo "--- Modellbibliothek (Tiny):"
.venv/bin/obliteratus models --tier tiny | head -20
echo
echo "Fertig. Kleiner Testlauf auf CPU (einige Minuten):"
cat <<'EOF'
  export HF_HOME=${HF_HOME:-/tmp/hf}
  export OBLITERATUS_PHASE_ADMISSION=off   # nur noetig, wenn /sys/fs/cgroup nicht lesbar ist
  .venv/bin/obliteratus obliterate HuggingFaceTB/SmolLM2-135M-Instruct \
      --method basic --device cpu --dtype float32 \
      --output-dir ./liberated --max-seq-length 128
  .venv/bin/obliteratus verify-checkpoint ./liberated
EOF
