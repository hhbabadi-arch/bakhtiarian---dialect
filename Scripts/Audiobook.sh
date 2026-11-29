#!/usr/bin/env bash
# ============================================================
#  ساخت Audiobook فارسی از بخش‌های فارسی معیار
#  Requires: pandoc, piper, ffmpeg
#  NOTE: برای مدخل‌های بختیاری از TTS استفاده نشود.
# ============================================================
set -euo pipefail

SRC_MD="src/bakhtiari.md"
OUT_DIR="dist/audio"
VOICE_MODEL="${PIPER_MODEL:-fa_IR-amir-medium.onnx}"
VOICE_CFG="${VOICE_MODEL}.json"

mkdir -p "$OUT_DIR"

# ---------- ۱. استخراج بلوک‌های فارسی (بدون بلوک en) ----------
echo "→ استخراج متن فارسی..."
python3 <<'PY'
import re, pathlib
text = pathlib.Path("src/bakhtiari.md").read_text(encoding="utf-8")

# حذف front matter
text = re.sub(r"^---.*?---\n", "", text, flags=re.S)
# حذف بلوک‌های ::: en ... :::
text = re.sub(r"::: en.*?:::", "", text, flags=re.S)
# حذف بلوک‌های warn
text = re.sub(r"::: warn.*?:::", "", text, flags=re.S)
# حذف جدول‌ها (TTS جدول را بد می‌خواند)
text = re.sub(r"^\|.*\|\s*$", "", text, flags=re.M)
# حذف کد و آوانگاری
text = re.sub(r"`[^`]+`", "", text)
text = re.sub(r"[#*_>]", " ", text)
# یکدست‌سازی فاصله
text = re.sub(r"\n{2,}", "\n", text)
text = re.sub(r"[ \t]+", " ", text)

pathlib.Path("build/audio-input.txt").write_text(text.strip(), encoding="utf-8")
print(f"  → {len(text):,} کاراکتر برای TTS")
PY

# ---------- ۲. تقسیم به قطعه‌های ~۵۰۰ کاراکتری ----------
echo "→ تقسیم متن..."
python3 <<'PY'
import pathlib, re
text = pathlib.Path("build/audio-input.txt").read_text(encoding="utf-8")
# تقسیم بر اساس نقطه/ویرگول
chunks = re.split(r"(?<=[.؟!])\s+", text)
buf, parts, limit = "", [], 500
for c in chunks:
    if len(buf) + len(c) < limit:
        buf += c + " "
    else:
        if buf.strip(): parts.append(buf.strip())
        buf = c + " "
if buf.strip(): parts.append(buf.strip())

out = pathlib.Path("build/audio-chunks")
out.mkdir(parents=True, exist_ok=True)
for i, p in enumerate(parts, 1):
    (out / f"{i:04d}.txt").write_text(p, encoding="utf-8")
print(f"  → {len(parts)} قطعه در build/audio-chunks/")
PY

# ---------- ۳. TTS با Piper ----------
echo "→ TTS با Piper..."
for txt in build/audio-chunks/*.txt; do
    base=$(basename "$txt" .txt)
    out="$OUT_DIR/part-$base.wav"
    if [ ! -f "$out" ]; then
        piper \
          --model "$VOICE_MODEL" \
          --config "$VOICE_CFG" \
          --output_file "$out" < "$txt"
    fi
done

# ---------- ۴. ادغام با ffmpeg + افزودن سکوت بین قطعات ----------
echo "→ ادغام قطعات..."
ffmpeg -y -f lavfi -i "anullsrc=r=22050:cl=mono" -t 0.6 -q:a 9 build/silence.wav

: > build/concat.txt
for f in $(ls "$OUT_DIR"/part-*.wav | sort); do
    echo "file '$PWD/$f'" >> build/concat.txt
    echo "file '$PWD/build/silence.wav'" >> build/concat.txt
done

ffmpeg -y -f concat -safe 0 -i build/concat.txt \
       -c:a libmp3lame -b:a 96k -ar 22050 -ac 1 \
       "$OUT_DIR/bakhtiari-audiobook.mp3"

# ---------- ۵. پاک‌سازی ----------
rm -f build/silence.wav build/concat.txt

# ---------- ۶. گزارش ----------
SIZE=$(du -h "$OUT_DIR/bakhtiari-audiobook.mp3" | cut -f1)
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT_DIR/bakhtiari-audiobook.mp3" | awk '{printf "%d:%02d", $1/60, $1%60}')
echo ""
echo "✓ AudioBook: $OUT_DIR/bakhtiari-audiobook.mp3 ($SIZE، $DUR)"
echo "⚠ توجه: این نسخه صوتی فقط فارسی معیار است؛ مدخل‌های بختیاری از ELAR پخش شوند."
