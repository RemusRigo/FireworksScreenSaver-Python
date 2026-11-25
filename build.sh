#!/usr/bin/env bash
#--------------------------------------------------------------------------------------------------
# FireworksSS: build.sh: builds the FireworksSS binary (Linux) with PyInstaller
#    (c) 2026 Remus Rigo
# Output: bin/Release/FireworksSS
# Needs: python3, python3-venv and python3-tk (e.g. sudo apt install python3-venv python3-tk)
#--------------------------------------------------------------------------------------------------
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$ROOT/FireworksSS/FireworksSS.py"
OUT="$ROOT/bin/Release"
WORK="$ROOT/build"
VENV="$WORK/venv"

python3 -c "import tkinter" 2>/dev/null || {
   echo "tkinter is missing: install it first (e.g. sudo apt install python3-tk)" >&2
   exit 1
}

# Private virtual environment, so PyInstaller doesn't touch the system Python
if [ ! -x "$VENV/bin/python" ]; then
   echo "Creating virtual environment..."
   python3 -m venv "$VENV"
fi
echo "Installing / updating PyInstaller..."
"$VENV/bin/python" -m pip install --upgrade --quiet pip pyinstaller

echo "Building..."
"$VENV/bin/python" -m PyInstaller --noconfirm --clean --onefile --windowed \
   --name FireworksSS \
   --exclude-module platform_win \
   --distpath "$OUT" \
   --workpath "$WORK" \
   --specpath "$WORK" \
   "$SRC"

cp -f "$ROOT"/*.md "$OUT"/ 2>/dev/null || true
cp -f "$ROOT"/*.txt "$OUT"/ 2>/dev/null || true
chmod +x "$OUT/FireworksSS"

echo
echo "Done: $OUT/FireworksSS"
