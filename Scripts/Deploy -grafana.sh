#!/usr/bin/env bash
set -euo pipefail

APP="bakhtiari-grafana-agent"
REGION="${1:-fra}"

echo "→ ساخت برنامه agent..."
fly apps create "$APP" --org personal 2>/dev/null || true

echo "→ تنظیم secrets (این‌ها را در Grafana Cloud بگیرید)..."
read -p "REMOTE_WRITE_URL: " RW_URL
read -p "REMOTE_WRITE_USER: " RW_USER
read -sp "GRAFANA_API_KEY: " GF_KEY; echo

fly secrets set -a "$APP" \
  REMOTE_WRITE_URL="$RW_URL" \
  REMOTE_WRITE_USER="$RW_USER" \
  GRAFANA_API_KEY="$GF_KEY"

echo "→ استقرار..."
fly deploy -a "$APP" --config fly-grafana.toml --remote-only
