(function () {
  const root = document.body.dataset.root || "";
  const page = document.body.dataset.page || "";
  const supportedLanguages = ["ko", "en", "ja"];
  const storedLanguage = localStorage.getItem("tssni-language");
  let currentLanguage = supportedLanguages.includes(storedLanguage) ? storedLanguage : "ko";

  const commonText = {
    ko: { about: "회사소개", tech: "기술소개", projects: "프로젝트 저장소", consulting: "교육/컨설팅", promo: "홍보센터", locations: "오시는 길", contact: "문의하기", privacy: "개인정보처리방침", terms: "이용약관", menuOpen: "메뉴 열기", menuClose: "메뉴 닫기", mainNav: "주 메뉴", mobileNav: "모바일 메뉴" },
    en: { about: "About", tech: "Technology", projects: "Projects", consulting: "Education / Consulting", promo: "News & Events", locations: "Locations", contact: "Contact", privacy: "Privacy Policy", terms: "Terms of Use", menuOpen: "Open menu", menuClose: "Close menu", mainNav: "Main navigation", mobileNav: "Mobile navigation" },
    ja: { about: "会社紹介", tech: "技術紹介", projects: "プロジェクト", consulting: "教育・コンサルティング", promo: "広報センター", locations: "アクセス", contact: "お問い合わせ", privacy: "プライバシーポリシー", terms: "利用規約", menuOpen: "メニューを開く", menuClose: "メニューを閉じる", mainNav: "メインメニュー", mobileNav: "モバイルメニュー" },
  };

  function t(key) {
    return commonText[currentLanguage][key] || commonText.ko[key] || key;
  }

  const routes = {
    home: root + "index.html",
    about: root + "about/ceo.html",
    tech: root + "technology/smart-engineering.html",
    projects: root + "projects/cases.html",
    consulting: root + "consulting/education.html",
    promo: root + "promotion/video.html",
    locations: root + "locations/index.html",
    contact: root + "contact/index.html",
    privacy: root + "privacy.html",
    terms: root + "terms.html",
  };

  const aboutPages = [
    ["CEO 인사말", root + "about/ceo.html", "ceo"],
    ["비전/미션", root + "about/vision.html", "vision"],
    ["연혁", root + "about/history.html", "history"],
    ["인증 및 특허", root + "about/certificates.html", "certificates"],
    ["조직도", root + "about/organization.html", "organization"],
    ["CI/BI", root + "about/ci-bi.html", "ci-bi"],
  ];

  const techPages = [
    ["스마트 설계 및 가상 건설", root + "technology/smart-engineering.html", "smart-engineering"],
    ["스마트 시공 및 현장 솔루션", root + "technology/smart-construction.html", "smart-construction"],
    ["통합 데이터 플랫폼", root + "technology/data-platform.html", "data-platform"],
    ["혁신 기술 및 연구개발", root + "technology/rd.html", "rd"],
  ];

  const projectPages = [
    ["프로젝트 케이스 찾기", root + "projects/cases.html", "cases"],
    ["프로젝트 상세", root + "projects/detail.html", "detail"],
  ];

  const consultingPages = [
    ["교육과정", root + "consulting/education.html", "education"],
    ["컨설팅", root + "consulting/education.html#consulting", "consulting"],
    ["ATC 인증", root + "consulting/education.html#atc", "atc"],
  ];

  const promoPages = [
    ["홍보영상", root + "promotion/video.html", "video"],
    ["뉴스룸", root + "promotion/news.html", "news"],
    ["이벤트", root + "promotion/event.html", "event"],
    ["캐릭터", root + "promotion/character.html", "character"],
  ];

  const locationPages = [
    ["서울 본사", root + "locations/index.html#seoul", "seoul"],
    ["CSI 대전·부산", root + "locations/index.html#csi", "csi"],
    ["글로벌 지사", root + "locations/index.html#global", "global"],
  ];

  /** Hash submenu items share one HTML file — only the matching hash (or default) is current. */
  function isItemCurrent(href, key) {
    const hashPos = href.lastIndexOf("#");
    const hash = hashPos >= 0 ? href.slice(hashPos + 1) : "";
    const hrefFile = (hashPos >= 0 ? href.slice(0, hashPos) : href).split("/").pop() || "";
    const currentFile = location.pathname.split("/").pop() || "index.html";

    if (hrefFile && hrefFile !== currentFile) {
      return page === key;
    }

    if (hash) {
      return location.hash === "#" + hash;
    }

    if (page !== key) return false;

    const sectionHashes = ["consulting", "atc", "seoul", "csi", "global"];
    return !sectionHashes.includes(location.hash.replace(/^#/, ""));
  }

  function link(href, label, key) {
    const current = isItemCurrent(href, key) ? ' aria-current="page"' : "";
    return `<a href="${href}"${current}>${label}</a>`;
  }

  function desktopDropdown(label, href, items, navKey) {
    const active = activeNavKey === navKey ? ' aria-current="page"' : "";
    return `
      <div class="nav-item has-dropdown">
        <a class="nav-item__trigger" href="${href}"${active}>${label}</a>
        <div class="nav-dropdown" role="menu">
          ${items
            .map(
              ([l, h, k]) =>
                `<a role="menuitem" href="${h}"${isItemCurrent(h, k) ? ' aria-current="page"' : ""}>${l}</a>`
            )
            .join("")}
        </div>
      </div>
    `;
  }

  const pageToNav = {
    ceo: "about",
    vision: "about",
    history: "about",
    certificates: "about",
    organization: "about",
    "ci-bi": "about",
    "smart-engineering": "tech",
    "smart-construction": "tech",
    "data-platform": "tech",
    rd: "tech",
    cases: "projects",
    detail: "projects",
    education: "consulting",
    consulting: "consulting",
    atc: "consulting",
    video: "promo",
    news: "promo",
    "news-detail": "promo",
    event: "promo",
    "event-detail": "promo",
    character: "promo",
    locations: "locations",
    seoul: "locations",
    csi: "locations",
    global: "locations",
    contact: "contact",
    privacy: "",
    terms: "",
  };
  const activeNavKey = pageToNav[page] || "";

  function headerHTML() {
    return `
      <div class="container site-header__inner">
        <a class="logo" href="${routes.home}" aria-label="TAESUNG SNI Home">
          <span class="logo__mark">TS</span>
          <span class="logo__text">TAESUNG SNI</span>
        </a>
        <nav class="nav-desktop" aria-label="${t("mainNav")}">
          ${desktopDropdown(t("about"), routes.about, aboutPages, "about")}
          ${desktopDropdown(t("tech"), routes.tech, techPages, "tech")}
          ${desktopDropdown(t("projects"), routes.projects, projectPages, "projects")}
          ${desktopDropdown(t("consulting"), routes.consulting, consultingPages, "consulting")}
          ${desktopDropdown(t("promo"), routes.promo, promoPages, "promo")}
          ${desktopDropdown(t("locations"), routes.locations, locationPages, "locations")}
          <div class="nav-item">
            <a class="nav-item__trigger" href="${routes.contact}"${activeNavKey === "contact" ? ' aria-current="page"' : ""}>${t("contact")}</a>
          </div>
        </nav>
        <div class="header-actions">
          <div class="lang-switch">
            <button class="lang-switch__btn" type="button" aria-expanded="false" aria-controls="language-menu"><span>${currentLanguage.toUpperCase()}</span><span class="lang-switch__caret" aria-hidden="true">▾</span></button>
            <ul class="lang-switch__menu" id="language-menu" hidden>
              <li aria-selected="${currentLanguage === "ko"}"><button type="button" data-language="ko">한국어 <span>KO</span></button></li>
              <li aria-selected="${currentLanguage === "en"}"><button type="button" data-language="en">English <span>EN</span></button></li>
              <li aria-selected="${currentLanguage === "ja"}"><button type="button" data-language="ja">日本語 <span>JA</span></button></li>
            </ul>
          </div>
          <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="${t("menuOpen")}">
            <span></span>
          </button>
        </div>
      </div>
      <nav id="mobile-nav" class="nav-mobile" aria-label="${t("mobileNav")}">
        <div class="container">
          <details class="nav-mobile__group"${activeNavKey === "about" ? " open" : ""}>
            <summary>회사소개</summary>
            ${aboutPages.map(([l, h, k]) => link(h, l, k)).join("")}
          </details>
          <details class="nav-mobile__group"${activeNavKey === "tech" ? " open" : ""}>
            <summary>기술소개</summary>
            ${techPages.map(([l, h, k]) => link(h, l, k)).join("")}
          </details>
          <details class="nav-mobile__group"${activeNavKey === "projects" ? " open" : ""}>
            <summary>프로젝트 저장소</summary>
            ${projectPages.map(([l, h, k]) => link(h, l, k)).join("")}
          </details>
          <details class="nav-mobile__group"${activeNavKey === "consulting" ? " open" : ""}>
            <summary>교육/컨설팅</summary>
            ${consultingPages.map(([l, h, k]) => link(h, l, k)).join("")}
          </details>
          <details class="nav-mobile__group"${activeNavKey === "promo" ? " open" : ""}>
            <summary>홍보센터</summary>
            ${promoPages.map(([l, h, k]) => link(h, l, k)).join("")}
          </details>
          <details class="nav-mobile__group"${activeNavKey === "locations" ? " open" : ""}>
            <summary>오시는 길</summary>
            ${locationPages.map(([l, h, k]) => link(h, l, k)).join("")}
          </details>
          <a href="${routes.contact}"${page === "contact" ? ' aria-current="page"' : ""}>${t("contact")}</a>
        </div>
      </nav>
    `;
  }

  function footerColumn(title, items) {
    return `
      <div>
        <h4>${title}</h4>
        <ul>
          ${items.map(([label, href]) => `<li><a href="${href}">${label}</a></li>`).join("")}
        </ul>
      </div>
    `;
  }

  function footerHTML() {
    return `
      <div class="container">
        <div class="footer-top">
          <div class="footer-brand">
            <a class="logo" href="${routes.home}">
              <span class="logo__mark">TS</span>
              <span class="logo__text">TAESUNG SNI</span>
            </a>
            <p>스마트 건설 토털 솔루션 프로바이더<br>We Create the Future of Infrastructure</p>
            <form class="footer-newsletter" action="#" method="get" onsubmit="return false;" aria-label="뉴스레터 준비 중">
              <label class="visually-hidden" for="newsletter-email">Newsletter email</label>
              <input id="newsletter-email" type="email" name="email" placeholder="Newsletter 준비 중" autocomplete="email" disabled>
              <button class="btn" type="submit" disabled>준비 중</button>
            </form>
          </div>
          <div class="footer-nav">
            ${footerColumn("회사소개", aboutPages.map(([l, h]) => [l, h]))}
            ${footerColumn("기술소개", techPages.map(([l, h]) => [l, h]))}
            ${footerColumn("프로젝트 저장소", projectPages.map(([l, h]) => [l, h]))}
            ${footerColumn("교육/컨설팅", consultingPages.map(([l, h]) => [l, h]))}
            ${footerColumn("홍보센터", promoPages.map(([l, h]) => [l, h]))}
            ${footerColumn("오시는 길", locationPages.map(([l, h]) => [l, h]))}
          </div>
        </div>
        <div class="footer-bottom">
          <p>© 2026 태성에스앤아이. All rights reserved.</p>
          <div class="footer-legal">
            <a href="${routes.privacy}">${t("privacy")}</a>
            <a href="${routes.terms}">${t("terms")}</a>
          </div>
        </div>
      </div>
    `;
  }

  const style = document.createElement("style");
  style.textContent = `.visually-hidden{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0;}`;
  document.head.appendChild(style);

  const headerMount = document.querySelector("[data-header]");
  const footerMount = document.querySelector("[data-footer]");
  if (headerMount) {
    headerMount.innerHTML = headerHTML();
    headerMount.classList.add("site-header");
  }
  if (footerMount) {
    footerMount.innerHTML = footerHTML();
    footerMount.classList.add("site-footer");
  }

  document.documentElement.lang = currentLanguage;
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    const values = { ko: element.dataset.ko, en: element.dataset.en, ja: element.dataset.ja };
    if (values[currentLanguage]) element.textContent = values[currentLanguage];
  });

  const languageButton = document.querySelector(".lang-switch__btn");
  const languageMenu = document.getElementById("language-menu");
  if (languageButton && languageMenu) {
    languageButton.addEventListener("click", () => {
      const open = languageButton.getAttribute("aria-expanded") === "true";
      languageButton.setAttribute("aria-expanded", String(!open));
      languageMenu.hidden = open;
    });
    languageMenu.querySelectorAll("button[data-language]").forEach((button) => {
      button.addEventListener("click", () => {
        localStorage.setItem("tssni-language", button.dataset.language);
        location.reload();
      });
    });
    document.addEventListener("click", (event) => {
      if (!event.target.closest(".lang-switch")) {
        languageButton.setAttribute("aria-expanded", "false");
        languageMenu.hidden = true;
      }
    });
  }

  function keyFromHref(href) {
    if (href.includes("#consulting")) return "consulting";
    if (href.includes("#atc")) return "atc";
    if (href.includes("#seoul")) return "seoul";
    if (href.includes("#csi")) return "csi";
    if (href.includes("#global")) return "global";
    if (href.includes("education.html")) return "education";
    return page;
  }

  function syncHashCurrent() {
    document.querySelectorAll(".nav-dropdown a[href], .nav-mobile a[href]").forEach((a) => {
      const href = a.getAttribute("href") || "";
      if (isItemCurrent(href, keyFromHref(href))) {
        a.setAttribute("aria-current", "page");
      } else {
        a.removeAttribute("aria-current");
      }
    });
  }

  window.addEventListener("hashchange", syncHashCurrent);

  const toggle = document.querySelector(".menu-toggle");
  const mobileNav = document.getElementById("mobile-nav");
  if (toggle && mobileNav) {
    toggle.addEventListener("click", () => {
      const open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      toggle.setAttribute("aria-label", open ? t("menuOpen") : t("menuClose"));
      mobileNav.classList.toggle("is-open", !open);
      document.body.classList.toggle("nav-open", !open);
    });
  }

  document.querySelectorAll('a[href="#"]').forEach((anchor) => {
    anchor.setAttribute("aria-disabled", "true");
    anchor.setAttribute("title", "현재 프로토타입에서는 제공되지 않는 기능입니다.");
    anchor.addEventListener("click", (event) => event.preventDefault());
  });

  const reportLauncher = document.querySelector("[data-report-launcher]");
  if (reportLauncher) {
    const reportToggle = reportLauncher.querySelector(".report-launcher__toggle");
    const reportPanel = reportLauncher.querySelector(".report-launcher__panel");
    const reportClose = reportLauncher.querySelector(".report-launcher__close");

    const setReportPanel = (open) => {
      reportToggle.setAttribute("aria-expanded", String(open));
      reportPanel.hidden = !open;
      if (open) reportClose.focus();
    };

    reportToggle.addEventListener("click", () => {
      setReportPanel(reportToggle.getAttribute("aria-expanded") !== "true");
    });
    reportClose.addEventListener("click", () => {
      setReportPanel(false);
      reportToggle.focus();
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && !reportPanel.hidden) {
        setReportPanel(false);
        reportToggle.focus();
      }
    });
  }
})();
