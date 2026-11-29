
#!/usr/bin/env bash
# ============================================================
#  آپلود در archive.org
#  Requires: internetarchive CLI (pip install internetarchive)
#  Secrets: IA_ACCESS_KEY, IA_SECRET_KEY
# ============================================================
set -euo pipefail

IDENTIFIER="${1:-bakhtiari-dictionary-v$(date +%Y%m%d)}"
DIST="dist"

# ---------- احراز هویت ----------
ia configure --username "$IA_ACCESS_KEY" --password "$IA_SECRET_KEY" >/dev/null

# ---------- آماده‌سازی پوشه آپلود ----------
UPLOAD_DIR="build/ia-upload"
rm -rf "$UPLOAD_DIR" && mkdir -p "$UPLOAD_DIR"

cp "$DIST/bakhtiari-book.pdf"   "$UPLOAD_DIR/"
cp "$DIST/bakhtiari.epub"       "$UPLOAD_DIR/"
cp "$DIST/bakhtiari.html"       "$UPLOAD_DIR/"
[ -f "$DIST/audio/bakhtiari-audiobook.mp3" ] && \
    cp "$DIST/audio/bakhtiari-audiobook.mp3" "$UPLOAD_DIR/"
cp "src/cover.jpg"              "$UPLOAD_DIR/" 2>/dev/null || true

# ---------- فایل متادیتا ----------
cat > "$UPLOAD_DIR/metadata.txt" <<META
mediatype: texts
collection: opensource
title: فرهنگ جامع گویش بختیاری — Comprehensive Dictionary of the Bakhtiari Dialect
creator: [تیم پروژه]
date: $(date +%Y-%m-%d)
language: fas
licenseurl: https://creativecommons.org/licenses/by/4.0/
subject: Bakhtiari; Iranian languages; language documentation; lexicography
description: |
  نخستین پلتفرم دیجیتال جامع مستندسازی، حفظ و انتشار گویش بختیاری.
  بیش از ۲٬۳۶۵ مدخل واژگانی با آوانگاری IPA، صرف افعال، فولکلور غنی و آرشیو صوتی استاندارد ELAR.

  The first comprehensive digital platform for documenting, preserving and
  disseminating the Bakhtiari dialect, with over 2,365 lexical entries,
  IPA transcription, verb conjugation, folklore, and an ELAR-compliant
  audio archive.

  ISO 639-3: bqi — Glottolog: bakh1245
identifier: $IDENTIFIER
META

# ---------- آپلود ----------
echo "→ آپلود در archive.org (identifier: $IDENTIFIER)..."
ia upload "$IDENTIFIER" "$UPLOAD_DIR" \
    --metadata="mediatype:texts" \
    --metadata="collection:opensource" \
    --retries 5 \
    --verbose

# ---------- خروجی ----------
echo "✓ منتشر شد: https://archive.org/details/$IDENTIFIER"
