
# ---------- کپی محتوا ----------
cp -r "$SRC_DOCS"/* "$OUT_DIR/"

# پوشه en اگر وجود دارد
[ -d "$SRC_DOCS/en" ] && cp -r "$SRC_DOCS/en" "$OUT_DIR/"

# sitemap برای crawler
cat > "$OUT_DIR/sitemap.xml" <<'XML'
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://USER.github.io/REPO/</loc><priority>1.0</priority></url>
  <url><loc>https://USER.github.io/REPO/#/about</loc></url>
  <url><loc>https://USER.github.io/REPO/#/formal</loc></url>
  <url><loc>https://USER.github.io/REPO/#/press-release</loc></url>
  <url><loc>https://USER.github.io/REPO/#/newsletter</loc></url>
  <url><loc>https://USER.github.io/REPO/en/</loc><priority>0.9</priority></url>
  <url><loc>https://USER.github.io/REPO/en/#/about</loc></url>
</urlset>
XML

# robots.txt برای crawler
cat > "$OUT_DIR/robots.txt" <<'ROBOTS'
User-agent: Algolia Crawler
Allow: /

Sitemap: https://USER.github.io/REPO/sitemap.xml
ROBOTS
