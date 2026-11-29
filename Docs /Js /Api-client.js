/* ============================================================
   API Client — اتصال اختیاری به API بکتیاری
   اگر API در دسترس نباشد، به MiniSearch برمی‌گردد.
   ============================================================ */
(function () {
  const API_BASE = window.BAKHTIARI_API || "https://bakhtiari-api.fly.dev";
  const PING_TIMEOUT = 2000;
  let available = null; // null = unknown, true/false

  async function ping() {
    if (available !== null) return available;
    try {
      const ctrl = new AbortController();
      const t = setTimeout(() => ctrl.abort(), PING_TIMEOUT);
      const res = await fetch(`${API_BASE}/health`, { signal: ctrl.signal });
      clearTimeout(t);
      available = res.ok;
    } catch {
      available = false;
    }
    return available;
  }

  async function search(q, lang = "fa") {
    if (!(await ping())) return null; // نشانه: از MiniSearch استفاده کن
    try {
      const url = `${API_BASE}/search/?q=${encodeURIComponent(q)}&lang=${lang}&limit=25`;
      const res = await fetch(url);
      if (!res.ok) return null;
      const data = await res.json();
      return data.hits || [];
    } catch {
      available = false;
      return null;
    }
  }

  async function getLexeme(id) {
    if (!(await ping())) return null;
    try {
      const res = await fetch(`${API_BASE}/lexicon/${encodeURIComponent(id)}`);
      return res.ok ? await res.json() : null;
    } catch {
      return null;
    }
  }

  async function getFolklore(id) {
    if (!(await ping())) return null;
    try {
      const res = await fetch(`${API_BASE}/folklore/${encodeURIComponent(id)}`);
      return res.ok ? await res.json() : null;
    } catch {
      return null;
    }
  }

  window.BakhtiariAPI = { search, getLexeme, getFolklore, ping };
})();
