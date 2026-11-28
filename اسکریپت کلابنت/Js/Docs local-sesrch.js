/* ============================================================
   MiniSearch — جست‌وجوی محلی آفلاین
   ============================================================ */
(function () {
  const LANG = document.documentElement.lang === "en" ? "en" : "fa";
  const T = {
    fa: {
      placeholder: "جست‌وجوی محلی…",
      noResult: "نتیجه‌ای یافت نشد",
      loading: "در حال ساخت ایندکس…",
      openAll: "نمایش همه نتایج",
      heading: "نتایج جست‌وجو",
    },
    en: {
      placeholder: "Local search…",
      noResult: "No results",
      loading: "Building index…",
      openAll: "Show all results",
      heading: "Search results",
    },
  }[LANG];

  let miniSearch = null;
  let indexData = null;
  let ready = false;

  // ---------- نرمال‌سازی ----------
  function norm(text) {
    return String(text)
      .replace(/[يی]/g, "ی")
      .replace(/[كک]/g, "ک")
      .replace(/[أإآا]/g, "ا")
      .replace(/[ةه]/g, "ه")
      .replace(/[ؤو]/g, "و")
      .replace(/\u200c/g, " ")
      .replace(/[\u064B-\u065F]/g, "")
      .replace(/\s+/g, " ")
      .toLowerCase()
      .trim();
  }

  // ---------- بارگذاری MiniSearch ----------
  async function loadMiniSearch() {
    if (window.MiniSearch) return window.MiniSearch;
    return new Promise((resolve, reject) => {
      const s = document.createElement("script");
      s.src = "https://cdn.jsdelivr.net/npm/minisearch@6/dist/umd/index.min.js";
      s.onload = () => resolve(window.MiniSearch);
      s.onerror = reject;
      document.head.appendChild(s);
    });
  }

  // ---------- ساخت ایندکس ----------
  async function buildIndex() {
    const MiniSearch = await loadMiniSearch();

    const res = await fetch("search-index.json");
    indexData = await res.json();

    miniSearch = new MiniSearch({
      fields: ["heading_norm", "text_norm"],
      storeFields: ["path", "url", "heading", "text", "lang"],
      searchOptions: {
        boost: { heading_norm: 2.5 },
        fuzzy: 0.2,
        prefix: true,
        combineWith: "AND",
      },
      tokenize: (text) => norm(text).split(/\s+/).filter(Boolean),
      processTerm: (term) => norm(term),
    });

    miniSearch.addAll(indexData.docs);
    ready = true;
  }

  // ---------- UI ----------
  function createUI() {
    const wrap = document.createElement("div");
    wrap.id = "local-search";
    wrap.innerHTML = `
      <div class="ls-backdrop"></div>
      <div class="ls-modal">
        <div class="ls-header">
          <input type="search" id="ls-input" placeholder="${T.placeholder}" autocomplete="off">
          <button class="ls-close" aria-label="Close">✕</button>
        </div>
        <div class="ls-body">
          <div class="ls-status"></div>
          <ul class="ls-results"></ul>
        </div>
      </div>
    `;
    document.body.appendChild(wrap);

    const input = wrap.querySelector("#ls-input");
    const results = wrap.querySelector(".ls-results");
    const status = wrap.querySelector(".ls-status");
    const closeBtn = wrap.querySelector(".ls-close");
    const backdrop = wrap.querySelector(".ls-backdrop");

    function open() {
      wrap.classList.add("open");
      input.focus();
      if (!ready) {
        status.textContent = T.loading;
        buildIndex()
          .then(() => {
            status.textContent = "";
          })
          .catch((e) => {
            console.error("[LS]", e);
            status.textContent = "Error loading index";
          });
      }
    }

    function close() {
      wrap.classList.remove("open");
      input.value = "";
      results.innerHTML = "";
      status.textContent = "";
    }

    let t;
    input.addEventListener("input", () => {
      clearTimeout(t);
      t = setTimeout(() => {
        const q = input.value.trim();
        if (!q) {
          results.innerHTML = "";
          status.textContent = "";
          return;
        }
        if (!ready) {
          status.textContent = T.loading;
          return;
        }
        status.textContent = "";
        render(q);
      }, 120);
    });

    function render(query) {
      const hits = miniSearch.search(norm(query)).slice(0, 20);
      results.innerHTML = hits.length ? "" : `<li class="ls-empty">${T.noResult}</li>`;

      for (const hit of hits) {
        const li = document.createElement("li");
        li.className = "ls-item";
        const snippet = (hit.text || "").slice(0, 180);
        li.innerHTML = `
          <a href="${hit.url}">
            <strong>${highlight(hit.heading || hit.path, query)}</strong>
            <p>${highlight(snippet, query)}${hit.text && hit.text.length > 180 ? "…" : ""}</p>
            <span class="ls-path">${hit.path}</span>
          </a>
        `;
        li.querySelector("a").addEventListener("click", close);
        results.appendChild(li);
      }
    }

    function highlight(text, q) {
      const normText = norm(text);
      const normQ = norm(q);
      const parts = normQ.split(/\s+/).filter(Boolean);
      let html = text;
      for (const p of parts) {
        const re = new RegExp(`(${escapeRegex(p)})`, "gi");
        html = html.replace(re, "<mark>$1</mark>");
      }
      return html;
    }

    function escapeRegex(s) {
      return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    }

    closeBtn.addEventListener("click", close);
    backdrop.addEventListener("click", close);
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") close();
    });

    // دکمه بازکننده در navbar
    const nav = document.querySelector(".app-nav");
    if (nav) {
      const btn = document.createElement("button");
      btn.className = "ls-open";
      btn.innerHTML = `🔍 ${LANG === "fa" ? "جست‌وجو" : "Search"}`;
      btn.addEventListener("click", open);
      nav.appendChild(btn);
    }

    // میانبر Ctrl/Cmd + K
    document.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === "k") {
        e.preventDefault();
        open();
      }
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", createUI);
  } else {
    createUI();
  }
})();
