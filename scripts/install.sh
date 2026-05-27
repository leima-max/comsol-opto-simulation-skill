#!/usr/bin/env sh
set -eu

TARGET="${1:-.}"
SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
python "$SCRIPT_DIR/install_skill.py" --target "$TARGET"
