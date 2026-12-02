/* awesome-ai · 全站交互
   静态渲染 + 客户端筛选；中英切换、深浅主题；无框架、无外部依赖。 */
(function () {
  'use strict';

  var root = document.documentElement;
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };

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
    'foot.license': 'Content CC0-1.0 / code MIT',
    'foot.warn': 'Stars are not usability — check last commit and known pitfalls',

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
    'idx.picksub': 'Pick a type to see its sub-categories',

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

  /* ---------------- 目录筛选 ---------------- */
  var grid = $('#grid');
  if (!grid) { initThemeAndLang(); return; }

  var cards = $$('.card', grid).map(function (c) {
    var parse = function (s, fb) { try { return JSON.parse(s || fb); } catch (e) { return JSON.parse(fb); } };
    return {
      el: c,
      types: parse(c.dataset.types, '[]'),
      subs: parse(c.dataset.subs, '[]'),
      scenes: parse(c.dataset.scenes, '[]'),
      fresh: c.dataset.fresh === '1',
      stars: +c.dataset.stars || 0,
      d7: +c.dataset.d7 || 0,
      trend: c.dataset.trend === '1',
      updated: c.dataset.updated || '',
      name: c.dataset.name || '',
      text: (c.dataset.s || '')
    };
  });

  var SUBMAP = {};
  var sm = $('#submap');
  if (sm) { try { SUBMAP = JSON.parse(sm.textContent || '{}'); } catch (e) {} }

  var state = { type: 'all', sub: 'all', scene: 'all', quality: {}, q: '', sort: 'stars' };

  function readUrl() {
    var u = new URLSearchParams(location.search);
    state.type = u.get('type') || 'all';
    state.sub = u.get('sub') || 'all';
    state.scene = u.get('scene') || 'all';
    state.q = u.get('q') || '';
    state.sort = u.get('sort') || 'stars';
    (u.get('quality') || '').split(',').forEach(function (k) { if (k) state.quality[k] = true; });
    return u;
  }

  function writeUrl() {
    if (!history.replaceState) return;
    var u = new URL(location.href);
    var set = function (k, v, def) { if (!v || v === def) u.searchParams.delete(k); else u.searchParams.set(k, v); };
    set('type', state.type, 'all');
    set('sub', state.sub, 'all');
    set('scene', state.scene, 'all');
    set('q', state.q, '');
    set('sort', state.sort, 'stars');
    var q = Object.keys(state.quality).filter(function (k) { return state.quality[k]; }).join(',');
    set('quality', q, '');
    try { history.replaceState(null, '', u.toString()); } catch (e) {}
  }

  function matches(c, skip) {
    if (state.type !== 'all' && c.types.indexOf(state.type) === -1) return false;
    if (state.sub !== 'all' && !c.subs.some(function (p) { return p.sub === state.sub; })) return false;
    if (state.scene !== 'all' && c.scenes.indexOf(state.scene) === -1) return false;
    if (state.quality.fresh && !c.fresh) return false;
    if (state.quality.hot && c.stars < 10000) return false;
    if (state.quality.trend && !c.trend) return false;
    if (state.q && c.text.indexOf(state.q) === -1) return false;
    return true;
  }

  function facetCount(kind, value) {
    return cards.filter(function (c) {
      var saved = { type: state.type, sub: state.sub, scene: state.scene };
      if (kind === 'type') state.type = 'all';
      if (kind === 'sub') state.sub = 'all';
      if (kind === 'scene') state.scene = 'all';
      var ok = matches(c);
      state.type = saved.type; state.sub = saved.sub; state.scene = saved.scene;
      if (!ok) return false;
      if (kind === 'type') return c.types.indexOf(value) > -1;
      if (kind === 'sub') return c.subs.some(function (p) { return p.sub === value; });
      return c.scenes.indexOf(value) > -1;
    }).length;
  }

  function renderSubChips() {
    var box = $('#subchips');
    if (!box) return;
    var filters = $('#filters');
    box.innerHTML = '';
    if (state.type === 'all') {
      if (filters) filters.classList.add('no-sub');
      var tip = document.createElement('span');
      tip.className = 'subtip';
      tip.setAttribute('data-i18n', 'idx.picksub');
      tip.dataset.zh = '先选一个类型，再看它的二级分类';
      tip.textContent = root.lang === 'en' ? EN['idx.picksub'] : tip.dataset.zh;
      box.appendChild(tip);
      return;
    }
    if (filters) filters.classList.remove('no-sub');
    var subs = SUBMAP[state.type] || [];
    var all = document.createElement('button');
    all.type = 'button';
    all.className = 'chip' + (state.sub === 'all' ? ' on' : '');
    all.dataset.sub = 'all';
    all.innerHTML = '<span>' + (root.lang === 'en' ? 'All' : '全部') + '</span><em>' +
      cards.filter(function (c) { return c.types.indexOf(state.type) > -1; }).length + '</em>';
    all.addEventListener('click', function () { state.sub = 'all'; renderSubChips(); update(); });
    box.appendChild(all);

    subs.forEach(function (item) {
      var n = facetCount('sub', item.s);
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'chip' + (state.sub === item.s ? ' on' : '') + (n === 0 ? ' zero' : '');
      b.dataset.sub = item.s;
      b.innerHTML = '<span>' + catLabel('sub', item.s) + '</span><em>' + n + '</em>';
      b.addEventListener('click', function () { state.sub = item.s; renderSubChips(); update(); });
      box.appendChild(b);
    });
  }

  function update() {
    var shown = 0;
    cards.forEach(function (c) {
      var ok = matches(c);
      c.el.hidden = !ok;
      if (ok) shown++;
    });
    var mc = $('#matchCount');
    if (mc) mc.textContent = shown;
    var empty = $('#empty');
    if (empty) empty.hidden = shown !== 0;

    $$('#typechips .chip').forEach(function (b) {
      var v = b.dataset.type;
      b.classList.toggle('on', state.type === v);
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
      if (v !== 'all') {
        var n = facetCount('scene', v);
        var em = b.querySelector('em');
        if (em) em.textContent = n;
        b.classList.toggle('zero', n === 0);
      }
    });
    $$('[data-quality]').forEach(function (b) {
      b.classList.toggle('on', !!state.quality[b.dataset.quality]);
    });
    $$('.side-item').forEach(function (s) {
      if (s.dataset.type) s.classList.toggle('on', state.type === s.dataset.type);
      if (s.dataset.scene) s.classList.toggle('on', state.scene === s.dataset.scene);
    });
    var fc = $('#filterCount');
    if (fc) {
      var n = (state.type !== 'all' ? 1 : 0) + (state.sub !== 'all' ? 1 : 0) +
        (state.scene !== 'all' ? 1 : 0) + Object.keys(state.quality).filter(function (k) { return state.quality[k]; }).length;
      fc.textContent = n;
    }
    sortCards();
    writeUrl();
  }

  function sortCards() {
    var arr = cards.slice();
    if (state.sort === 'name') arr.sort(function (a, b) { return a.name.localeCompare(b.name); });
    else if (state.sort === 'updated') arr.sort(function (a, b) { return (b.updated || '').localeCompare(a.updated || ''); });
    else if (state.sort === 'growth') arr.sort(function (a, b) { return b.d7 - a.d7 || b.stars - a.stars; });
    else arr.sort(function (a, b) { return b.stars - a.stars || a.name.localeCompare(b.name); });
    var frag = document.createDocumentFragment();
    arr.forEach(function (c) { frag.appendChild(c.el); });
    grid.appendChild(frag);
  }

  /* 交互绑定 */
  $$('#typechips .chip').forEach(function (b) {
    b.addEventListener('click', function () {
      state.type = b.dataset.type;
      if (state.type === 'all') state.sub = 'all';
      renderSubChips(); update();
    });
  });
  $$('#scenechips .chip').forEach(function (b) {
    b.addEventListener('click', function () { state.scene = b.dataset.scene; update(); });
  });
  $$('[data-quality]').forEach(function (b) {
    b.addEventListener('click', function () {
      var k = b.dataset.quality;
      state.quality[k] = !state.quality[k];
      update();
    });
  });
  $$('.side-item').forEach(function (s) {
    if (s.dataset.type) s.addEventListener('click', function () {
      state.type = s.dataset.type;
      if (state.type === 'all') state.sub = 'all';
      renderSubChips(); update();
    });
    if (s.dataset.scene) s.addEventListener('click', function () { state.scene = s.dataset.scene; update(); });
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
  if (clearBtn) clearBtn.addEventListener('click', function () {
    state.type = 'all'; state.sub = 'all'; state.scene = 'all'; state.quality = {}; state.q = '';
    var q = $('#q'); if (q) q.value = '';
    renderSubChips(); update();
  });
  var sortSel = $('#sort');
  if (sortSel) sortSel.addEventListener('change', function () { state.sort = sortSel.value; update(); });
  var q = $('#q');
  if (q) q.addEventListener('input', function () {
    state.q = q.value.trim().toLowerCase();
    update();
  });
  var ft = $('#filterToggle');
  if (ft) ft.addEventListener('click', function () {
    var f = $('#filters');
    var open = f.classList.toggle('open');
    ft.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  /* 初始化：URL 优先，其次 localStorage，最后默认 */
  var url = readUrl();
  applyTheme(url.get('theme') || root.getAttribute('data-theme') || 'dark', false);
  applyLang(url.get('lang') || (root.lang === 'en' ? 'en' : 'zh'), false);
  if (q) q.value = state.q;
  if (sortSel) sortSel.value = state.sort;
  $$('[data-quality]').forEach(function (b) { b.classList.toggle('on', !!state.quality[b.dataset.quality]); });
  renderSubChips();
  update();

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
