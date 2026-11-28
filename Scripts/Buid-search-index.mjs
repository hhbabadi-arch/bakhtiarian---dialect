#!/usr/bin/env node
/* ============================================================
   ساخت ایندکس جست‌وجو از فایل‌های Markdown
   Requires: Node 18+
   Usage: node scripts/build-search-index.mjs
   ============================================================ */
import { readFileSync, writeFileSync, readdirSync, statSync } from "node:fs";
import { join, relative, basename } from "node:path";

const DOCS_DIR = "docs";
const OUT_FILE = "dist/site/search-index.json";

// ---------- نرمال‌سازی فارسی ----------
function normalizePersian(text) {
  return text
    .replace(/[يی]/g, "ی")
    .replace(/[كک]/g, "ک")
    .replace(/[أإآا]/g, "ا")
    .replace(/[ةه]/g, "ه")
    .replace(/[ؤو]/g, "و")
    .replace(/\u200c/g, " ")  // ZWNJ → فاصله برای ایندکس
    .replace(/[\u064B-\u065F]/g, "")  // اعراب
    .replace(/\s+/g, " ")
    .toLowerCase()
    .trim();
}

// ---------- پیمایش بازگشتی ----------
function walk(dir, files = []) {
  for (const entry of readdirSync(dir)) {
    const full = join(dir, entry);
    const stat = statSync(full);
    if (stat.isDirectory()) {
      if (!entry.startsWith("_") && entry !== "node_modules") {
        walk(full, files);
      }
    } else if (entry.endsWith(".md")) {
      files.push(full);
    }
  }
  return files;
}

// ---------- استخراج بخش‌ها ----------
function extractSections(content, filePath) {
  const lines = content.split("\n");
  const sections = [];
  let current = { heading: "", level: 0, body: [] };

  for (const line of lines) {
    const h = line.match(/^(#{1,6})\s+(.+)$/);
    if (h) {
      if (current.body.length > 0 || current.heading) {
        sections.push({ ...current });
      }
      current = { heading: h[2].trim(), level: h[1].length, body: [] };
    } else {
      // حذف کد، لینک‌های مارک‌داون، نشانه‌گذاری
      const cleaned = line
        .replace(/```[\s\S]*?```/g, "")
        .replace(/`[^`]+`/g, "")
        .replace(/!\[([^\]]*)\]\([^)]+\)/g, "$1")
        .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
        .replace(/[*_~]/g, "")
        .replace(/^>\s?/gm, "")
        .replace(/^[-*+]\s+/gm, "")
        .replace(/^\d+\.\s+/gm, "")
        .trim();
      if (cleaned) current.body.push(cleaned);
    }
  }
  if (current.body.length > 0 || current.heading) {
    sections.push(current);
  }

  return sections.map((s, i) => ({
    id: `${relative(DOCS_DIR, filePath).replace(/\.md$/, "")}#${i}`,
    path: relative(DOCS_DIR, filePath),
    url: `#/${relative(DOCS_DIR, filePath).replace(/\.md$/, "")}`,
    heading: s.heading,
    level: s.level,
    body: s.body.join(" "),
    lang: filePath.startsWith("docs/en/") ? "en" : "fa",
  }));
}

// ---------- ساخت ----------
const files = walk(DOCS_DIR);
const docs = [];

for (const f of files) {
  const content = readFileSync(f, "utf-8");
  const sections = extractSections(content, f);
  for (const s of sections) {
    if (!s.body && !s.heading) continue;
    docs.push({
      id: s.id,
      path: s.path,
      url: s.url,
      heading: s.heading,
      text: s.body.slice(0, 800),       // محدود کردن طول برای ایندکس
      heading_norm: normalizePersian(s.heading),
      text_norm: normalizePersian(s.body).slice(0, 800),
      lang: s.lang,
    });
  }
}

// ---------- ذخیره ----------
const out = {
  version: "1.0",
  generated: new Date().toISOString(),
  count: docs.length,
  docs,
};

writeFileSync(OUT_FILE, JSON.stringify(out));
const sizeKB = (JSON.stringify(out).length / 1024).toFixed(1);
console.log(`✓ Index built: ${docs.length} sections, ${sizeKB} KB → ${OUT_FILE}`);
