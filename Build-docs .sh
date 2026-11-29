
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
#!/usr/bin/env bash
# ============================================================
#  ساخت سایت Docsify از پوشه docs/ + کپی خروجی‌ها
#  Requires: pandoc, rsync (اختیاری)
# ============================================================
set -euo pipefail

SRC_DOCS="docs"
OUT_DIR="dist/site"
DIST="dist"

echo "→ آماده‌سازی پوشه انتشار..."
rm -rf "$OUT_DIR"
mkdir -p "$OUT_DIR/translations"

# ---------- کپی محتوا ----------
cp -r "$SRC_DOCS"/* "$OUT_DIR/"

# ---------- کپی خروجی‌ها ----------
[ -f "$DIST/bakhtiari-book.pdf" ] && cp "$DIST/bakhtiari-book.pdf" "$OUT_DIR/"
[ -f "$DIST/bakhtiari.html" ]     && cp "$DIST/bakhtiari.html"     "$OUT_DIR/"
[ -f "$DIST/bakhtiari.epub" ]     && cp "$DIST/bakhtiari.epub"     "$OUT_DIR/"
[ -f "$DIST/audio/bakhtiari-audiobook.mp3" ] && {
  mkdir -p "$OUT_DIR/audio"
  cp "$DIST/audio/bakhtiari-audiobook.mp3" "$OUT_DIR/audio/"
}

# ---------- تولید index.html با Docsify ----------
cat > "$OUT_DIR/index.html" <<'HTML'
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>فرهنگ جامع گویش بختیاری</title>
  <meta name="description" content="نخستین پلتفرم دیجیتال جامع مستندسازی، حفظ و انتشار گویش بختیاری">
  <meta property="og:title" content="فرهنگ جامع گویش بختیاری">
  <meta property="og:description" content="«صدای زاگرس، میراث فردا.»">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/docsify@4/lib/themes/vue.css">
  <style>
    :root { --theme-color: #14532d; }
    body { font-family: Vazirmatn, Tahoma, sans-serif; }
    .sidebar { background: #f0fdf4; }
    .sidebar a { color: #166534; }
    .sidebar a.active { color: #16a34a; font-weight: bold; }
    .app-name { color: #14532d; }
    .markdown-section h1 { color: #14532d; border-right: 4px solid #16a34a; padding-right: 10px; }
    .markdown-section h2 { color: #14532d; }
    .markdown-section table th { background: #f0fdf4; color: #14532d; }
    .markdown-section code { direction: ltr; }
  </style>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;700&display=swap">
</head>
<body>
  <div id="app">در حال بارگذاری…</div>
  <script>
    window.$docsify = {
      name: 'فرهنگ جامع گویش بختیاری',
      repo: '',
      loadSidebar: true,
      subMaxLevel: 2,
      homepage: 'index.md',
      auto2top: true,
      search: {
        placeholder: 'جست‌وجو…',
        noData: 'نتیجه‌ای یافت نشد',
        paths: 'auto',
        depth: 3
      },
      copyCode: { buttonText: 'کپی' },
      pagination: { previousText: 'قبلی', nextText: 'بعدی' },
      rtl: true
    };
  </script>
  <script src="https://cdn.jsdelivr.net/npm/docsify@4"></script>
  <script src="https://cdn.jsdelivr.net/npm/docsify@4/lib/plugins/search.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/docsify@4/lib/plugins/pagination.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/docsify@4/lib/plugins/copy-code.min.js"></script>
</body>
</html>
HTML

# ---------- 404 برای GitHub Pages ----------
cp "$OUT_DIR/index.html" "$OUT_DIR/404.html"

# ---------- CNAME اختیاری ----------
[ -f "$SRC_DOCS/CNAME" ] && cp "$SRC_DOCS/CNAME" "$OUT_DIR/"

echo "✓ سایت آماده است در $OUT_DIR"
