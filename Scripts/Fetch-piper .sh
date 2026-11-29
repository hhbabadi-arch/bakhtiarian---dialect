#!/usr/bin/env bash
set -euo pipefail
DEST="${1:-models}"
mkdir -p "$DEST"
cd "$DEST"

BASE="https://huggingface.co/rhasspy/piper-voices/resolve/main/fa/fa_IR/amir/medium"
for f in fa_IR-amir-medium.onnx fa_IR-amir-medium.onnx.json; do
    [ -f "$f" ] || curl -L -o "$f" "$BASE/$f?download=true"
done
echo "✓ مدل در $DEST آماده است"
