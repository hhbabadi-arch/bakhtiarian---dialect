
/* ============================================================
   Service Worker — استراتژی کش:
   - App shell: cache-first
   - Markdown و محتوا: network-first با fallback cache
   - PDF / EPUB / MP3: stale-while-revalidate
   ============================================================ */

const VERSION = "v1.2.0";
const CACHE_SHELL = `bakhtiari-shell-${VERSION}`;
const CACHE_CONTENT = `bakhtiari-content-${VERSION}`;
const CACHE_MEDIA = `bakhtiari-media-${VERSION}`;

const SHELL = [
  "/REPO/",
  "/REPO/index.html",
  "/REPO/_sidebar.md",
  "/REPO/_navbar.md",
  "/REPO/README.md",
  "https://cdn.jsdelivr.net/npm/docsify@4/lib/themes/vue.css",
  "https://cdn.jsdelivr.net/npm/docsify@4",
  "https://cdn.jsdelivr.net/npm/docsify@4/lib/plugins/search.min.js"
];

const MEDIA_PATTERN = /\.(pdf|epub|mp3|wav|zip)$/i;
const CONTENT_PATTERN = /\.(md|json|html)$/i;

// ---------- نصب ----------
self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_SHELL)
      .then(cache => cache.addAll(SHELL))
      .then(() => self.skipWaiting())
      .catch(err => console.warn("[SW] shell cache failed:", err))
  );
});

// ---------- فعال‌سازی ----------
self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(
        keys
          .filter(k => ![CACHE_SHELL, CACHE_CONTENT, CACHE_MEDIA].includes(k))
          .map(k => caches.delete(k))
      )
    ).then(() => self.clients.claim())
  );
});

// ---------- Fetch ----------
self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;

  const url = new URL(req.url);

  // همان دامنه یا cdn.jsdelivr.net
  const sameOrigin = url.origin === location.origin;
  const isCDN = url.hostname === "cdn.jsdelivr.net";
  if (!sameOrigin && !isCDN) return;

  // ---------- رسانه (PDF/EPUB/MP3) — stale-while-revalidate ----------
  if (MEDIA_PATTERN.test(url.pathname)) {
    event.respondWith(
      caches.open(CACHE_MEDIA).then(async (cache) => {
        const cached = await cache.match(req);
        const fetchPromise = fetch(req)
          .then(res => {
            if (res.ok) cache.put(req, res.clone());
            return res;
          })
          .catch(() => cached);
        return cached || fetchPromise;
      })
    );
    return;
  }

  // ---------- محتوا (md/json/html) — network-first ----------
  if (CONTENT_PATTERN.test(url.pathname)) {
    event.respondWith(
      fetch(req)
        .then(res => {
          if (res.ok) {
            const clone = res.clone();
            caches.open(CACHE_CONTENT).then(c => c.put(req, clone));
          }
          return res;
        })
        .catch(() => caches.match(req).then(r => r || caches.match("/REPO/index.html")))
    );
    return;
  }

  // ---------- shell — cache-first ----------
  event.respondWith(
    caches.match(req).then(cached => cached || fetch(req))
  );
});

// ---------- به‌روزرسانی پیام از صفحه ----------
self.addEventListener("message", (event) => {
  if (event.data === "SKIP_WAITING") self.skipWaiting();
});
