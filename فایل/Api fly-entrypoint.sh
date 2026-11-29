
#!/usr/bin/env sh
set -e

# اگر پایگاه داده وجود ندارد، بساز
if [ ! -f "$BAKHTIARI_DB_PATH" ]; then
    echo "→ ساخت پایگاه داده..."
    python /app/scripts/import/import.py \
        --db "$BAKHTIARI_DB_PATH" \
        --schema /app/scripts/import/schema.sql \
        --lexicon /app/data/lexicon-quinquelingual-complete.json \
        --folklore /app/data/folklore.json \
        --locations /app/data/locations.json
fi

echo "→ شروع API..."
exec uvicorn api.main:app --host 0.0.0.0 --port "${PORT:-8000}"
