/* ============================================================
   Analytics loader — Plausible (پیش‌فرض) + GA4 (اختیاری با رضایت)
   ============================================================ */
(function () {
  const PLAUSIBLE_DOMAIN = "USER.github.io"; // ← دامنه واقعی
  const GA4_ID = "G-XXXXXXXXXX";             // ← بعد از ساخت property
  const EN = document.documentElement.lang === "en";

  // ---------- ۱. Plausible (بدون کوکی، بدون رضایت‌نامه) ----------
  if (PLAUSIBLE_DOMAIN && !PLAUSIBLE_DOMAIN.startsWith("USER")) {
    const s = document.createElement("script");
    s.defer = true;
    s.dataset.domain = PLAUSIBLE_DOMAIN;
    // نسخه self-hosted: s.src = "https://analytics.example.com/js/script.js";
    s.src = "https://plausible.io/js/script.file-downloads.outbound-links.tagged-events.js";
    document.head.appendChild(s);

    // API عمومی
    window.plausible = window.plausible || function () {
      (window.plausible.q = window.plausible.q || []).push(arguments);
    };
  }

  // ---------- ۲. GA4 (فقط با رضایت) ----------
  function loadGA4() {
    if (!GA4_ID || GA4_ID === "G-XXXXXXXXXX") return;

    const g = document.createElement("script");
    g.async = true;
    g.src = `https://www.googletagmanager.com/gtag/js?id=${GA4_ID}`;
    document.head.appendChild(g);

    window.dataLayer = window.dataLayer || [];
    function gtag() { dataLayer.push(arguments); }
    window.gtag = gtag;
    gtag("js", new Date());
    gtag("config", GA4_ID, {
      anonymize_ip: true,
      cookie_flags: "SameSite=None;Secure",
    });

    // رویداد رضایت
    if (typeof window.gtag === "function") {
      window.gtag("event", "consent_granted", { method: "banner" });
    }
  }

  // ---------- ۳. بنر رضایت (ساده، بدون کتابخانه) ----------
  const CONSENT_KEY = "bakhtiari-consent-v1";
  const stored = localStorage.getItem(CONSENT_KEY);

  if (stored === "granted") {
    loadGA4();
    return;
  }

  if (stored === "denied") return;

  // بنر
  const banner = document.createElement("div");
  banner.className = "consent-banner";
  banner.innerHTML = `
    <div class="consent-content">
      <p>${EN
        ? "We use privacy-friendly analytics (Plausible, no cookies). Optional Google Analytics helps us improve the site."
        : "از تحلیل بازدید سازگار با حریم خصوصی (Plausible، بدون کوکی) استفاده می‌کنیم. Google Analytics اختیاری به بهبود سایت کمک می‌کند."
      }</p>
      <div class="consent-actions">
        <button data-choice="denied" class="btn-secondary">${EN ? "Decline" : "رد کردن"}</button>
        <button data-choice="granted" class="btn-primary">${EN ? "Accept" : "پذیرفتن"}</button>
      </div>
    </div>
  `;
  document.body.appendChild(banner);

  banner.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-choice]");
    if (!btn) return;
    const choice = btn.dataset.choice;
    localStorage.setItem(CONSENT_KEY, choice);
    banner.remove();
    if (choice === "granted") loadGA4();
  });
})();
