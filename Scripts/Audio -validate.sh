
#!/usr/bin/env bash
# بررسی انطباق فایل‌های صوتی با استاندارد آرشیو
set -euo pipefail
CORPUS="${1:-corpus}"

fail=0
for wav in "$CORPUS/audio"/*.wav; do
  [ -f "$wav" ] || continue
  base=$(basename "$wav" .wav)

  # نام‌گذاری
  if ! [[ "$base" =~ ^bqi-SPK[0-9]{2}-[0-9]{4}-[0-9]{3}$ ]]; then
    echo "✗ نام‌گذاری نامعتبر: $base"; fail=1
  fi

  # فراداده
  [ -f "$CORPUS/metadata/$base.eaf" ]  || { echo "✗ EAF ندارد: $base"; fail=1; }
  [ -f "$CORPUS/metadata/$base.json" ] || { echo "✗ bundle.json ندارد: $base"; fail=1; }

  # مشخصات فنی
  sr=$(ffprobe -v error -select_streams a:0 -show_entries stream=sample_rate -of csv=p=0 "$wav")
  ch=$(ffprobe -v error -select_streams a:0 -show_entries stream=channels -of csv=p=0 "$wav")
  if [ "$sr" != "48000" ] || [ "$ch" != "1" ]; then
    echo "✗ مشخصات نامنطبق: $base (sr=$sr, ch=$ch)"; fail=1
  fi
done

[ "$fail" -eq 0 ] && echo "✓ همه فایل‌ها منطبق با استاندارد ELAR" || exit 1
