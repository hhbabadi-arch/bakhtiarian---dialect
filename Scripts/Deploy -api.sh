#!/usr/bin/env bash
# استقرار API روی Fly.io
set -euo pipefail

APP="${1:-bakhtiari-api}"
REGION="${2:-fra}"

echo "→ بررسی ورود..."
fly auth whoami >/dev/null 2>&1 || { echo "✗ ابتدا fly auth login"; exit 1; }

echo "→ ساخت برنامه (اگر وجود ندارد)..."
if ! fly apps list | grep -q "$APP"; then
    fly apps create "$APP" --org personal
fi

echo "→ ساخت volume (اگر وجود ندارد)..."
if ! fly volumes list -a "$APP" | grep -q "bakhtiari_data"; then
    fly volumes create bakhtiari_data -a "$APP" -r "$REGION" -s 1
fi

echo "→ استقرار..."
fly deploy -a "$APP" --remote-only

echo "→ بررسی وضعیت..."
fly status -a "$APP"

echo ""
echo "✓ API در دسترس: https://$APP.fly.dev"
echo "  مستندات: https://$APP.fly.dev/docs"
