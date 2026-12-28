/* ==========================================================================
   Awesome Code-Video Papers — Interactive Observatory Frontend
   Pure vanilla ES6 · Zero runtime dependencies · Relative-path GitHub Pages ready
   ========================================================================== */

(() => {
  "use strict";

  const DEFAULT_REPO_URL = "https://github.com/xzhxjc/Awesome-Code-Video-Papers";
  const PAGE_SIZE = 24;

  const I18N = {
    en: {
      nav_analytics: "Analytics",
      nav_taxonomy: "Taxonomy",
      nav_explorer: "Explorer",
      nav_milestones: "Milestones",
      nav_cite: "Cite & Data",
      hero_pill: "API-Verified · 2016–2026 (Cutoff 2026-12-28) · 0 Hallucinations · 0 Retractions",
      hero_title_1: "Awesome",
      hero_title_2: "Papers",
      hero_subtitle:
        "A comprehensive, live-verified research observatory of <strong>610 papers</strong> coupling executable code, DSLs, and physics/game engines with dynamic video, animation, generative renderers, Real2Sim, and executable-world self-play.",
      hero_curated_by: "Curated by",
      hero_uni: "Zhejiang University",
      cta_explore: "Explore 610 Papers",
      cta_taxonomy: "7×25 Taxonomy",
      cta_bibtex: "Copy BibTeX",
      cta_csv: "CSV Data",
      kpi_total_label: "Verified Papers",
      kpi_code_label: "Code & Project Pages",
      kpi_code_meta: "HTTP-checked GitHub & official pages",
      kpi_venue_label: "Peer-Reviewed",
      kpi_venue_meta: "SIGGRAPH, CVPR, ICML, NeurIPS, CHI, VIS...",
      kpi_q4_label: "2026 Q4 Surge",
      sec_analytics_eyebrow: "EMPIRICAL LANDSCAPE",
      sec_analytics_title: "The 2026 Code-Video Explosion",
      sec_analytics_desc: "Click any bar, month, or interaction axis below to filter the 610-paper explorer immediately.",
      chart_2026_title: "2026 Monthly Explosion Curve",
      chart_2026_sub: "Jan (12) → Dec (112) · Q4 accounts for 45.6% of the entire corpus",
      chart_year_title: "10-Year Corpus Growth (2016–2026)",
      chart_year_sub: "2026 alone contributes 456 papers (74.8% of the decade-long corpus)",
      chart_btn_monthly: "2026 Monthly",
      chart_btn_yearly: "2016–2026",
      chart_axis_title: "7 Interaction Axes",
      chart_axis_sub: "Bottom-up open coding · Click to filter",
      sec_tax_eyebrow: "EMERGENT TAXONOMY",
      sec_tax_title: "7 Interaction Axes · 25 Sub-Topics",
      sec_tax_desc: "Every paper has exactly one primary home (zero duplication) plus cross-axis tags. Click any branch or sub-topic pill to dive in.",
      sec_exp_eyebrow: "INTERACTIVE PAPER EXPLORER",
      sec_exp_title: "Search & Filter All 610 Verified Papers",
      btn_export_csv: "Export Filtered CSV",
      btn_export_bib: "Export Filtered BibTeX",
      view_cards: "Cards",
      view_table: "Table",
      filter_code: "Has Code / Project (432)",
      filter_peer: "Peer-Reviewed (193)",
      filter_q4: "2026 Q4 Wave (278)",
      btn_reset: "Reset Filters",
      th_date: "Date",
      th_paper: "Paper & Summary",
      th_venue: "Venue",
      th_branch: "Axis / Medium",
      th_links: "Links",
      btn_load_more: "Load 24 More",
      btn_show_all: "Show All Results",
      sec_mile_eyebrow: "DECADE READING PATH",
      sec_mile_title: "Curated Top 15 Milestones (2016–2026)",
      sec_mile_desc: "Fifteen paradigm-defining works spanning all 7 branches. Click any milestone to open its full 4-part review.",
      sec_ver_eyebrow: "ZERO-HALLUCINATION PROTOCOL",
      sec_ver_title: "Live-Verified & Open Data",
      sec_ver_desc:
        "Every record is verified against official <code>export.arxiv.org</code>, Crossref, DBLP, ACL Anthology, or OpenReview metadata with continuous CI integrity checks (<code>scripts/audit_repo.py</code>). Out-of-scope candidates are transparently logged rather than silently discarded.",
      vstat_arxiv: "arXiv Title Exact Match",
      vstat_excl: "Excluded Borderline Audited",
      vstat_broken: "Retractions & Broken Links",
      sec_bib_eyebrow: "CITE THIS CORPUS",
      btn_copy: "Copy BibTeX",
      license_note:
        "Dual-licensed: <strong>CC-BY-4.0</strong> for documentation, taxonomy & curated data; <strong>MIT</strong> for scripts & CI automation. PRs welcome via <code>CONTRIBUTING.md</code>.",
      dd_pain: "Pain Point",
      dd_method: "Core Method & Insight",
      dd_results: "Key Results & Positioning",
      modal_abstract: "Original Abstract",
      search_placeholder: "Search title, CV-xxx, author, venue, code medium, method, or abstract...",
      all_branches: "All 7 Branches",
      all_subfiles: "All 25 Sub-Topics",
      all_cross: "All Cross-Cutting Themes",
      all_years: "All Years (2016–2026)",
      deep_dive_cta: "Deep Dive →",
      no_results: "No papers match the current filters.",
    },
    zh: {
      nav_analytics: "爆发统计",
      nav_taxonomy: "分类体系",
      nav_explorer: "论文检索",
      nav_milestones: "里程碑",
      nav_cite: "引用与数据",
      hero_pill: "全量官方 API 核验 · 2016–2026（截止 2026-12-28）· 0 幻觉 · 0 撤稿",
      hero_title_1: "Awesome",
      hero_title_2: "论文全库",
      hero_subtitle:
        "系统梳理「可执行代码 / DSL / 物理与游戏引擎」与「动态视频 / 动画 / 4D 世界」双向耦合的 <strong>610 篇全量核验论文</strong>，涵盖正向 2D/3D、代码世界模型、程序化剪辑、逆向 Real2Sim 与可执行世界自博弈。",
      hero_curated_by: "作者：",
      hero_uni: "浙江大学 (Zhejiang University)",
      cta_explore: "检索全部 610 篇论文",
      cta_taxonomy: "浏览 7×25 分类体系",
      cta_bibtex: "复制 BibTeX",
      cta_csv: "下载 CSV",
      kpi_total_label: "全量核验论文",
      kpi_code_label: "开源代码 / 项目页",
      kpi_code_meta: "全量 HTTP 活性校验的真实链接",
      kpi_venue_label: "顶会 / 期刊发表",
      kpi_venue_meta: "SIGGRAPH、CVPR、ICML、NeurIPS、CHI、VIS 等",
      kpi_q4_label: "2026 Q4 爆发",
      sec_analytics_eyebrow: "全景量化态势",
      sec_analytics_title: "2026 年 Code ↔ Video 爆发曲线",
      sec_analytics_desc: "点击任意柱状条、月份或交互轴，可立即联动筛选下方 610 篇论文检索台。",
      chart_2026_title: "2026 年逐月爆发曲线",
      chart_2026_sub: "1 月 (12) → 12 月 (112) · 仅 2026 Q4 即占十年总语料的 45.6%",
      chart_year_title: "十年增长趋势（2016–2026）",
      chart_year_sub: "仅 2026 年即涌现 456 篇，占全库 74.8%",
      chart_btn_monthly: "2026 逐月",
      chart_btn_yearly: "2016–2026",
      chart_axis_title: "7 大交互方向主轴",
      chart_axis_sub: "自下而上开放编码 · 点击即筛选",
      sec_tax_eyebrow: "涌现式分类法",
      sec_tax_title: "7 大顶层分支 · 25 个子专题",
      sec_tax_desc: "零重复单主归属 + 跨轴交叉标签。点击任意目录卡片或子专题标签直达对应论文列表。",
      sec_exp_eyebrow: "交互式全量检索引擎",
      sec_exp_title: "全文搜索与多维筛选 610 篇核验论文",
      btn_export_csv: "导出当前 CSV",
      btn_export_bib: "导出当前 BibTeX",
      view_cards: "卡片视图",
      view_table: "学术表格",
      filter_code: "含开源代码/主页 (432)",
      filter_peer: "同行评审发表 (193)",
      filter_q4: "2026 Q4 前沿 (278)",
      btn_reset: "重置筛选",
      th_date: "日期",
      th_paper: "论文与核心方法",
      th_venue: "会议 / 期刊",
      th_branch: "分支 / 代码媒介",
      th_links: "直达链接",
      btn_load_more: "再加载 24 篇",
      btn_show_all: "展开全部结果",
      sec_mile_eyebrow: "十年必读路线",
      sec_mile_title: "必读 Top 15 里程碑论文（2016–2026）",
      sec_mile_desc: "横跨全部 7 大分支的 15 篇范式跃迁代表作，点击任意卡片展开四段式精读。",
      sec_ver_eyebrow: "零幻觉核验协议",
      sec_ver_title: "全量 API 校验与开放数据集",
      sec_ver_desc:
        "全部条目经 <code>export.arxiv.org</code>、Crossref、DBLP、ACL Anthology 与 OpenReview 实时核验，内置持续集成校验脚本（<code>scripts/audit_repo.py</code>）；244 篇边界外论文全部透明归档备查。",
      vstat_arxiv: "arXiv 标题精确匹配",
      vstat_excl: "边界剔除透明审计",
      vstat_broken: "撤稿与失效断链",
      sec_bib_eyebrow: "引用本论文库",
      btn_copy: "复制 BibTeX",
      license_note:
        "开源双协议：文档、分类与结构化数据采用 <strong>CC-BY-4.0</strong>，自动化脚本与 CI 代码采用 <strong>MIT</strong>。欢迎通过 <code>CONTRIBUTING.md</code> 提交 PR。",
      dd_pain: "切入痛点 (Pain Point)",
      dd_method: "核心方法与思想 (Core Method & Insight)",
      dd_results: "关键结果与定位 (Key Results & Positioning)",
      modal_abstract: "原始英文摘要 (Original Abstract)",
      search_placeholder: "搜索标题、CV-xxx、作者、会议、代码媒介、核心方法或摘要...",
      all_branches: "全部 7 大分支",
      all_subfiles: "全部 25 个子专题",
      all_cross: "全部跨轴专题",
      all_years: "全部年份 (2016–2026)",
      deep_dive_cta: "展开精读 →",
      no_results: "没有符合当前筛选条件的论文。",
    },
  };

  function detectRepoUrl() {
    const host = window.location.hostname || "";
    const pathParts = (window.location.pathname || "/").split("/").filter(Boolean);
    if (host.endsWith(".github.io")) {
      const owner = host.slice(0, -".github.io".length);
      if (pathParts.length > 0 && pathParts[0] !== "index.html") {
        return `https://github.com/${owner}/${pathParts[0]}`;
      }
      return `https://github.com/${owner}/${owner}.github.io`;
    }
    return DEFAULT_REPO_URL;
  }

  const REPO_URL = detectRepoUrl();

  const state = {
    data: null,
    folderMap: {},
    crossMap: {},
    paperMap: {},
    lang: localStorage.getItem("cv_lang") || "en",
    theme: localStorage.getItem("cv_theme") || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"),
    chartMode: "monthly",
    viewMode: "cards",
    query: "",
    folder: "",
    subfile: "",
    cross: "",
    year: "",
    month: "",
    codeOnly: false,
    peerOnly: false,
    q4Only: false,
    sort: "newest",
    limit: PAGE_SIZE,
    filtered: [],
    modalIndex: -1,
    initialized: false,
  };

  const $ = (sel) => document.querySelector(sel);

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function showToast(msg) {
    const el = $("#toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(showToast._t);
    showToast._t = setTimeout(() => el.classList.remove("show"), 2200);
  }

  function copyText(text, successMsg) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(
        () => showToast(successMsg),
        () => fallbackCopy(text, successMsg)
      );
    } else {
      fallbackCopy(text, successMsg);
    }
  }

  function fallbackCopy(text, successMsg) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
      showToast(successMsg);
    } catch (_) {
      showToast("Copy failed — please copy manually.");
    }
    document.body.removeChild(ta);
  }

  function buildPaperBibtex(p) {
    const firstAuthor = (p.authors && p.authors[0] ? p.authors[0].split(/\s+/).pop() : "author")
      .toLowerCase()
      .replace(/[^a-z0-9]/g, "");
    const key = `${firstAuthor || "paper"}${p.year || "2026"}_${p.id.toLowerCase().replace("-", "")}`;
    const authorsStr = (p.authors && p.authors.length ? p.authors.join(" and ") : "Unknown Authors");
    const isArxivOnly = !p.peer_reviewed && p.arxiv_id;
    const entryType = isArxivOnly ? "article" : "inproceedings";
    const lines = [
      `@${entryType}{${key},`,
      `  title     = {${p.title}},`,
      `  author    = {${authorsStr}},`,
      isArxivOnly
        ? `  journal   = {arXiv preprint arXiv:${p.arxiv_id}},`
        : `  booktitle = {${p.venue}},`,
      `  year      = {${p.year || ""}},`,
    ];
    if (p.url) lines.push(`  url       = {${p.url}},`);
    lines.push("}");
    return lines.join("\n");
  }

  function buildRepoBibtex(stats) {
    return `@misc{xing2026awesome_code_video_papers,
  title        = {Awesome Code-Video Papers: A Comprehensive Survey and Curated Repository of Code-Video Interaction (2016--2026)},
  author       = {Xing, Zihan},
  year         = {2026},
  month        = {dec},
  note         = {AI4GC Lab, Zhejiang University. ${stats.total_papers} verified papers across 7 interaction axes (2016-05-27 to 2026-12-24, cutoff 2026-12-28)},
  howpublished = {\\url{${REPO_URL}}}
}`;
  }

  function applyTheme(theme) {
    state.theme = theme;
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("cv_theme", theme);
    const sun = $("#theme-icon-sun");
    const moon = $("#theme-icon-moon");
    if (sun && moon) {
      sun.style.display = theme === "dark" ? "none" : "block";
      moon.style.display = theme === "dark" ? "block" : "none";
    }
  }

  function applyLanguage(lang) {
    state.lang = lang;
    localStorage.setItem("cv_lang", lang);
    document.documentElement.lang = lang === "zh" ? "zh-CN" : "en";
    $("#lang-label").textContent = lang === "zh" ? "EN" : "中文";
    const dict = I18N[lang] || I18N.en;

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const k = el.getAttribute("data-i18n");
      if (dict[k] !== undefined) {
        if (dict[k].includes("<")) el.innerHTML = dict[k];
        else el.textContent = dict[k];
      }
    });

    const searchInput = $("#search-input");
    if (searchInput) searchInput.placeholder = dict.search_placeholder;

    if (state.data) {
      const s = state.data.stats;
      $("#nav-paper-count").textContent = lang === "zh" ? `${s.total_papers} 篇论文` : `${s.total_papers} Papers`;
      $("#kpi-total-meta").textContent =
        lang === "zh"
          ? `${s.arxiv_papers} 篇 arXiv + ${s.non_arxiv_papers} 篇非 arXiv · 透明审计 ${s.excluded_borderline} 篇边界剔除`
          : `${s.arxiv_papers} arXiv + ${s.non_arxiv_papers} Non-arXiv · ${s.excluded_borderline} excluded logged`;
      $("#kpi-q4-meta").textContent =
        lang === "zh"
          ? `2026 年共收录 ${s.papers_2026} 篇（占十年总量 ${s.papers_2026_pct}%）`
          : `${s.papers_2026} papers in 2026 (${s.papers_2026_pct}% of decade)`;
      populateDropdowns();
      renderTimelineChart();
      renderAxisBars();
      renderCrossCards();
      renderTaxonomy();
      if (state.initialized) renderResults();
    }
  }

  function wireRepoLinks() {
    $("#nav-github-link").href = REPO_URL;
    $("#footer-github").href = REPO_URL;
    $("#footer-readme-zh").href = `${REPO_URL}/blob/main/README.md`;
    $("#footer-readme-en").href = `${REPO_URL}/blob/main/README_en.md`;
    $("#footer-taxonomy").href = `${REPO_URL}/blob/main/00_taxonomy_and_evolution.md`;
    $("#footer-audit").href = `${REPO_URL}/blob/main/data/audit_report.md`;
  }

  /* ---------- Charts (Crisp Pure SVG) ---------- */
  function renderTimelineChart() {
    const wrap = $("#timeline-chart-wrap");
    if (!wrap || !state.data) return;
    const dict = I18N[state.lang];
    const isMonthly = state.chartMode === "monthly";

    $("#timeline-chart-title").textContent = isMonthly ? dict.chart_2026_title : dict.chart_year_title;
    $("#timeline-chart-sub").textContent = isMonthly ? dict.chart_2026_sub : dict.chart_year_sub;

    const series = isMonthly
      ? state.data.monthly_2026.map((d) => ({
          key: d.month,
          label: d.label,
          count: d.count,
          highlight: d.is_q4,
        }))
      : state.data.year_series.map((d) => ({
          key: d.year,
          label: d.year,
          count: d.count,
          highlight: d.year === "2026",
        }));

    const maxVal = Math.max(...series.map((d) => d.count), 1);
    const W = 680;
    const H = 250;
    const padL = 36;
    const padR = 16;
    const padT = 26;
    const padB = 34;
    const innerW = W - padL - padR;
    const innerH = H - padT - padB;
    const step = innerW / series.length;
    const barW = Math.min(36, step * 0.62);

    const gridLines = [0.25, 0.5, 0.75, 1.0].map((frac) => {
      const y = padT + innerH * (1 - frac);
      const val = Math.round(maxVal * frac);
      return `
        <line x1="${padL}" y1="${y.toFixed(1)}" x2="${W - padR}" y2="${y.toFixed(1)}" stroke="var(--border)" stroke-dasharray="3 4" />
        <text x="${padL - 8}" y="${(y + 4).toFixed(1)}" text-anchor="end" font-size="10.5" fill="var(--text-muted)" font-family="var(--font-mono)">${val}</text>
      `;
    });

    const bars = series.map((d, i) => {
      const cx = padL + i * step + step / 2;
      const bh = Math.max(4, (d.count / maxVal) * innerH);
      const x = cx - barW / 2;
      const y = padT + innerH - bh;
      const isSelected = (isMonthly && state.month === d.key) || (!isMonthly && state.year === d.key);
      const fill = isSelected
        ? "var(--rose)"
        : d.highlight
        ? "url(#barGradHot)"
        : "url(#barGradCool)";

      return `
        <g class="chart-bar-group" data-key="${esc(d.key)}" data-mode="${isMonthly ? "monthly" : "yearly"}">
          <title>${esc(d.label)}: ${d.count} papers (click to filter)</title>
          <rect class="chart-bar-rect" x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${barW.toFixed(1)}" height="${bh.toFixed(1)}" rx="6" fill="${fill}" />
          <text x="${cx.toFixed(1)}" y="${(y - 6).toFixed(1)}" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)" font-family="var(--font-mono)">${d.count}</text>
          <text x="${cx.toFixed(1)}" y="${H - 12}" text-anchor="middle" font-size="11" fill="${d.highlight ? "var(--text)" : "var(--text-muted)"}" font-weight="${d.highlight ? "700" : "500"}" font-family="var(--font-mono)">${esc(d.label)}</text>
        </g>
      `;
    });

    wrap.innerHTML = `
      <svg class="chart-svg" viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid meet">
        <defs>
          <linearGradient id="barGradHot" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#e11d48" />
            <stop offset="100%" stop-color="#4f46e5" />
          </linearGradient>
          <linearGradient id="barGradCool" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#0891b2" />
            <stop offset="100%" stop-color="#4f46e5" stop-opacity="0.72" />
          </linearGradient>
        </defs>
        ${gridLines.join("")}
        <line x1="${padL}" y1="${padT + innerH}" x2="${W - padR}" y2="${padT + innerH}" stroke="var(--border-strong)" />
        ${bars.join("")}
      </svg>
    `;

    wrap.querySelectorAll(".chart-bar-group").forEach((g) => {
      g.addEventListener("click", () => {
        const key = g.getAttribute("data-key");
        const mode = g.getAttribute("data-mode");
        if (mode === "monthly") {
          state.month = state.month === key ? "" : key;
          state.year = state.month ? "2026" : "";
          state.q4Only = false;
        } else {
          state.month = "";
          state.year = state.year === key ? "" : key;
          state.q4Only = false;
        }
        syncControlsFromState();
        applyFilters();
        renderTimelineChart();
        scrollToExplorer();
      });
    });
  }

  function renderAxisBars() {
    const container = $("#axis-bars");
    if (!container || !state.data) return;
    const total = state.data.stats.total_papers;
    const maxC = Math.max(...state.data.folders.map((f) => f.count), 1);

    container.innerHTML = state.data.folders
      .map((f) => {
        const pct = ((f.count / total) * 100).toFixed(1);
        const widthPct = ((f.count / maxC) * 100).toFixed(1);
        const label = state.lang === "zh" ? f.name_zh : `${f.short_en} · ${f.axis_badge}`;
        const active = state.folder === f.id ? " active" : "";
        return `
          <div class="axis-row${active}" data-folder="${esc(f.id)}">
            <div class="axis-row-head">
              <span class="axis-row-name">${esc(label)}</span>
              <span class="axis-row-count">${f.count} (${pct}%)</span>
            </div>
            <div class="axis-track">
              <div class="axis-fill" style="width:${widthPct}%;background:${f.color}"></div>
            </div>
          </div>
        `;
      })
      .join("");

    container.querySelectorAll(".axis-row").forEach((row) => {
      row.addEventListener("click", () => {
        const fid = row.getAttribute("data-folder");
        state.folder = state.folder === fid ? "" : fid;
        state.subfile = "";
        syncControlsFromState();
        applyFilters();
        renderAxisBars();
        scrollToExplorer();
      });
    });
  }

  function renderCrossCards() {
    const grid = $("#cross-grid");
    if (!grid || !state.data) return;
    grid.innerHTML = state.data.cross_tags
      .map((ct) => {
        const title = state.lang === "zh" ? ct.label_zh : ct.label_en;
        const desc = state.lang === "zh" ? ct.desc_zh : ct.desc_en;
        const active = state.cross === ct.id ? " active" : "";
        return `
          <button class="cross-card${active}" data-cross="${esc(ct.id)}">
            <div class="cross-card-top">
              <span class="eyebrow" style="margin:0">CROSS-AXIS</span>
              <span class="cross-count">${ct.count}</span>
            </div>
            <h4 class="cross-title">${esc(title)}</h4>
            <p class="cross-desc">${esc(desc)}</p>
          </button>
        `;
      })
      .join("");

    grid.querySelectorAll(".cross-card").forEach((btn) => {
      btn.addEventListener("click", () => {
        const cid = btn.getAttribute("data-cross");
        state.cross = state.cross === cid ? "" : cid;
        syncControlsFromState();
        applyFilters();
        renderCrossCards();
        scrollToExplorer();
      });
    });
  }

  /* ---------- Taxonomy 7x25 ---------- */
  function renderTaxonomy() {
    const grid = $("#taxonomy-grid");
    if (!grid || !state.data) return;
    grid.innerHTML = state.data.folders
      .map((f) => {
        const name = state.lang === "zh" ? f.name_zh : `${f.short_en}: ${f.name_en}`;
        const desc = state.lang === "zh" ? f.desc_zh : f.desc_en;
        const pills = f.subfiles
          .map(
            (sf) => `
            <button class="subfile-pill" data-folder="${esc(f.id)}" data-subfile="${esc(sf.file)}" title="${esc(sf.rationale)}">
              <span>${esc(sf.title)}</span>
              <strong>${sf.count}</strong>
            </button>`
          )
          .join("");
        return `
          <article class="tax-card">
            <div class="tax-accent" style="background:${f.color}"></div>
            <div class="tax-body">
              <div class="tax-top">
                <span class="tax-axis-badge" style="color:${f.color};background:${f.color}18">${esc(f.axis_badge)}</span>
                <span class="tax-count">${f.count} papers</span>
              </div>
              <h3 class="tax-title" data-folder="${esc(f.id)}">${esc(name)}</h3>
              <p class="tax-desc">${esc(desc)}</p>
              <div class="subfile-pills">${pills}</div>
            </div>
          </article>
        `;
      })
      .join("");

    grid.querySelectorAll(".tax-title").forEach((h) => {
      h.addEventListener("click", () => {
        state.folder = h.getAttribute("data-folder");
        state.subfile = "";
        syncControlsFromState();
        applyFilters();
        renderAxisBars();
        scrollToExplorer();
      });
    });

    grid.querySelectorAll(".subfile-pill").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.folder = btn.getAttribute("data-folder");
        state.subfile = btn.getAttribute("data-subfile");
        syncControlsFromState();
        applyFilters();
        renderAxisBars();
        scrollToExplorer();
      });
    });
  }

  /* ---------- Milestones ---------- */
  function renderMilestones() {
    const grid = $("#milestones-grid");
    if (!grid || !state.data) return;
    grid.innerHTML = state.data.milestones
      .map((m) => {
        const f = state.folderMap[m.folder] || { color: "#4f46e5", short_en: "" };
        return `
          <article class="milestone-card" data-pid="${esc(m.id)}">
            <div class="mile-rank" style="background:${f.color}">${String(m.rank).padStart(2, "0")}</div>
            <div class="mile-content">
              <div class="mile-head">
                <span class="mile-name">${esc(m.short)}</span>
                <span class="cv-badge">${esc(m.id)}</span>
                <span class="date-text">${esc(m.date)}</span>
                <span class="venue-badge ${m.venue !== "arXiv" ? "is-peer" : ""}">${esc(m.venue)}</span>
              </div>
              <p class="mile-summary">${esc(m.summary)}</p>
            </div>
          </article>
        `;
      })
      .join("");

    grid.querySelectorAll(".milestone-card").forEach((card) => {
      card.addEventListener("click", () => openModalById(card.getAttribute("data-pid")));
    });
  }

  /* ---------- Dropdowns & Filtering ---------- */
  function populateDropdowns() {
    const dict = I18N[state.lang];
    const fSel = $("#filter-folder");
    const cSel = $("#filter-cross");
    const ySel = $("#filter-year");

    fSel.innerHTML =
      `<option value="">${esc(dict.all_branches)}</option>` +
      state.data.folders
        .map((f) => `<option value="${esc(f.id)}">${esc(state.lang === "zh" ? f.name_zh : f.short_en)} (${f.count})</option>`)
        .join("");

    cSel.innerHTML =
      `<option value="">${esc(dict.all_cross)}</option>` +
      state.data.cross_tags
        .map((ct) => `<option value="${esc(ct.id)}">${esc(state.lang === "zh" ? ct.label_zh : ct.label_en)} (${ct.count})</option>`)
        .join("");

    const yearsDesc = [...state.data.year_series].reverse();
    ySel.innerHTML =
      `<option value="">${esc(dict.all_years)}</option>` +
      yearsDesc.map((y) => `<option value="${esc(y.year)}">${esc(y.year)} (${y.count})</option>`).join("");

    populateSubfileDropdown();
    syncControlsFromState();
  }

  function populateSubfileDropdown() {
    const dict = I18N[state.lang];
    const sSel = $("#filter-subfile");
    const folders = state.folder ? [state.folderMap[state.folder]].filter(Boolean) : state.data.folders;
    let html = `<option value="">${esc(dict.all_subfiles)}</option>`;
    for (const f of folders) {
      for (const sf of f.subfiles) {
        const prefix = state.folder ? "" : `${f.short_en.split(".")[0]} · `;
        html += `<option value="${esc(sf.file)}">${esc(prefix + sf.title)} (${sf.count})</option>`;
      }
    }
    sSel.innerHTML = html;
    sSel.value = state.subfile;
  }

  function syncControlsFromState() {
    $("#filter-folder").value = state.folder;
    populateSubfileDropdown();
    $("#filter-subfile").value = state.subfile;
    $("#filter-cross").value = state.cross;
    $("#filter-year").value = state.year;
    $("#filter-sort").value = state.sort;
    $("#search-input").value = state.query;
    $("#btn-clear-search").style.display = state.query ? "inline-flex" : "none";
    $("#toggle-code").setAttribute("aria-pressed", String(state.codeOnly));
    $("#toggle-peer").setAttribute("aria-pressed", String(state.peerOnly));
    $("#toggle-q4").setAttribute("aria-pressed", String(state.q4Only));
  }

  function applyFilters() {
    if (!state.data) return;
    const q = state.query.trim().toLowerCase();
    const tokens = q ? q.split(/\s+/).filter(Boolean) : [];

    let list = state.data.papers.filter((p) => {
      if (state.folder && p.folder !== state.folder) return false;
      if (state.subfile && p.subfile !== state.subfile) return false;
      if (state.cross && !p.cross_tags.includes(state.cross)) return false;
      if (state.year && String(p.year) !== state.year) return false;
      if (state.month && !p.date.startsWith(state.month)) return false;
      if (state.codeOnly && !p.code) return false;
      if (state.peerOnly && !p.peer_reviewed) return false;
      if (state.q4Only && !(p.date >= "2026-10-01" && p.date <= "2026-12-31")) return false;
      if (tokens.length) {
        const hay = p._search;
        for (const t of tokens) {
          if (!hay.includes(t)) return false;
        }
      }
      return true;
    });

    const idNum = (s) => parseInt(s.replace(/\D+/g, ""), 10) || 0;
    if (state.sort === "newest") {
      list.sort((a, b) => (b.date !== a.date ? b.date.localeCompare(a.date) : idNum(b.id) - idNum(a.id)));
    } else if (state.sort === "oldest") {
      list.sort((a, b) => (a.date !== b.date ? a.date.localeCompare(b.date) : idNum(a.id) - idNum(b.id)));
    } else if (state.sort === "id_asc") {
      list.sort((a, b) => idNum(a.id) - idNum(b.id));
    } else if (state.sort === "code_first") {
      list.sort((a, b) => Number(Boolean(b.code)) - Number(Boolean(a.code)) || b.date.localeCompare(a.date));
    }

    state.filtered = list;
    state.limit = PAGE_SIZE;
    renderActiveChips();
    renderResults();
  }

  function renderActiveChips() {
    const chips = [];
    if (state.folder && state.folderMap[state.folder]) {
      chips.push({ key: "folder", label: state.folderMap[state.folder].short_en });
    }
    if (state.subfile) {
      chips.push({ key: "subfile", label: state.subfile.replace(".md", "") });
    }
    if (state.cross && state.crossMap[state.cross]) {
      chips.push({ key: "cross", label: state.crossMap[state.cross].short_en });
    }
    if (state.month) {
      chips.push({ key: "month", label: `Month: ${state.month}` });
    } else if (state.year) {
      chips.push({ key: "year", label: `Year: ${state.year}` });
    }
    if (state.codeOnly) chips.push({ key: "codeOnly", label: "Has Code" });
    if (state.peerOnly) chips.push({ key: "peerOnly", label: "Peer-Reviewed" });
    if (state.q4Only) chips.push({ key: "q4Only", label: "2026 Q4" });
    if (state.query.trim()) chips.push({ key: "query", label: `"${state.query.trim()}"` });

    const wrap = $("#active-chips");
    wrap.innerHTML = chips
      .map(
        (c) => `<span class="active-chip">${esc(c.label)} <button data-rm="${esc(c.key)}" aria-label="Remove filter">&times;</button></span>`
      )
      .join("");

    $("#btn-reset-filters").style.display = chips.length ? "inline" : "none";

    wrap.querySelectorAll("button[data-rm]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const k = btn.getAttribute("data-rm");
        if (k === "folder") {
          state.folder = "";
          state.subfile = "";
        } else if (k === "month") {
          state.month = "";
          state.year = "";
        } else if (typeof state[k] === "boolean") {
          state[k] = false;
        } else {
          state[k] = "";
        }
        syncControlsFromState();
        applyFilters();
        renderTimelineChart();
        renderAxisBars();
        renderCrossCards();
      });
    });
  }

  function renderResults() {
    const total = state.data.papers.length;
    const matched = state.filtered.length;
    const shown = state.filtered.slice(0, state.limit);
    const dict = I18N[state.lang];

    $("#result-count").textContent =
      state.lang === "zh" ? `匹配 ${matched} / ${total} 篇` : `Showing ${shown.length} of ${matched} papers (${total} total)`;

    const cardsWrap = $("#papers-container");
    const tableWrap = $("#papers-table-wrap");
    const pagBar = $("#pagination-bar");

    if (matched === 0) {
      cardsWrap.style.display = "grid";
      tableWrap.style.display = "none";
      pagBar.style.display = "none";
      cardsWrap.innerHTML = `<div class="empty-state"><strong>${esc(dict.no_results)}</strong></div>`;
      return;
    }

    if (state.viewMode === "cards") {
      cardsWrap.style.display = "grid";
      tableWrap.style.display = "none";
      cardsWrap.innerHTML = shown
        .map((p) => {
          const f = state.folderMap[p.folder] || { color: "#4f46e5", short_en: "" };
          const crossHtml = p.cross_tags
            .slice(0, 2)
            .map((t) => `<span class="micro-tag tag-cross">${esc(state.crossMap[t]?.short_en || t)}</span>`)
            .join("");
          const codeBtn = p.code
            ? `<a class="mini-link code-link" href="${esc(p.code)}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">Code</a>`
            : "";
          return `
            <article class="paper-card" data-pid="${esc(p.id)}" style="--card-accent:${f.color}">
              <div class="card-meta-top">
                <div class="card-meta-left">
                  <span class="cv-badge">${esc(p.id)}</span>
                  <span class="date-text">${esc(p.date)}</span>
                </div>
                <span class="venue-badge ${p.peer_reviewed ? "is-peer" : ""}" title="${esc(p.venue)}">${esc(p.venue)}</span>
              </div>
              <h3 class="card-short">${esc(p.short)}</h3>
              <p class="card-full-title">${esc(p.title)}</p>
              <p class="card-summary">${esc(p.method)}</p>
              <div class="card-tags">
                <span class="micro-tag">${esc(f.short_en)}</span>
                <span class="micro-tag" title="${esc(p.medium)}">${esc(p.medium)}</span>
                ${crossHtml}
              </div>
              <div class="card-footer">
                <div class="card-links">
                  <a class="mini-link" href="${esc(p.url)}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">Paper</a>
                  ${codeBtn}
                </div>
                <span class="deep-dive-hint">${esc(dict.deep_dive_cta)}</span>
              </div>
            </article>
          `;
        })
        .join("");

      cardsWrap.querySelectorAll(".paper-card").forEach((el) => {
        el.addEventListener("click", () => openModalById(el.getAttribute("data-pid")));
      });
    } else {
      cardsWrap.style.display = "none";
      tableWrap.style.display = "block";
      $("#papers-table-body").innerHTML = shown
        .map((p) => {
          const f = state.folderMap[p.folder] || { color: "#4f46e5", short_en: "" };
          const codeLink = p.code
            ? `<a class="mini-link code-link" href="${esc(p.code)}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">Code</a>`
            : "";
          return `
            <tr data-pid="${esc(p.id)}">
              <td><span class="cv-badge">${esc(p.id)}</span></td>
              <td style="white-space:nowrap"><span class="date-text">${esc(p.date)}</span></td>
              <td>
                <div class="tbl-title">${esc(p.short)} — <span style="font-weight:500;color:var(--text-secondary)">${esc(p.title)}</span></div>
                <div class="tbl-sub">${esc(p.method)}</div>
              </td>
              <td><span class="venue-badge ${p.peer_reviewed ? "is-peer" : ""}">${esc(p.venue)}</span></td>
              <td>
                <div style="font-size:12px;font-weight:600;color:${f.color}">${esc(f.short_en)}</div>
                <div style="font-size:11.5px;color:var(--text-muted);max-width:190px">${esc(p.medium)}</div>
              </td>
              <td style="white-space:nowrap">
                <div class="card-links">
                  <a class="mini-link" href="${esc(p.url)}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">Paper</a>
                  ${codeLink}
                </div>
              </td>
            </tr>
          `;
        })
        .join("");

      $("#papers-table-body")
        .querySelectorAll("tr")
        .forEach((tr) => tr.addEventListener("click", () => openModalById(tr.getAttribute("data-pid"))));
    }

    if (shown.length < matched) {
      pagBar.style.display = "flex";
      const rem = matched - shown.length;
      $("#btn-load-more").textContent =
        state.lang === "zh"
          ? `再加载 ${Math.min(PAGE_SIZE, rem)} 篇（剩余 ${rem} 篇）`
          : `Load ${Math.min(PAGE_SIZE, rem)} More (${rem} left)`;
    } else {
      pagBar.style.display = "none";
    }
  }

  /* ---------- Modal Reader ---------- */
  function openModalById(pid) {
    const p = state.paperMap[pid];
    if (!p) return;
    state.modalIndex = state.filtered.findIndex((x) => x.id === pid);
    renderModal(p);
    $("#paper-modal").hidden = false;
    document.body.style.overflow = "hidden";
    if (window.location.hash !== `#${pid}`) {
      history.replaceState(null, "", `#${pid}`);
    }
  }

  function closeModal() {
    $("#paper-modal").hidden = true;
    document.body.style.overflow = "";
    if (/^#CV-\d+$/i.test(window.location.hash)) {
      history.replaceState(null, "", window.location.pathname + window.location.search);
    }
  }

  function renderModal(p) {
    const f = state.folderMap[p.folder] || { color: "#4f46e5", short_en: p.folder };
    const badges = [
      `<span class="cv-badge">${esc(p.id)}</span>`,
      `<span class="tax-axis-badge" style="color:${f.color};background:${f.color}18">${esc(f.short_en)}</span>`,
      `<span class="venue-badge ${p.peer_reviewed ? "is-peer" : ""}">${esc(p.venue)}</span>`,
      ...p.cross_tags.map((t) => `<span class="micro-tag tag-cross">${esc(state.crossMap[t]?.short_en || t)}</span>`),
    ];
    $("#modal-badges").innerHTML = badges.join("");
    $("#modal-title").textContent = `${p.title} (${p.short})`;
    $("#modal-meta-line").textContent = `${p.date} · ${p.canonical_id} · ${p.medium} · ${p.subfile_title}`;
    $("#modal-authors").textContent = p.authors && p.authors.length ? p.authors.join(", ") : "Authors available on publisher page";

    const ghMdUrl = `${REPO_URL}/blob/main/${p.folder}/${p.subfile}#${p.id}`;
    const actions = [
      `<a class="btn btn-sm btn-primary" href="${esc(p.url)}" target="_blank" rel="noopener noreferrer">Read Paper ↗</a>`,
      p.code
        ? `<a class="btn btn-sm btn-secondary" href="${esc(p.code)}" target="_blank" rel="noopener noreferrer">Code / Project ↗</a>`
        : "",
      `<a class="btn btn-sm btn-ghost" href="${esc(ghMdUrl)}" target="_blank" rel="noopener noreferrer">GitHub Entry ↗</a>`,
      `<button class="btn btn-sm btn-ghost" id="btn-share-paper">Copy Link #${esc(p.id)}</button>`,
    ];
    $("#modal-actions").innerHTML = actions.join("");
    $("#btn-share-paper").addEventListener("click", () => {
      const url = `${window.location.origin}${window.location.pathname}#${p.id}`;
      copyText(url, `Copied direct link to ${p.id}`);
    });

    $("#modal-pain").textContent = p.pain;
    $("#modal-method").textContent = p.method;
    $("#modal-results").textContent = p.results;

    const absWrap = $("#modal-abstract-wrap");
    if (p.abstract) {
      absWrap.style.display = "block";
      absWrap.open = false;
      $("#modal-abstract").textContent = p.abstract;
    } else {
      absWrap.style.display = "none";
    }

    const bib = buildPaperBibtex(p);
    $("#modal-bib").textContent = bib;
    $("#modal-copy-bib").onclick = () => copyText(bib, `Copied BibTeX for ${p.id}`);

    $("#modal-prev").disabled = state.modalIndex <= 0;
    $("#modal-next").disabled = state.modalIndex < 0 || state.modalIndex >= state.filtered.length - 1;
  }

  /* ---------- Export Filtered Data ---------- */
  function downloadBlob(content, filename, mime) {
    const blob = new Blob([content], { type: mime });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  }

  function exportFilteredCsv() {
    const cols = ["id", "date", "short", "title", "venue", "folder", "subfile", "medium", "url", "code"];
    const csvEsc = (v) => `"${String(v ?? "").replace(/"/g, '""')}"`;
    const rows = [
      cols.join(","),
      ...state.filtered.map((p) => cols.map((c) => csvEsc(p[c])).join(",")),
    ];
    downloadBlob("\uFEFF" + rows.join("\n"), `code_video_papers_filtered_${state.filtered.length}.csv`, "text/csv;charset=utf-8;");
    showToast(`Exported ${state.filtered.length} papers to CSV`);
  }

  function exportFilteredBib() {
    const bib = state.filtered.map(buildPaperBibtex).join("\n\n");
    downloadBlob(bib, `code_video_papers_filtered_${state.filtered.length}.bib`, "application/x-bibtex;charset=utf-8;");
    showToast(`Exported ${state.filtered.length} BibTeX entries`);
  }

  function scrollToExplorer() {
    const el = $("#explorer");
    if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  /* ---------- Init ---------- */
  async function init() {
    applyTheme(state.theme);
    wireRepoLinks();

    // Wire UI listeners
    $("#btn-theme").addEventListener("click", () => applyTheme(state.theme === "dark" ? "light" : "dark"));
    $("#btn-lang").addEventListener("click", () => applyLanguage(state.lang === "en" ? "zh" : "en"));

    $("#btn-focus-search").addEventListener("click", () => {
      scrollToExplorer();
      setTimeout(() => $("#search-input").focus(), 250);
    });

    document.querySelectorAll(".seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".seg-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        state.chartMode = btn.getAttribute("data-chart-mode");
        renderTimelineChart();
      });
    });

    let searchTimer = null;
    $("#search-input").addEventListener("input", (e) => {
      state.query = e.target.value;
      $("#btn-clear-search").style.display = state.query ? "inline-flex" : "none";
      clearTimeout(searchTimer);
      searchTimer = setTimeout(applyFilters, 110);
    });

    $("#btn-clear-search").addEventListener("click", () => {
      state.query = "";
      syncControlsFromState();
      applyFilters();
      $("#search-input").focus();
    });

    $("#filter-folder").addEventListener("change", (e) => {
      state.folder = e.target.value;
      state.subfile = "";
      populateSubfileDropdown();
      renderAxisBars();
      applyFilters();
    });

    $("#filter-subfile").addEventListener("change", (e) => {
      state.subfile = e.target.value;
      applyFilters();
    });

    $("#filter-cross").addEventListener("change", (e) => {
      state.cross = e.target.value;
      renderCrossCards();
      applyFilters();
    });

    $("#filter-year").addEventListener("change", (e) => {
      state.year = e.target.value;
      state.month = "";
      renderTimelineChart();
      applyFilters();
    });

    $("#filter-sort").addEventListener("change", (e) => {
      state.sort = e.target.value;
      applyFilters();
    });

    $("#toggle-code").addEventListener("click", () => {
      state.codeOnly = !state.codeOnly;
      syncControlsFromState();
      applyFilters();
    });

    $("#toggle-peer").addEventListener("click", () => {
      state.peerOnly = !state.peerOnly;
      syncControlsFromState();
      applyFilters();
    });

    $("#toggle-q4").addEventListener("click", () => {
      state.q4Only = !state.q4Only;
      if (state.q4Only) {
        state.month = "";
        state.year = "";
      }
      syncControlsFromState();
      renderTimelineChart();
      applyFilters();
    });

    $("#btn-reset-filters").addEventListener("click", () => {
      state.query = "";
      state.folder = "";
      state.subfile = "";
      state.cross = "";
      state.year = "";
      state.month = "";
      state.codeOnly = false;
      state.peerOnly = false;
      state.q4Only = false;
      syncControlsFromState();
      renderTimelineChart();
      renderAxisBars();
      renderCrossCards();
      applyFilters();
    });

    $("#view-cards").addEventListener("click", () => {
      state.viewMode = "cards";
      $("#view-cards").classList.add("active");
      $("#view-table").classList.remove("active");
      renderResults();
    });

    $("#view-table").addEventListener("click", () => {
      state.viewMode = "table";
      $("#view-table").classList.add("active");
      $("#view-cards").classList.remove("active");
      renderResults();
    });

    $("#btn-load-more").addEventListener("click", () => {
      state.limit += PAGE_SIZE;
      renderResults();
    });

    $("#btn-show-all").addEventListener("click", () => {
      state.limit = state.filtered.length;
      renderResults();
    });

    $("#btn-export-csv").addEventListener("click", exportFilteredCsv);
    $("#btn-export-bib").addEventListener("click", exportFilteredBib);

    $("#modal-close").addEventListener("click", closeModal);
    $("#paper-modal").addEventListener("click", (e) => {
      if (e.target.id === "paper-modal") closeModal();
    });
    $("#modal-prev").addEventListener("click", () => {
      if (state.modalIndex > 0) openModalById(state.filtered[state.modalIndex - 1].id);
    });
    $("#modal-next").addEventListener("click", () => {
      if (state.modalIndex >= 0 && state.modalIndex < state.filtered.length - 1) {
        openModalById(state.filtered[state.modalIndex + 1].id);
      }
    });

    document.addEventListener("keydown", (e) => {
      const modalOpen = !$("#paper-modal").hidden;
      if (e.key === "Escape" && modalOpen) {
        closeModal();
      } else if (modalOpen && e.key === "ArrowLeft" && state.modalIndex > 0) {
        openModalById(state.filtered[state.modalIndex - 1].id);
      } else if (modalOpen && e.key === "ArrowRight" && state.modalIndex >= 0 && state.modalIndex < state.filtered.length - 1) {
        openModalById(state.filtered[state.modalIndex + 1].id);
      } else if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        scrollToExplorer();
        $("#search-input").focus();
      } else if (e.key === "/" && !modalOpen && document.activeElement.tagName !== "INPUT") {
        e.preventDefault();
        scrollToExplorer();
        $("#search-input").focus();
      }
    });

    // Load dataset
    try {
      const resp = await fetch("./data/site_data.json");
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const data = await resp.json();
      state.data = data;

      for (const f of data.folders) state.folderMap[f.id] = f;
      for (const ct of data.cross_tags) state.crossMap[ct.id] = ct;
      for (const p of data.papers) {
        p._search = [
          p.id,
          p.short,
          p.title,
          p.venue,
          p.medium,
          p.subfile_title,
          (p.authors || []).join(" "),
          p.pain,
          p.method,
          p.results,
          p.abstract,
        ]
          .join(" ")
          .toLowerCase();
        state.paperMap[p.id] = p;
      }

      // Live KPI hydration
      const s = data.stats;
      $("#nav-paper-count").textContent = `${s.total_papers} Papers`;
      $("#kpi-total").textContent = s.total_papers;
      $("#kpi-total-meta").textContent = `${s.arxiv_papers} arXiv + ${s.non_arxiv_papers} Non-arXiv · ${s.excluded_borderline} excluded logged`;
      $("#kpi-code").textContent = s.with_code;
      $("#kpi-code-pct").textContent = `${s.code_pct}%`;
      $("#kpi-peer").textContent = s.peer_reviewed;
      $("#kpi-q4").textContent = s.q4_2026;
      $("#kpi-q4-pct").textContent = `${s.q4_2026_pct}%`;
      $("#kpi-q4-meta").textContent = `${s.papers_2026} papers in 2026 (${s.papers_2026_pct}% of decade)`;

      const repoBib = buildRepoBibtex(s);
      $("#repo-bibtex").textContent = repoBib;
      $("#btn-hero-bibtex").addEventListener("click", () => copyText(repoBib, "Copied repository BibTeX!"));
      $("#btn-copy-repo-bib").addEventListener("click", () => copyText(repoBib, "Copied repository BibTeX!"));

      $("#explorer-loading").style.display = "none";

      applyLanguage(state.lang);
      renderMilestones();
      applyFilters();
      state.initialized = true;

      // Deep-link hash support (#CV-xxx)
      const checkHash = () => {
        if (/^#CV-\d+$/i.test(window.location.hash)) {
          openModalById(window.location.hash.slice(1).toUpperCase());
        }
      };
      checkHash();
      window.addEventListener("hashchange", checkHash);
    } catch (err) {
      $("#explorer-loading").innerHTML = `<div class="empty-state"><strong>Failed to load site data:</strong> ${esc(err.message)}</div>`;
    }
  }

  document.addEventListener("DOMContentLoaded", init);
})();
