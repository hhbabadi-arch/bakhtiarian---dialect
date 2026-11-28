#!/usr/bin/env python3
"""
تبدیل PDF به EPUB3 Fixed-Layout:
  1. pdftocairo -svg هر صفحه → SVG
  2. pdftotext هر صفحه → لایه متن مخفی (دسترس‌پذیری + جست‌وجو)
  3. بسته‌بندی EPUB3 FXL
"""
import subprocess, os, sys, shutil, zipfile, json
from pathlib import Path
from lxml import etree

PDF = sys.argv[1] if len(sys.argv) > 1 else "dist/bakhtiari-pocket.pdf"
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else "dist/bakhtiari-fxl.epub")
WORK = Path("build/fxl")
TITLE_FA = "فرهنگ جامع گویش بختیاری"

if WORK.exists(): shutil.rmtree(WORK)
(WORK / "OEBPS" / "pages").mkdir(parents=True)
(WORK / "META-INF").mkdir()

# ---------- ۱. استخراج ابعاد صفحه ----------
print("→ خواندن ابعاد صفحه...")
info = subprocess.check_output(["pdfinfo", PDF], text=True)
for line in info.splitlines():
    if line.startswith("Page size:"):
        w, h = line.split(":")[1].strip().split(" x ")[:2]
        W, H = float(w.split()[0]), float(h.split()[0])
print(f"  ابعاد: {W}×{H} pt")

# ---------- ۲. رندر SVG + استخراج متن ----------
print("→ رندر صفحه‌به‌صفحه...")
npages = int(subprocess.check_output(["pdfinfo", PDF], text=True).split("Pages:")[1].split()[0])

for i in range(1, npages + 1):
    svg = WORK / "OEBPS" / "pages" / f"page-{i:04d}.svg"
    txt = WORK / "OEBPS" / "pages" / f"page-{i:04d}.txt"
    subprocess.run(
        ["pdftocairo", "-svg", "-f", str(i), "-l", str(i), str(PDF), str(svg)],
        check=True, capture_output=True
    )
    # pdftocairo با -svg یک فایل می‌سازد؛ تغییر نام
    produced = Path(str(svg))
    if not produced.exists():
        produced = Path(str(PDF).replace(".pdf", f"-{i}.svg"))
    subprocess.run(
        ["pdftotext", "-f", str(i), "-l", str(i), "-layout", str(PDF), str(txt)],
        check=True, capture_output=True
    )

# ---------- ۳. ساخت XHTML هر صفحه ----------
print("→ ساخت XHTML...")
for i in range(1, npages + 1):
    svg = WORK / "OEBPS" / "pages" / f"page-{i:04d}.svg"
    txt = WORK / "OEBPS" / "pages" / f"page-{i:04d}.txt"
    if not svg.exists():
        continue
    svg_data = svg.read_text(encoding="utf-8")
    text_data = txt.read_text(encoding="utf-8").strip() if txt.exists() else ""

    # حذف XML declaration از SVG
    if svg_data.startswith("<?xml"):
        svg_data = svg_data.split("?>", 1)[1].strip()

    xhtml = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:epub="http://www.idpf.org/2007/ops"
      lang="fa" dir="rtl">
<head>
  <meta charset="UTF-8"/>
  <title>صفحه {i}</title>
  <meta name="viewport" content="width={W}, height={H}"/>
  <style>
    html, body {{ margin:0; padding:0; width:100%; height:100%; overflow:hidden; }}
    .page {{ position:relative; width:{W}px; height:{H}px; }}
    .page svg {{ position:absolute; top:0; left:0; width:{W}px; height:{H}px; }}
    .text-layer {{
      position:absolute; top:0; left:0; width:{W}px; height:{H}px;
      color:transparent; font-size:1px; overflow:hidden;
      pointer-events:none; user-select:text;
    }}
    .text-layer::selection {{ background: rgba(22,163,74,0.3); }}
  </style>
</head>
<body>
  <div class="page">
    {svg_data}
    <div class="text-layer" aria-hidden="false">{_escape(text_data)}</div>
  </div>
</body>
</html>"""
    (WORK / "OEBPS" / "pages" / f"page-{i:04d}.xhtml").write_text(xhtml, encoding="utf-8")


def _escape(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


# ---------- ۴. فایل‌های EPUB3 ----------
print("→ ساخت بسته EPUB3 FXL...")

# mimetype
(WORK / "mimetype").write_text("application/epub+zip", encoding="utf-8")

# container.xml
container = """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>"""
(WORK / "META-INF" / "container.xml").write_text(container, encoding="utf-8")

# content.opf
manifest_items = []
spine_items = []
for i in range(1, npages + 1):
    if (WORK / "OEBPS" / "pages" / f"page-{i:04d}.xhtml").exists():
        manifest_items.append(f'<item id="p{i:04d}" href="pages/page-{i:04d}.xhtml" media-type="application/xhtml+xml"/>')
        spine_items.append(f'<itemref idref="p{i:04d}"/>')

opf = f"""<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="bookid">urn:uuid:bakhtiari-fxl-2026</dc:identifier>
    <dc:title>{TITLE_FA}</dc:title>
    <dc:language>fa</dc:language>
    <dc:creator>[تیم پروژه]</dc:creator>
    <dc:rights>CC-BY-4.0</dc:rights>
    <meta property="dcterms:modified">2026-11-16T00:00:00Z</meta>
    <meta property="rendition:layout">pre-paginated</meta>
    <meta property="rendition:spread">auto</meta>
    <meta property="rendition:orientation">auto</meta>
  </metadata>
  <manifest>
    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
    <item id="css" href="styles.css" media-type="text/css"/>
    {chr(10).join(manifest_items)}
  </manifest>
  <spine>
    {chr(10).join(spine_items)}
  </spine>
</package>"""
(WORK / "OEBPS" / "content.opf").write_text(opf, encoding="utf-8")

# nav.xhtml
nav = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="fa" dir="rtl">
<head><meta charset="UTF-8"/><title>فهرست</title></head>
<body>
  <nav epub:type="toc"><h1>فهرست مطالب</h1>
    <ol>
      <li><a href="pages/page-0001.xhtml">جلد</a></li>
      {''.join(f'<li><a href="pages/page-{i:04d}.xhtml">صفحه {i}</a></li>' for i in range(2, min(npages, 10)+1))}
    </ol>
  </nav>
</body></html>"""
(WORK / "OEBPS" / "nav.xhtml").write_text(nav, encoding="utf-8")

# styles.css
(WORK / "OEBPS" / "styles.css").write_text(
    "body{margin:0;padding:0;background:#000;} .page{page-break-after:always;}",
    encoding="utf-8"
)

# ---------- ۵. بسته‌بندی ZIP ----------
print("→ بسته‌بندی...")
OUT.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    # mimetype باید اول و بدون فشرده‌سازی باشد
    z.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
    for root, _, files in os.walk(WORK):
        for f in files:
            full = Path(root) / f
            rel = full.relative_to(WORK)
            if rel.name == "mimetype":
                continue
            z.write(full, rel)

print(f"✓ FXL EPUB → {OUT} ({OUT.stat().st_size // 1024} KB, {npages} صفحه)")
