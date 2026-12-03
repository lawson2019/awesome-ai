/* awesome-ai · 全站交互
   静态渲染 + 客户端筛选；中英切换、深浅主题；无框架、无外部依赖。

   ────────────────────────────────────────────────────────────────────────
   出站点击埋点（analytics，默认关闭）
   ────────────────────────────────────────────────────────────────────────
   默认不发任何请求。接入方式二选一：
     1) 在 HTML <head> 配置端点（留空即关闭）：
        <meta name="analytics-endpoint" content="https://example.com/collect">
     2) 页面里先于本脚本设置全局变量：
        window.__AA_ANALYTICS__ = { endpoint: "https://example.com/collect" };
   开启后，点击「打开仓库 / 打开模型卡 / HF / ModelScope / 模型主页」等外链时，
   通过 navigator.sendBeacon 发送一条事件：
        event:   "outbound_click"
        payload: { entry_id, target, host, page }
   不含个人信息、不含完整 URL 查询串；target ∈ repo | model | hub，
   host 为外链域名，page 为本页路径。未配置端点时：零请求、零报错。
   ──────────────────────────────────────────────────────────────────────── */
(function () {
  'use strict';

  var root = document.documentElement;
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var BASE = (function () { var m = $('meta[name="base"]'); return m ? m.content : ''; })();

  /* ---------------- 出站点击埋点模块 ----------------
     端点在每次上报时惰性读取，两种配置任一即可（须在本脚本执行前就位）：
       1) <meta name="analytics-endpoint" content="https://…/collect">
       2) window.__AA_ANALYTICS__ = { endpoint: "https://…/collect" }
     未配置时 track 直接返回：零请求、零报错。 */
  function analyticsEndpoint() {
    var meta = $('meta[name="analytics-endpoint"]');
    return (meta && meta.content && meta.content.trim()) ||
      (window.__AA_ANALYTICS__ && window.__AA_ANALYTICS__.endpoint) || '';
  }
  function trackOutbound(entryId, target, href) {
    var endpoint = analyticsEndpoint();
    if (!endpoint) return; // 未配置：静默返回，不发请求
    var host = '';
    try { host = new URL(href).host; } catch (e) { host = ''; }
    var payload = {
      event: 'outbound_click',
      entry_id: entryId || '',
      target: target || '',
      host: host,
      page: location.pathname
    };
    try {
      if (navigator.sendBeacon) navigator.sendBeacon(endpoint, JSON.stringify(payload));
    } catch (e) { /* 埋点失败不影响主流程 */ }
  }

  /* 外链点击委托：带 data-entry-id 的外链统一上报 */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[data-entry-id]');
    if (a) trackOutbound(a.dataset.entryId, a.dataset.target, a.href);
  });

  /* ---------------- 主题 ---------------- */
  var themeBtn = $('#themeBtn');
  var themeLabel = $('#themeLabel');
  var themeMeta = document.querySelector('meta[name="theme-color"]');

  function applyTheme(theme, persist) {
    var light = theme === 'light';
    root.setAttribute('data-theme', light ? 'light' : 'dark');
    if (themeMeta) themeMeta.setAttribute('content', light ? '#f4f1e4' : '#0a0b12');
    if (themeBtn) themeBtn.setAttribute('aria-pressed', light ? 'true' : 'false');
    if (themeLabel) themeLabel.textContent = light ? 'DARK' : 'LIGHT';
    if (persist) {
      try { localStorage.setItem('theme', light ? 'light' : 'dark'); } catch (e) {}
      syncUrl('theme', light ? 'light' : 'dark');
    }
  }

  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      applyTheme(root.getAttribute('data-theme') === 'light' ? 'dark' : 'light', true);
    });
  }

  /* ---------------- 语言 ---------------- */
  var EN = {
    'nav.index': 'Index',
    'nav.stats': 'Data',
    'nav.about': 'About',
    'search.ph': 'Search projects, tags…',
    'hud.star': 'STAR',
    'hud.index': 'INDEX',
    'hud.updated': 'UPDATED',
    'foot.tagline': 'A Chinese-first index of AI open source',
    'foot.updated': 'Data updated',
    'foot.entries': 'entries',
    'foot.stars': 'star counts are fetched, not live',
    'foot.rules': 'Inclusion rules',
    'foot.nominate': 'Nominate',
    'foot.json': 'Data JSON',
    'foot.rss': 'RSS',
    'foot.license': 'Content CC0-1.0 / code MIT',
    'foot.warn': 'Stars are not usability — check last commit and known pitfalls',
    'a11y.skip': 'Skip to main content',
    'card.hist': 'Historical reference',

    'idx.tab.type': 'By type',
    'idx.tab.scene': 'By use case',
    'idx.side.type': 'All types',
    'idx.side.scene': 'Use case',
    'idx.all': 'All',
    'idx.kicker': 'AWESOME-AI · SELECTION INDEX',
    'idx.readout.total': 'projects',
    'idx.readout.types': 'type memberships',
    'idx.readout.fresh': 'committed ≤30d',
    'idx.readout.hot': '10k+ stars',
    'idx.filter': 'Filters',
    'idx.label.type': 'Type',
    'idx.label.sub': 'Sub',
    'idx.label.scene': 'Use case',
    'idx.label.quality': 'Signals',
    'idx.q.fresh': 'Updated ≤30d',
    'idx.q.hot': '10k+ stars',
    'idx.q.trend': 'Reached top 30',
    'idx.q.excludehist': 'Exclude historical',
    'idx.match': 'matched',
    'idx.total': 'of',
    'idx.reset': 'Reset',
    'idx.sort': 'Sort',
    'idx.sort.stars': 'Stars',
    'idx.sort.growth': '7d growth',
    'idx.sort.updated': 'Last commit',
    'idx.sort.name': 'Name',
    'idx.empty.title': 'No matching entries',
    'idx.empty.text': 'Loosen the filters or reset to see everything.',
    'idx.empty.hot': 'Popular searches',
    'idx.picksub': 'Pick a type to see its sub-categories',
    'idx.more': 'Load more',
    'idx.noscript': 'Showing the first 100 server-rendered entries; full filtering, search and load-more require JavaScript.',

    'cmp.title': 'Compare',
    'cmp.count': 'selected',
    'cmp.open': 'Compare',
    'cmp.close': 'Close',
    'cmp.max': 'Up to 3 entries',
    'cmp.field.type': 'Type / Sub',
    'cmp.field.metric': 'Popularity',
    'cmp.field.lic': 'License',
    'cmp.field.host': 'Deployment',
    'cmp.field.doclang': 'Docs',
    'cmp.field.barrier': 'Onboarding barrier',
    'cmp.field.notes': 'Known pitfalls',
    'cmp.field.repo': 'Repository',
    'cmp.empty': 'No entry selected yet',

    'entry.crumb': 'Index',
    'entry.tags': 'Tags & membership',
    'entry.cohort': 'Peer position',
    'entry.cohort.top5': 'Top 5 in sub-category · bars scaled to max',
    'entry.cmp': 'Compare',
    'entry.cmp.manual': 'Direct alternatives · curated',
    'entry.cmp.auto': 'Others in this sub-category',
    'entry.pitfalls': 'Known pitfalls: ',
    'entry.badge.fresh': 'Committed ≤30d',
    'entry.badge.half': 'Updated ≤6mo',
    'entry.badge.stale': 'No update 6–12mo',
    'entry.badge.dead': 'No commit >1y',
    'entry.lic.free': 'Permissive',
    'entry.lic.copyleft': 'Copyleft',
    'entry.lic.nc': 'Non-commercial',
    'entry.lic.unknown': 'License unclear',
    'entry.lic.short.copyleft': 'copyleft',
    'entry.lic.short.nc': 'non-commercial',
    'entry.lic.short.unknown': 'unclear',
    'entry.docs': 'docs',
    'entry.fits': 'For',
    'entry.spec.heat': 'POPULARITY',
    'entry.spec.maint': 'MAINTENANCE',
    'entry.spec.lic': 'LICENSE & DEPLOY',
    'entry.spec.tax': 'TAXONOMY',
    'entry.spec.secondary': 'secondary',
    'entry.spec.peer': 'PEER RANK',
    'entry.spec.above': 'Above',
    'entry.spec.top': 'Highest in group',
    'entry.open.repo': 'Open repo',
    'entry.open.model': 'Open model card',
    'entry.source.note': 'Stars and last commit are fetched daily; known pitfalls are editorial.',

    'stats.title': 'Data',
    'stats.back': '← Back to index',
    'stats.snapshot': 'Snapshot',
    'stats.source': 'Source: GitHub',
    'stats.history': 'snapshots',
    'stats.projects': 'entries',
    'stats.stars': 'total stars',
    'stats.hot': '10k+ stars',
    'stats.fresh': 'committed ≤30d',
    'stats.bytype': 'By type',
    'stats.byactivity': 'By activity',
    'stats.byscene': 'By use case',
    'stats.bylicense': 'By license',
    'stats.top12': 'Stars top 12',
    'stats.act.1': 'Committed ≤30d',
    'stats.act.2': '30–180 days',
    'stats.act.3': 'Over 6 months',
    'stats.membership': 'Type / sub / use-case counts are memberships: a project can belong to several categories, so the sum can exceed the total.',

    'about.title': 'About',
    'about.back': '← Back to index',
    'about.notice': 'Long-form notes on this page are Chinese-only for now; the rest of the UI switches to English.'
  };

  /* 构建期注入的分类英文名：{type:{}, sub:{}, scene:{}, host:{}, doclang:{}} */
  var META = {};
  var metaEl = $('#i18n-tax');
  if (metaEl) {
    try { META = JSON.parse(metaEl.textContent || '{}'); } catch (e) { META = {}; }
  }

  function catLabel(kind, val) {
    if (root.lang !== 'en') return val;
    var map = META[kind] || {};
    if (kind === 'sub') {
      for (var t in map) { if (map[t] && map[t][val]) return map[t][val]; }
      return val;
    }
    return map[val] || val;
  }

  function applyLang(lang, persist) {
    var en = lang === 'en';
    root.lang = en ? 'en' : 'zh-CN';

    $$('[data-i18n]').forEach(function (el) {
      if (!el.dataset.zh) el.dataset.zh = el.textContent;
      var key = el.getAttribute('data-i18n');
      el.textContent = en && EN[key] ? EN[key] : el.dataset.zh;
    });
    $$('[data-i18n-ph]').forEach(function (el) {
      if (!el.dataset.zhPh) el.dataset.zhPh = el.getAttribute('placeholder') || '';
      el.setAttribute('placeholder', en && EN[el.dataset.i18nPh] ? EN[el.dataset.i18nPh] : el.dataset.zhPh);
    });
    $$('[data-cat]').forEach(function (el) {
      if (!el.dataset.zhCat) el.dataset.zhCat = el.textContent;
      el.textContent = en ? catLabel(el.dataset.cat, el.dataset.val) : el.dataset.zhCat;
    });

    /* og:locale 跟随界面语言 */
    var ogLoc = $('meta[property="og:locale"]');
    if (ogLoc) ogLoc.setAttribute('content', en ? 'en_US' : 'zh_CN');

    var langBtn = $('#langBtn');
    if (langBtn) {
      langBtn.textContent = en ? '中文' : 'EN';
      langBtn.setAttribute('aria-label', en ? 'Switch to Chinese' : '切换界面语言 / Switch language');
    }
    if (persist) {
      try { localStorage.setItem('lang', en ? 'en' : 'zh'); } catch (e) {}
      syncUrl('lang', en ? 'en' : 'zh');
      renderSubChips();
    }
  }

  var langBtn = $('#langBtn');
  if (langBtn) {
    langBtn.addEventListener('click', function () {
      applyLang(root.lang === 'en' ? 'zh' : 'en', true);
    });
  }

  /* URL 参数与 localStorage 同步，便于分享当前视图 */
  function syncUrl(key, value) {
    if (!history.replaceState) return;
    try {
      var u = new URL(location.href);
      if (value === 'zh' || value === 'dark') u.searchParams.delete(key);
      else u.searchParams.set(key, value);
      history.replaceState(null, '', u.toString());
    } catch (e) {}
  }

  /* ---------------- 详情页：返回目录保留来源筛选 ---------------- */
  (function initEntryBack() {
    var back = $('#backIndex');
    if (!back) return;
    var u = new URLSearchParams(location.search);
    var from = u.get('from'); // 编码进来的内层查询串（q/type/sub/…）
    if (from) {
      back.href = BASE + '/?' + from;
    } else {
      back.href = BASE + '/';
    }
  })();

  /* ================= 目录页：筛选 / 搜索 / 渐进加载 / 对比 ================= */
  var grid = $('#grid');
  if (!grid) { initThemeAndLang(); return; }

  var PAGE = 100; // 每屏增量渲染条数
  var records = []; // { data, el|null }
  var SUBMAP = {};
  var sm = $('#submap');
  if (sm) { try { SUBMAP = JSON.parse(sm.textContent || '{}'); } catch (e) {} }

  var state = { type: 'all', sub: 'all', scene: 'all', quality: {}, q: '', sort: 'stars', excludeHist: false };
  var visibleCount = PAGE;
  var ALL_LOADED = false;

  /* 别名 / 同义词字典：组内任一命中即视为同义；词序无关、空格分隔多词为 OR。 */
  var SYNONYMS = [
    ['工作流', 'workflow'],
    ['聊天机器人', 'chatbot', 'conversational', '聊天', '对话', '助手', '助理', '机器人', 'chat', 'assistant'],
    ['视频生成', '生成视频', 'text-to-video', 't2v', 'video', '视频'],
    ['检索增强', 'rag', 'retrieval', '检索', '知识'],
    ['语音', 'tts', 'speech', 'voice', '音频', '语音合成'],
    ['编码', 'coding agent', 'code agent', 'coding', '编码 agent', '编程'],
    ['多智能体', 'multi-agent', 'multiagent', 'multi agent', '多 agent'],
    ['记忆', 'memory', '记忆型']
  ];

  var HOTWORDS = [
    { v: '工作流', zh: '工作流', en: 'workflow' },
    { v: 'RAG', zh: 'RAG', en: 'RAG' },
    { v: '视频生成', zh: '视频生成', en: 'text-to-video' },
    { v: '聊天机器人', zh: '聊天机器人', en: 'chatbot' },
    { v: '多智能体', zh: '多智能体', en: 'multi-agent' }
  ];

  function parseJson(s, fb) { try { return JSON.parse(s || fb); } catch (e) { return JSON.parse(fb); } }

  function recordFromDataset(c) {
    return {
      id: c.dataset.id,
      types: parseJson(c.dataset.types, '[]'),
      subs: parseJson(c.dataset.subs, '[]'),
      scenes: parseJson(c.dataset.scenes, '[]'),
      fresh: c.dataset.fresh === '1',
      stars: +c.dataset.stars || 0,
      d7: c.dataset.d7 === '' ? null : +c.dataset.d7 || 0,
      trend: c.dataset.trend === '1',
      updated: c.dataset.updated || '',
      name: c.dataset.name || '',
      zh: c.dataset.zh || '',
      summary: '',
      text: (c.dataset.s || ''),
      hist: c.dataset.hist === '1',
      host: c.dataset.host || '',
      hostLabel: c.dataset.hostLabel || '',
      doclang: c.dataset.doclang || '',
      lic: c.dataset.lic || '—',
      scene: c.dataset.scene || '',
      source: c.dataset.source || '',
      notes: c.dataset.notes || '',
      logo: c.dataset.logo || '',
      hasLogo: c.dataset.hasLogo === '1',
      repo: c.dataset.repo || '',
      repoUrl: c.dataset.repoUrl || '',
      sub: c.dataset.sub || '',
      type: c.dataset.type || '',
      tags: [],
      metricIcon: c.dataset.metricIcon || '',
      metricValue: c.dataset.metricValue === '' ? null : c.dataset.metricValue,
      metricLabel: c.dataset.metricLabel || ''
    };
  }

  /* 首屏 SSR 卡片进入记录列表 */
  $$('.card', grid).forEach(function (c) {
    records.push({ data: recordFromDataset(c), el: c });
  });
  var byId = {};
  records.forEach(function (r) { byId[r.data.id] = r; });

  /* 用 entries-lite.json 补齐全量索引；筛选 / 计数 / 排序始终基于全量数据。 */
  /* host 代码 → 部署形态标签（与 taxonomy.HOST_LABEL 对齐；英文由 i18n-tax 映射） */
  var HOST_ZH = { yes: '可自托管', partial: '部分自托管', no: '仅云端' };

  function fetchedRecord(x) {
    var tags = x.tags || [];
    var blob = [x.name, x.zh, x.summary, x.notes, x.type, x.sub, x.scene, x.repo, tags.join(' ')]
      .join(' ').toLowerCase().replace(/"/g, ' ');
    var hist = x.hist_ref === true || (x.age != null && x.age > 365);
    var repo = x.repo || '';
    return {
      id: x.id,
      types: x.types || [],
      subs: x.subs || [],
      scenes: x.scenes || [],
      fresh: !!x.fresh,
      stars: x.stars || 0,
      d7: x.d7 == null ? null : x.d7,
      trend: !!x.trend,
      updated: x.updated || '',
      name: (x.name || '').toLowerCase(),
      zh: x.zh || '',
      summary: x.summary || '',
      text: blob,
      hist: hist,
      host: x.host || '',
      hostLabel: HOST_ZH[x.host] || '—',
      doclang: x.doclang || '',
      lic: x.lic_norm || x.license_label || '—',
      scene: x.scene || '',
      source: x.source || '',
      notes: x.notes || '',
      logo: x.logo || '',
      hasLogo: !!x.has_logo,
      repo: repo,
      repoUrl: repo ? 'https://github.com/' + repo : '',
      sub: x.sub || '',
      type: x.type || '',
      tags: tags,
      metricIcon: x.metric_icon || '★',
      metricValue: x.metric_value == null ? (x.stars == null ? null : x.stars) : x.metric_value,
      metricLabel: x.metric_label || 'stars'
    };
  }

  function loadAll() {
    if (ALL_LOADED) return Promise.resolve();
    /* 渐进加载：拉取精简全量索引 entries-lite.json（筛选 / 排序 / 计数基于全量）。 */
    return fetch(BASE + '/data/entries-lite.json')
      .then(function (r) { if (!r.ok) throw new Error('entries-lite.json ' + r.status); return r.json(); })
      .then(function (payload) {
        (payload.entries || []).forEach(function (x) {
          var rec = fetchedRecord(x);
          if (byId[x.id]) {
            /* SSR 已渲染的卡片：用全量索引补齐对比 / 指标等字段，保留已有 DOM */
            Object.assign(byId[x.id].data, rec);
          } else {
            var recWrap = { data: rec, el: null };
            records.push(recWrap); byId[x.id] = recWrap;
          }
        });
        ALL_LOADED = true;
      })
      .catch(function () { ALL_LOADED = true; }); // 离线 / 接口失败时退回已 SSR 的子集
  }

  function readUrl() {
    var u = new URLSearchParams(location.search);
    state.type = u.get('type') || 'all';
    state.sub = u.get('sub') || 'all';
    state.scene = u.get('scene') || 'all';
    state.q = u.get('q') || '';
    state.sort = u.get('sort') || 'stars';
    state.excludeHist = u.get('excludehist') === '1';
    (u.get('quality') || '').split(',').forEach(function (k) { if (k) state.quality[k] = true; });
    return u;
  }

  /* 收集非默认筛选参数，作为条目链接里的来源串（from）。 */
  function sourceQuery() {
    var p = new URLSearchParams();
    if (state.q) p.set('q', state.q);
    if (state.type !== 'all') p.set('type', state.type);
    if (state.sub !== 'all') p.set('sub', state.sub);
    if (state.scene !== 'all') p.set('scene', state.scene);
    var qs = Object.keys(state.quality).filter(function (k) { return state.quality[k]; }).join(',');
    if (qs) p.set('quality', qs);
    if (state.sort !== 'stars') p.set('sort', state.sort);
    if (state.excludeHist) p.set('excludehist', '1');
    var lang = root.lang === 'en' ? 'en' : 'zh';
    if (lang === 'en') p.set('lang', 'en');
    var theme = root.getAttribute('data-theme');
    if (theme === 'light') p.set('theme', 'light');
    return p.toString();
  }

  function writeUrl() {
    if (!history.replaceState) return;
    try {
      var u = new URL(location.href);
      var set = function (k, v, def) { if (!v || v === def) u.searchParams.delete(k); else u.searchParams.set(k, v); };
      set('type', state.type, 'all');
      set('sub', state.sub, 'all');
      set('scene', state.scene, 'all');
      set('q', state.q, '');
      set('sort', state.sort, 'stars');
      set('excludehist', state.excludeHist ? '1' : '', '');
      var q = Object.keys(state.quality).filter(function (k) { return state.quality[k]; }).join(',');
      set('quality', q, '');
      history.replaceState(null, '', u.toString());
    } catch (e) {}
  }

  /* ---- 搜索：同义词展开 + 多词 OR + 命中计数打分 ---- */
  function expandToken(tok) {
    for (var i = 0; i < SYNONYMS.length; i++) {
      if (SYNONYMS[i].indexOf(tok) > -1) return SYNONYMS[i];
    }
    return [tok];
  }

  function searchScore(rec, tokens) {
    if (!tokens.length) return 0;
    var hitTokens = 0, synHits = 0;
    var matchedSyns = [];
    tokens.forEach(function (tok) {
      var syns = expandToken(tok);
      var hit = false;
      syns.forEach(function (s) {
        if (s && (rec.text || '').indexOf(s) > -1) { hit = true; synHits++; matchedSyns.push(s); }
      });
      if (hit) hitTokens++;
    });
    return { score: hitTokens * 10 + synHits, hitTokens: hitTokens, syns: matchedSyns };
  }

  function matchesData(d) {
    var T = d.types || [], S = d.subs || [], C = d.scenes || [];
    if (state.type !== 'all' && T.indexOf(state.type) === -1) return false;
    if (state.sub !== 'all' && !S.some(function (p) { return p.sub === state.sub; })) return false;
    if (state.scene !== 'all' && C.indexOf(state.scene) === -1) return false;
    if (state.quality.fresh && !d.fresh) return false;
    if (state.quality.hot && d.stars < 10000) return false;
    if (state.quality.trend && !d.trend) return false;
    if (state.excludeHist && d.hist) return false;
    if (state.q) {
      var tokens = state.q.trim().toLowerCase().split(/\s+/).filter(Boolean);
      if (searchScore(d, tokens).hitTokens === 0) return false;
    }
    return true;
  }

  function facetCount(kind, value) {
    var saved = { type: state.type, sub: state.sub, scene: state.scene };
    if (kind === 'type') state.type = 'all';
    if (kind === 'sub') state.sub = 'all';
    if (kind === 'scene') state.scene = 'all';
    var ok = records.filter(function (r) { return matchesData(r.data); }).filter(function (r) {
      var T = r.data.types || [], S = r.data.subs || [], C = r.data.scenes || [];
      if (kind === 'type') return T.indexOf(value) > -1;
      if (kind === 'sub') return S.some(function (p) { return p.sub === value; });
      return C.indexOf(value) > -1;
    }).length;
    state.type = saved.type; state.sub = saved.sub; state.scene = saved.scene;
    return ok;
  }

  /* ---- 客户端卡片构建（与 SSR 模板同构；文本一律走 textContent，防 XSS） ---- */
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  function ghSvg() {
    var s = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    s.setAttribute('viewBox', '0 0 16 16'); s.setAttribute('width', '16'); s.setAttribute('height', '16');
    s.setAttribute('fill', 'currentColor'); s.setAttribute('aria-hidden', 'true');
    var p = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    p.setAttribute('d', 'M8 0C3.58 0 0 3.58 0 8a8 8 0 0 0 5.47 7.59c.4.07.55-.17.55-.38l-.01-1.49c-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.4 7.4 0 0 1 3.99 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48l-.01 2.2c0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z');
    s.appendChild(p); return s;
  }

  function buildCard(rec) {
    var d = rec.data;
    var wrap = el('div', 'card-wrap');
    wrap.dataset.id = d.id;
    var a = el('a', 'card');
    a.href = BASE + '/entry/' + d.id + '/';
    a.dataset.id = d.id;
    a.dataset.types = JSON.stringify(d.types);
    a.dataset.subs = JSON.stringify(d.subs);
    a.dataset.scenes = JSON.stringify(d.scenes);
    a.dataset.fresh = d.fresh ? '1' : '0';
    a.dataset.stars = d.stars;
    a.dataset.updated = d.updated || '';
    a.dataset.d7 = d.d7 == null ? '' : d.d7;
    a.dataset.trend = d.trend ? '1' : '0';
    a.dataset.name = d.name;
    a.dataset.s = d.text;
    a.dataset.hist = d.hist ? '1' : '0';
    a.dataset.host = d.host; a.dataset.hostLabel = d.hostLabel; a.dataset.doclang = d.doclang;
    a.dataset.lic = d.lic; a.dataset.scene = d.scene; a.dataset.source = d.source;
    a.dataset.zh = d.zh; a.dataset.notes = d.notes;
    a.dataset.logo = d.logo; a.dataset.hasLogo = d.hasLogo ? '1' : '0';
    a.dataset.repo = d.repo; a.dataset.repoUrl = d.repoUrl;
    a.dataset.sub = d.sub; a.dataset.type = d.type;
    a.dataset.metricIcon = d.metricIcon;
    a.dataset.metricValue = d.metricValue == null ? '' : d.metricValue;
    a.dataset.metricLabel = d.metricLabel;

    var top = el('div', 'card-top');
    if (d.hasLogo) {
      var img = document.createElement('img');
      img.className = 'logo-img'; img.src = BASE + '/' + d.logo; img.alt = '';
      img.width = 30; img.height = 30; img.loading = 'lazy'; img.decoding = 'async';
      top.appendChild(img);
    } else {
      var gh = el('span', 'logo-gh'); gh.appendChild(ghSvg()); top.appendChild(gh);
    }
    var ct = el('span', 'ctype');
    var ctSpan = el('span', null, d.type); ctSpan.dataset.cat = 'type'; ctSpan.dataset.val = d.type;
    ct.appendChild(ctSpan); top.appendChild(ct);
    var cs = el('span', 'cscene', d.scene); cs.dataset.cat = 'scene'; cs.dataset.val = d.scene;
    top.appendChild(cs);
    a.appendChild(top);

    var h3 = el('h3'); h3.appendChild(document.createTextNode(d.name));
    if (d.zh) { var sml = el('small', null, d.zh); h3.appendChild(sml); }
    a.appendChild(h3);

    a.appendChild(el('p', 'summary', d.summary || ''));

    var tags = el('div', 'tags');
    if (d.sub && (d.tags || []).indexOf(d.sub) === -1) {
      var st = el('span', 'tag sub', d.sub); st.dataset.cat = 'sub'; st.dataset.val = d.sub;
      tags.appendChild(st);
    }
    (d.tags || []).forEach(function (t) { tags.appendChild(el('span', 'tag', t)); });
    a.appendChild(tags);

    var foot = el('div', 'card-foot');
    var metric = el('span', 'metric');
    metric.title = d.metricLabel === 'likes' ? 'Hugging Face 点赞' : 'GitHub Star';
    metric.appendChild(el('span', 'metric-ico', d.metricIcon));
    metric.appendChild(el('span', 'metric-num', d.metricValue == null ? '—' : String(d.metricValue)));
    metric.appendChild(el('span', 'metric-kind', d.metricLabel));
    foot.appendChild(metric);
    if (d.d7 != null) {
      var g = el('span', 'growth' + (d.d7 > 0 ? ' up' : ''), (d.d7 > 0 ? '+' : '') + d.d7 + '/7d');
      foot.appendChild(g);
    }
    foot.appendChild(el('span', 'date', d.updated ? d.updated.slice(0, 10) : '—'));
    foot.appendChild(el('span', 'lic', d.lic || '—'));
    if (d.hist) foot.appendChild(el('span', 'hist-badge', '历史参考'));
    a.appendChild(foot);

    var toggle = el('button', 'cmp-toggle', '＋');
    toggle.type = 'button'; toggle.dataset.cmp = d.id;
    toggle.setAttribute('aria-pressed', 'false');
    toggle.setAttribute('aria-label', '加入对比：' + d.name);
    wrap.appendChild(a); wrap.appendChild(toggle);
    return wrap;
  }

  function ensureEl(rec) {
    if (!rec.el) {
      var wrap = buildCard(rec);
      rec.el = wrap.querySelector('.card');
      rec.wrap = wrap;
    }
    if (!rec.wrap) rec.wrap = rec.el.closest('.card-wrap');
    return rec.wrap;
  }

  /* ---- 搜索高亮：只在已有文本节点上包 <mark>，不注入未转义 HTML ---- */
  function clearMarks(rootEl) {
    $$('mark', rootEl).forEach(function (m) {
      var parent = m.parentNode;
      while (m.firstChild) parent.insertBefore(m.firstChild, m);
      parent.removeChild(m);
      parent.normalize && parent.normalize();
    });
  }

  function highlightIn(elNode, terms) {
    if (!terms.length) return;
    var walker = document.createTreeWalker(elNode, NodeFilter.SHOW_TEXT, null);
    var nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (node) {
      var text = node.nodeValue;
      if (!text) return;
      var lower = text.toLowerCase();
      var hit = terms.filter(function (t) { return t && lower.indexOf(t) > -1; });
      if (!hit.length) return;
      var frag = document.createDocumentFragment();
      var i = 0;
      while (i < text.length) {
        var slice = text.slice(i);
        var best = null, bestIdx = -1;
        hit.forEach(function (t) {
          var idx = slice.toLowerCase().indexOf(t);
          if (idx > -1 && (bestIdx === -1 || idx < bestIdx)) { best = t; bestIdx = idx; }
        });
        if (best === null) { frag.appendChild(document.createTextNode(slice)); break; }
        if (bestIdx > 0) frag.appendChild(document.createTextNode(slice.slice(0, bestIdx)));
        var mark = el('mark', null, slice.slice(bestIdx, bestIdx + best.length));
        frag.appendChild(mark);
        i += bestIdx + best.length;
      }
      node.parentNode.replaceChild(frag, node);
    });
  }

  function highlightCard(rec, terms) {
    if (!rec.el) return;
    clearMarks(rec.el);
    ['.summary', 'h3', '.tags'].forEach(function (sel) {
      var box = $(sel, rec.el);
      if (box) highlightIn(box, terms);
    });
  }

  /* ---- 对比视图（localStorage，最多 3 条） ---- */
  var CMP_KEY = 'aa-compare';
  var cmpIds = [];
  try { cmpIds = JSON.parse(localStorage.getItem(CMP_KEY) || '[]'); } catch (e) { cmpIds = []; }
  if (!Array.isArray(cmpIds)) cmpIds = [];

  function persistCmp() { try { localStorage.setItem(CMP_KEY, JSON.stringify(cmpIds)); } catch (e) {} }

  function toggleCmp(id) {
    var i = cmpIds.indexOf(id);
    if (i > -1) { cmpIds.splice(i, 1); }
    else {
      if (cmpIds.length >= 3) return; // 最多 3 条
      cmpIds.push(id);
    }
    persistCmp(); syncCmpButtons(); renderCmp();
  }

  function syncCmpButtons() {
    $$('.cmp-toggle').forEach(function (b) {
      var on = cmpIds.indexOf(b.dataset.cmp) > -1;
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.textContent = on ? '✓' : '＋';
    });
  }

  var CMP_ZH = {
    'cmp.field.type': '类型 / 二级',
    'cmp.field.metric': '热度',
    'cmp.field.lic': '许可',
    'cmp.field.host': '部署形态',
    'cmp.field.doclang': '文档语言',
    'cmp.field.barrier': '上手门槛',
    'cmp.field.notes': '已知的坑',
    'cmp.field.repo': '仓库链接'
  };
  function cmpLabel(key) { return root.lang === 'en' ? EN[key] : CMP_ZH[key]; }

  function renderCmp() {
    var body = $('#cmpBody');
    var count = $('#cmpCount');
    var fabN = $('#cmpFabN');
    if (!body) return;
    body.innerHTML = '';
    var selected = cmpIds.map(function (id) { return byId[id]; }).filter(Boolean);
    if (count) count.textContent = selected.length + '/3';
    if (fabN) fabN.textContent = selected.length;
    if (!selected.length) {
      body.appendChild(el('p', 'empty', root.lang === 'en' ? EN['cmp.empty'] : '还没有勾选条目'));
      return;
    }

    var rows = [
      { key: 'type', label: 'cmp.field.type', get: function (d) { return (d.type || '—') + ' / ' + (d.sub || '—'); } },
      { key: 'metric', label: 'cmp.field.metric', get: function (d) {
        var v = d.metricValue == null ? '—' : String(d.metricValue);
        return d.metricIcon + ' ' + v + (d.metricLabel ? ' ' + d.metricLabel : '');
      } },
      { key: 'lic', label: 'cmp.field.lic', get: function (d) { return d.lic || '—'; } },
      { key: 'host', label: 'cmp.field.host', get: function (d) { return d.hostLabel || '—'; } },
      { key: 'doclang', label: 'cmp.field.doclang', get: function (d) { return d.doclang || '—'; } },
      { key: 'barrier', label: 'cmp.field.barrier', get: function () { return null; } }, // 暂无上手门槛字段，不编造
      { key: 'notes', label: 'cmp.field.notes', get: function (d) { return d.notes || null; } },
      { key: 'repo', label: 'cmp.field.repo', get: function (d) { return d.repoUrl; } }
    ];

    var table = el('div', 'cmp-table');
    var head = el('div', 'cmp-row cmp-head-row');
    head.appendChild(el('div', 'cmp-cell cmp-dim', ''));
    selected.forEach(function (r) {
      var cell = el('div', 'cmp-cell');
      var a = el('a', null, r.data.name);
      a.href = BASE + '/entry/' + r.data.id + '/';
      cell.appendChild(a);
      head.appendChild(cell);
    });
    table.appendChild(head);

    rows.forEach(function (row) {
      var tr = el('div', 'cmp-row');
      tr.appendChild(el('div', 'cmp-cell cmp-dim', cmpLabel(row.label)));
      selected.forEach(function (r) {
        var cell = el('div', 'cmp-cell');
        if (row.key === 'repo') {
          var link = el('a', null, r.data.repo || 'repo');
          link.href = r.data.repoUrl; link.target = '_blank'; link.rel = 'noopener';
          cell.appendChild(link);
        } else {
          var val = row.get(r.data);
          cell.textContent = val == null || val === '' ? '—' : val;
        }
        tr.appendChild(cell);
      });
      table.appendChild(tr);
    });

    body.appendChild(table);
  }

  /* ---- 渲染 ---- */
  function currentTokens() {
    return state.q.trim().toLowerCase().split(/\s+/).filter(Boolean);
  }

  function sortedMatched() {
    var tokens = currentTokens();
    var arr = records.filter(function (r) { return matchesData(r.data); }).map(function (rec) {
      var s = tokens.length ? searchScore(rec.data, tokens) : { score: 0 };
      return { rec: rec, score: s.score };
    });
    if (state.q) {
      arr.sort(function (a, b) { return b.score - a.score || b.rec.data.stars - a.rec.data.stars; });
    } else {
      arr.sort(function (a, b) {
        var x = a.rec.data, y = b.rec.data;
        if (state.sort === 'name') return x.name.localeCompare(y.name);
        if (state.sort === 'updated') return (y.updated || '').localeCompare(x.updated || '');
        if (state.sort === 'growth') return (y.d7 || 0) - (x.d7 || 0) || y.stars - x.stars;
        return y.stars - x.stars || x.name.localeCompare(y.name);
      });
    }
    return arr;
  }

  function update() {
    var arr = sortedMatched();
    var shown = 0;
    var frag = document.createDocumentFragment();

    arr.forEach(function (item, i) {
      var rec = item.rec;
      var visible = i < visibleCount;
      if (visible) {
        var wrap = ensureEl(rec);
        frag.appendChild(wrap);
        rec.el.hidden = false;
        shown++;
        highlightCard(rec, collectTerms(rec.data, currentTokens()));
      } else if (rec.el) {
        rec.el.hidden = true;
      }
    });
    grid.appendChild(frag);

    var mc = $('#matchCount');
    if (mc) mc.textContent = arr.length;
    var empty = $('#empty');
    if (empty) empty.hidden = arr.length !== 0;

    var lm = $('#loadmore');
    var hint = $('#loadmoreHint');
    if (lm) lm.hidden = !(arr.length > visibleCount);
    if (hint) hint.textContent = shown + ' / ' + arr.length;

    /* 计数与筛选态同步 */
    $$('#typechips .chip').forEach(function (b) {
      var v = b.dataset.type;
      b.classList.toggle('on', state.type === v);
      b.setAttribute('aria-pressed', state.type === v ? 'true' : 'false');
      if (v !== 'all') {
        var n = facetCount('type', v);
        var em = b.querySelector('em');
        if (em) em.textContent = n;
        b.classList.toggle('zero', n === 0);
      }
    });
    $$('#scenechips .chip').forEach(function (b) {
      var v = b.dataset.scene;
      b.classList.toggle('on', state.scene === v);
      b.setAttribute('aria-pressed', state.scene === v ? 'true' : 'false');
      if (v !== 'all') {
        var n = facetCount('scene', v);
        var em = b.querySelector('em');
        if (em) em.textContent = n;
        b.classList.toggle('zero', n === 0);
      }
    });
    $$('[data-quality]').forEach(function (b) {
      var on = !!state.quality[b.dataset.quality];
      b.classList.toggle('on', on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    var exH = $('[data-exclude-hist]');
    if (exH) {
      exH.classList.toggle('on', state.excludeHist);
      exH.setAttribute('aria-pressed', state.excludeHist ? 'true' : 'false');
    }
    $$('.side-item').forEach(function (s) {
      if (s.dataset.type) {
        var on = state.type === s.dataset.type;
        s.classList.toggle('on', on); s.setAttribute('aria-pressed', on ? 'true' : 'false');
      }
      if (s.dataset.scene) {
        var on2 = state.scene === s.dataset.scene;
        s.classList.toggle('on', on2); s.setAttribute('aria-pressed', on2 ? 'true' : 'false');
      }
    });
    var fc = $('#filterCount');
    if (fc) {
      var n = (state.type !== 'all' ? 1 : 0) + (state.sub !== 'all' ? 1 : 0) +
        (state.scene !== 'all' ? 1 : 0) + Object.keys(state.quality).filter(function (k) { return state.quality[k]; }).length +
        (state.excludeHist ? 1 : 0);
      fc.textContent = n;
    }

    /* 条目链接回带来源筛选串 */
    var from = sourceQuery();
    $$('.card', grid).forEach(function (c) {
      var id = c.dataset.id;
      c.href = BASE + '/entry/' + id + '/' + (from ? '?from=' + encodeURIComponent(from) : '');
    });

    renderHotwords();
    writeUrl();
  }

  function collectTerms(rec, tokens) {
    if (!tokens.length) return [];
    var terms = [];
    tokens.forEach(function (tok) {
      expandToken(tok).forEach(function (s) {
        if (s && (rec.text || '').indexOf(s) > -1 && terms.indexOf(s) === -1) terms.push(s);
      });
    });
    return terms;
  }

  function renderHotwords() {
    var box = $('#hotwords');
    if (!box) return;
    box.innerHTML = '';
    var en = root.lang === 'en';
    HOTWORDS.forEach(function (h) {
      var b = el('button', 'chip hotword', en ? h.en : h.v);
      b.type = 'button';
      b.addEventListener('click', function () {
        state.q = h.v;
        var q = $('#q'); if (q) q.value = h.v;
        visibleCount = PAGE;
        update();
      });
      box.appendChild(b);
    });
  }

  function renderSubChips() {
    var box = $('#subchips');
    if (!box) return;
    box.innerHTML = '';
    var filters = $('#filters');
    if (state.type === 'all') {
      if (filters) filters.classList.add('no-sub');
      var tip = el('span', 'subtip', EN['idx.picksub']);
      tip.dataset.i18n = 'idx.picksub'; tip.dataset.zh = '先选一个类型，再看它的二级分类';
      box.appendChild(tip);
      return;
    }
    if (filters) filters.classList.remove('no-sub');
    var subs = SUBMAP[state.type] || [];
    var all = el('button', 'chip' + (state.sub === 'all' ? ' on' : ''));
    all.type = 'button'; all.dataset.sub = 'all';
    all.setAttribute('aria-pressed', state.sub === 'all' ? 'true' : 'false');
    all.innerHTML = '<span>' + (root.lang === 'en' ? 'All' : '全部') + '</span><em>' +
      records.filter(function (r) { return (r.data.types || []).indexOf(state.type) > -1; }).length + '</em>';
    all.addEventListener('click', function () { state.sub = 'all'; renderSubChips(); update(); });
    box.appendChild(all);

    subs.forEach(function (item) {
      var n = facetCount('sub', item.s);
      var b = el('button', 'chip' + (state.sub === item.s ? ' on' : '') + (n === 0 ? ' zero' : ''));
      b.type = 'button'; b.dataset.sub = item.s;
      b.setAttribute('aria-pressed', state.sub === item.s ? 'true' : 'false');
      b.innerHTML = '<span>' + catLabel('sub', item.s) + '</span><em>' + n + '</em>';
      b.addEventListener('click', function () { state.sub = item.s; renderSubChips(); update(); });
      box.appendChild(b);
    });
  }

  /* ---- 交互绑定 ---- */
  $$('#typechips .chip').forEach(function (b) {
    b.addEventListener('click', function () {
      state.type = b.dataset.type;
      if (state.type === 'all') state.sub = 'all';
      visibleCount = PAGE; renderSubChips(); update();
    });
  });
  $$('#scenechips .chip').forEach(function (b) {
    b.addEventListener('click', function () { state.scene = b.dataset.scene; visibleCount = PAGE; update(); });
  });
  $$('[data-quality]').forEach(function (b) {
    b.addEventListener('click', function () {
      var k = b.dataset.quality;
      state.quality[k] = !state.quality[k];
      visibleCount = PAGE; update();
    });
  });
  var exH = $('[data-exclude-hist]');
  if (exH) exH.addEventListener('click', function () {
    state.excludeHist = !state.excludeHist;
    visibleCount = PAGE; update();
  });
  $$('.side-item').forEach(function (s) {
    if (s.dataset.type) s.addEventListener('click', function () {
      state.type = s.dataset.type;
      if (state.type === 'all') state.sub = 'all';
      visibleCount = PAGE; renderSubChips(); update();
    });
    if (s.dataset.scene) s.addEventListener('click', function () {
      state.scene = s.dataset.scene; visibleCount = PAGE; update();
    });
  });
  $$('.side-tab').forEach(function (t) {
    t.addEventListener('click', function () {
      $$('.side-tab').forEach(function (x) { x.classList.remove('on'); });
      t.classList.add('on');
      var type = t.dataset.tab === 'type';
      $('#side-type').hidden = !type;
      $('#side-scene').hidden = type;
    });
  });

  var clearBtn = $('#clearFilters');
  if (clearBtn) clearBtn.addEventListener('click', clearAll);
  var emptyClear = $('#emptyClear');
  if (emptyClear) emptyClear.addEventListener('click', clearAll);

  function clearAll() {
    state.type = 'all'; state.sub = 'all'; state.scene = 'all'; state.quality = {};
    state.q = ''; state.excludeHist = false;
    var q = $('#q'); if (q) q.value = '';
    visibleCount = PAGE; renderSubChips(); update();
  }

  var sortSel = $('#sort');
  if (sortSel) sortSel.addEventListener('change', function () { state.sort = sortSel.value; visibleCount = PAGE; update(); });
  var q = $('#q');
  if (q) q.addEventListener('input', function () {
    state.q = q.value.trim().toLowerCase();
    visibleCount = PAGE; update();
  });
  var ft = $('#filterToggle');
  if (ft) ft.addEventListener('click', function () {
    var f = $('#filters');
    var open = f.classList.toggle('open');
    ft.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  var moreBtn = $('#loadMoreBtn');
  if (moreBtn) moreBtn.addEventListener('click', function () {
    visibleCount += PAGE;
    update();
  });

  /* 对比按钮委托（含 SSR 与后续渲染的卡片） */
  grid.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('.cmp-toggle');
    if (t) { e.preventDefault(); toggleCmp(t.dataset.cmp); }
  });
  var cmpClose = $('#cmpClose');
  if (cmpClose) cmpClose.addEventListener('click', function () { $('#cmpDrawer').hidden = true; });
  var cmpOpen = $('#cmpOpen');
  if (cmpOpen) cmpOpen.addEventListener('click', function () {
    var d = $('#cmpDrawer');
    if (d) d.hidden = !d.hidden;
  });

  /* 初始化：URL 优先，其次 localStorage，最后默认 */
  var url = readUrl();
  applyTheme(url.get('theme') || root.getAttribute('data-theme') || 'dark', false);
  applyLang(url.get('lang') || (root.lang === 'en' ? 'en' : 'zh'), false);
  if (q) q.value = state.q;
  if (sortSel) sortSel.value = state.sort;
  $$('[data-quality]').forEach(function (b) { b.classList.toggle('on', !!state.quality[b.dataset.quality]); });
  renderSubChips();

  loadAll().then(function () {
    visibleCount = PAGE;
    update();
    syncCmpButtons();
    renderCmp();
  });
  update(); // 先用 SSR 子集出首屏，全量索引到齐后再校正

  /* ---------------- 全局：快捷键 / 回到顶部 ---------------- */
  document.addEventListener('keydown', function (e) {
    var tag = (e.target.tagName || '').toLowerCase();
    if (e.key === '/' && tag !== 'input' && tag !== 'textarea' && tag !== 'select') {
      var inp = $('#q'); if (inp) { e.preventDefault(); inp.focus(); }
    }
    if (e.key === 'Escape') {
      var inp = $('#q');
      if (inp && document.activeElement === inp) { inp.value = ''; inp.dispatchEvent(new Event('input')); inp.blur(); }
    }
  });

  var toTop = $('#toTop');
  if (toTop) {
    toTop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
    window.addEventListener('scroll', function () {
      toTop.classList.toggle('on', window.scrollY > 600);
    }, { passive: true });
  }

  function initThemeAndLang() {
    var u = new URLSearchParams(location.search);
    applyTheme(u.get('theme') || root.getAttribute('data-theme') || 'dark', false);
    applyLang(u.get('lang') || (root.lang === 'en' ? 'en' : 'zh'), false);
  }

  /* 非目录页：只初始化主题与语言 */
  if (!grid) initThemeAndLang();
})();
