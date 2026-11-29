(function () {
  const LANG = document.documentElement.lang === "en" ? "en" : "fa";
  const T = {
    fa: {
      placeholder: "جست‌وجو…",
      noResult: "نتیجه‌ای یافت نشد",
      loading: "در حال جست‌وجو…",
      online: "آنلاین",
      offline: "آفلاین",
    },
    en: {
      placeholder: "Search…",
      noResult: "No results",
      loading: "Searching…",
      online: "Online",
      offline: "Offline",
    },
  }[LANG];

  let miniSearch = null;
  let ready = false;

  function norm(text) {
    return String(text)
      .replace(/[يی]/g, "ی").replace(/[كک]/g, "ک")
      .replace(/[أإآا]/g, "ا").replace(/[ةه]/g, "ه")
      .replace(/[ؤو]/g, "و").replace(/\u200c/g, " ")
      .replace(/[\u064B-\u065F]/g, "")
      .replace(/\s+/g, " ").toLowerCase().trim();
  }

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

  async function buildIndex() {
    const MiniSearch = await loadMiniSearch();
    const res = await fetch("search-index.json");
    const data = await res.json();
    miniSearch = new MiniSearch({
      fields: ["heading_norm", "text_norm"],
      storeFields: ["path", "url", "heading", "text", "lang", "source", "category", "ipa", "status"],
      searchOptions: { boost: { heading_norm: 2.5 }, fuzzy: 0.2, prefix: true },
      tokenize: t => norm(t).split(/\s+/).filter(Boolean),
      processTerm: t => norm(t),
    });
    miniSearch.addAll(data.docs);
    ready = true;
  }

  function createUI() {
    const wrap = document.createElement("div");
    wrap.id = "local-search";
    wrap.innerHTML = `
      <div class="ls-backdrop"></div>
      <div class="ls-modal">
        <div class="ls-header">
          <input type="search" id="ls-input" placeholder="${T.placeholder}" autocomplete="off">
          <span class="ls-mode" title="mode">…</span>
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
    const mode = wrap.querySelector(".ls-mode");
    const closeBtn = wrap.querySelector(".ls-close");
    const backdrop = wrap.querySelector(".ls-backdrop");

    async function open() {
      wrap.classList.add("open");
      input.focus();

      // تشخیص حالت
      const online = await window.BakhtiariAPI?.ping();
      mode.textContent = online ? "🌐 " + T.online : "📴 " + T.offline;
      mode.title = online ? "API available" : "Local index";

      if (!ready) {
        status.textContent = "…";
        buildIndex().then(() => status.textContent = "").catch(e => {
          console.error(e);
          status.textContent = "Error";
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
      t = setTimeout(async () => {
        const q = input.value.trim();
        if (!q) { results.innerHTML = ""; status.textContent = ""; return; }
        status.textContent = T.loading;

        // تلاش با API
        let hits = await window.BakhtiariAPI?.search(q, LANG);
        let source = "api";

        // اگر API نبود، MiniSearch
        if (!hits) {
          if (!ready) return;
          hits = miniSearch.search(norm(q)).slice(0, 25);
          source = "local";
        }

        status.textContent = "";
        render(hits, source, q);
      }, 180);
    });

    function render(hits, source, query) {
      results.innerHTML = hits.length ? "" : `<li class="ls-empty">${T.noResult}</li>`;

      for (const hit of hits) {
        const li = document.createElement("li");
        li.className = "ls-item";

        // API و MiniSearch ساختار متفاوت دارند
        const url = source === "api"
          ? ({ lexeme: `#/lexicon?id=${hit.id}`, folklore: `#/folklore?id=${hit.id}`,
                location: `#/locations?id=${hit.id}`, glossary: `#/glossary` })[hit.type] || "#"
          : hit.url;

        const title = hit.title || hit.heading;
        const snippet = (hit.snippet || hit.text || "").slice(0, 180);
        const srcIcon = { markdown: "📄", glossary: "📖", lexicon: "🔤", folklore: "🎭", location: "📍" }[hit.source || hit.type] || "•";

        li.innerHTML = `
          <a href="${url}">
            <strong>${srcIcon} ${highlight(title, query)}</strong>
            ${hit.ipa ? `<span class="ls-ipa">${hit.ipa}</span>` : ""}
            <p>${highlight(snippet, query)}${snippet.length > 180 ? "…" : ""}</p>
            <span class="ls-path">${source} · ${hit.type || hit.path || ""}</span>
          </a>
        `;
        li.querySelector("a").addEventListener("click", close);
        results.appendChild(li);
      }
    }

    function highlight(text, q) {
      if (!text) return "";
      let html = String(text);
      for (const p of norm(q).split(/\s+/).filter(Boolean)) {
        const re = new RegExp(`(${p.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})`, "gi");
        html = html.replace(re, "<mark>$1</mark>");
      }
      return html;
    }

    closeBtn.addEventListener("click", close);
    backdrop.addEventListener("click", close);
    document.addEventListener("keydown", e => {
      if (e.key === "Escape") close();
      if ((e.ctrlKey || e.metaKey) && e.key === "k") { e.preventDefault(); open(); }
    });

    const nav = document.querySelector(".app-nav");
    if (nav) {
      const btn = document.createElement("button");
      btn.className = "ls-open";
      btn.innerHTML = `🔍 ${LANG === "fa" ? "جست‌وجو" : "Search"}`;
      btn.addEventListener("click", open);
      nav.appendChild(btn);
    }
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", createUI);
  else createUI();
})();
