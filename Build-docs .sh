
# ---------- PWA assets ----------
mkdir -p "$OUT_DIR/icons"
cp "$SRC_DOCS/manifest.json" "$OUT_DIR/"
cp "$SRC_DOCS/sw.js"         "$OUT_DIR/"
cp "$SRC_DOCS"/icons/*.png   "$OUT_DIR/icons/" 2>/dev/null || true

# ---------- Service Worker با VERSION به‌روز ----------
VERSION=$(date +%Y%m%d%H%M)
sed -i "s/const VERSION = .*/const VERSION = \"v1.2-$VERSION\";/" "$OUT_DIR/sw.js"

# ---------- robots.txt ----------
cat > "$OUT_DIR/robots.txt" <<'ROBOTS'
User-agent: *
Allow: /
Disallow: /sw.js
Disallow: /manifest.json
ROBOTS
