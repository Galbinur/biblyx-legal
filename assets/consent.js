/* biblyx.com consent bar (L9, owner's decision 2026-12-03): Google Analytics loads only after "Accept"
   (Basic Consent Mode: before that, no Google script and no request). The choice is kept in localStorage
   ("bx-consent" = "y" / "n"); "Decline" also withdraws an earlier "Accept" (stopGA). The footer link "Cookie settings" (data-consent-open) shows the bar again.
   The head snippet written by tools/consent.py defines gtag(), the denied defaults and bxLoadGA(). */
(function () {
  var KEY = "bx-consent";
  var T = {
    en: ["We use Google Analytics cookies to see which pages help readers. Nothing is loaded unless you accept.", "Accept", "Decline", "Privacy"],
    tr: ["Hangi sayfaların işe yaradığını görmek için Google Analytics çerezlerini kullanıyoruz. Kabul etmezsen hiçbir şey yüklenmez.", "Kabul et", "Reddet", "Gizlilik"],
    az: ["Hansı səhifələrin faydalı olduğunu görmək üçün Google Analytics kukilərindən istifadə edirik. Qəbul etməsən, heç nə yüklənmir.", "Qəbul et", "İmtina et", "Məxfilik"],
    de: ["Wir nutzen Google-Analytics-Cookies, um zu sehen, welche Seiten helfen. Ohne deine Zustimmung wird nichts geladen.", "Akzeptieren", "Ablehnen", "Datenschutz"],
    es: ["Usamos cookies de Google Analytics para ver qué páginas ayudan. No se carga nada si no aceptas.", "Aceptar", "Rechazar", "Privacidad"],
    fr: ["Nous utilisons des cookies Google Analytics pour voir quelles pages sont utiles. Rien n'est chargé sans votre accord.", "Accepter", "Refuser", "Confidentialité"],
    it: ["Usiamo i cookie di Google Analytics per capire quali pagine sono utili. Senza il tuo consenso non viene caricato nulla.", "Accetta", "Rifiuta", "Privacy"],
    ru: ["Мы используем файлы cookie Google Analytics, чтобы понимать, какие страницы полезны. Без вашего согласия ничего не загружается.", "Принять", "Отклонить", "Конфиденциальность"],
    pl: ["Używamy plików cookie Google Analytics, aby wiedzieć, które strony pomagają. Bez twojej zgody nic nie jest ładowane.", "Akceptuję", "Odrzucam", "Prywatność"],
    pt: ["Usamos cookies do Google Analytics para ver quais páginas ajudam. Nada é carregado se você não aceitar.", "Aceitar", "Recusar", "Privacidade"],
    ja: ["どのページが役に立っているかを知るために、Google アナリティクスの Cookie を使用しています。同意しない限り、何も読み込まれません。", "同意する", "拒否する", "プライバシー"],
    ko: ["어떤 페이지가 도움이 되는지 알기 위해 Google 애널리틱스 쿠키를 사용합니다. 동의하지 않으면 아무것도 불러오지 않습니다.", "동의", "거부", "개인정보"],
    ar: ["نستخدم ملفات تعريف الارتباط من Google Analytics لنعرف أي الصفحات تفيد القراء. لا يُحمَّل شيء إلا إذا وافقت.", "موافقة", "رفض", "الخصوصية"]
  };
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  var GA = "G-YLNHMNQKMY";
  // Without a "yes" (declined, withdrawn or not answered yet) Google Analytics must not run or keep its cookies:
  // switch the loaded tag off (Google's documented opt-out flag + consent "denied") and delete _ga / _ga_<id>
  // cookies, including ones left by the plain tag the site used before the bar (2026-10 to the release).
  function stopGA() {
    window["ga-disable-" + GA] = true;
    if (window.bxGA && typeof window.gtag === "function") window.gtag("consent", "update", { analytics_storage: "denied" });
    var host = location.hostname, doms = ["", host, "." + host.replace(/^www\./, "")];
    var parts = host.split("."); if (parts.length > 2) doms.push("." + parts.slice(-2).join("."));
    document.cookie.split(";").forEach(function (c) {
      var n = c.split("=")[0].trim();
      if (!/^_ga(_|$)/.test(n)) return;
      doms.forEach(function (d) { document.cookie = n + "=; Max-Age=0; path=/" + (d ? "; domain=" + d : ""); });
    });
  }
  function style() {
    if (document.getElementById("bx-consent-css")) return;
    var st = document.createElement("style");
    st.id = "bx-consent-css";
    st.textContent = "#bx-consent{position:fixed;left:12px;right:12px;bottom:12px;z-index:50;max-width:720px;margin:0 auto;" +
      "background:#fffdf9;color:#14383b;border:1px solid #eae3d6;border-radius:14px;box-shadow:0 6px 24px rgba(0,0,0,.12);" +
      "padding:12px 14px;display:flex;flex-wrap:wrap;gap:10px;align-items:center;font:14px/1.45 -apple-system,'Segoe UI',system-ui,sans-serif}" +
      "#bx-consent p{margin:0;flex:1 1 260px}.bx-c-actions{display:flex;gap:8px;align-items:center}" +
      "#bx-consent a{color:#6b7570;font-size:13px;margin-right:4px}" +
      "#bx-consent button{font:inherit;font-weight:600;min-width:96px;border-radius:10px;padding:7px 14px;cursor:pointer;border:1.5px solid #2e6e5c;background:#fff;color:#2e6e5c}" +
      "#bx-consent button:hover,#bx-consent button:focus-visible{background:#eef6f2}" +
      "@media (prefers-color-scheme:dark){:root:not([data-theme=light]) #bx-consent{background:#242220;color:#f1ede6;border-color:#3a362f}:root:not([data-theme=light]) #bx-consent button{background:#1c1b19;color:#cfe8df;border-color:#7fb8a5}:root:not([data-theme=light]) #bx-consent button:hover{background:#26302c}}" +
      ":root[data-theme=dark] #bx-consent{background:#242220;color:#f1ede6;border-color:#3a362f}:root[data-theme=dark] #bx-consent button{background:#1c1b19;color:#cfe8df;border-color:#7fb8a5}:root[data-theme=dark] #bx-consent button:hover{background:#26302c}";
    document.head.appendChild(st);
  }
  function show() {
    if (document.getElementById("bx-consent")) return;
    style();
    var lang = (document.documentElement.lang || "en").slice(0, 2);
    var t = T[lang] || T.en;
    var bar = document.createElement("div");
    bar.id = "bx-consent";
    if (lang === "ar") bar.setAttribute("dir", "rtl");
    bar.setAttribute("role", "region");
    bar.setAttribute("aria-label", t[3]);
    bar.innerHTML = '<p></p><div class="bx-c-actions"><a href="/privacy-policy"></a><button type="button" data-v="n"></button><button type="button" data-v="y"></button></div>';
    bar.querySelector("p").textContent = t[0];
    bar.querySelector("a").textContent = t[3];
    bar.querySelector('[data-v="y"]').textContent = t[1];
    bar.querySelector('[data-v="n"]').textContent = t[2];
    bar.addEventListener("click", function (e) {
      var v = e.target.getAttribute && e.target.getAttribute("data-v");
      if (!v) return;
      set(v);
      bar.remove();
      if (v === "y") { window["ga-disable-" + GA] = false; if (window.bxGA) window.gtag("consent", "update", { analytics_storage: "granted" }); else if (window.bxLoadGA) window.bxLoadGA(); }
      else {
        stopGA();
        // Google's tag cannot be unloaded and can still send an automatic event (e.g. "scroll") from a page where it
        // already ran (seen in the live test 2026-12-04), so a withdrawal reloads the page: after it the tag never loads.
        if (window.bxGA) location.reload();
      }
    });
    document.body.appendChild(bar);
  }
  document.addEventListener("click", function (e) {
    var el = e.target.closest && e.target.closest("[data-consent-open]");
    if (el) { e.preventDefault(); show(); }
  });
  if (get() !== "y") stopGA();
  // the bar opens by itself only where Google Analytics could load; the legal pages (no Google tag) show it
  // only from their "Cookie settings" link
  if (!get() && window.bxLoadGA) show();
})();
