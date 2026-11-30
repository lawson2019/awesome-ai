/* awesome-ai · 目录页交互
   静态渲染 + 客户端筛选：不依赖框架，首屏即可用。 */
(function () {
  'use strict';

  var meta = document.querySelector('meta[name="base"]');
  var BASE = meta ? meta.getAttribute('content') : '';
  var grid = document.getElementById('grid');
  var qInput = document.getElementById('q');
  var sortSel = document.getElementById('sort');
  var shownEl = document.getElementById('shown');
  var emptyEl = document.getElementById('empty');
  var isIndex = !!grid;

  if (!isIndex) {
    // 非目录页：搜索框回车跳回目录页
    if (qInput) {
      qInput.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' && qInput.value.trim()) {
          location.href = BASE + '/?q=' + encodeURIComponent(qInput.value.trim());
        }
      });
    }
    wireTop();
    return;
  }

  var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));
  var state = { q: '', scene: 'all', type: 'all', tier: 'all', host: 'all', active: 'all', lang: 'all', sort: 'rec' };

  var params = new URLSearchParams(location.search);
  ['q', 'scene', 'type', 'tier', 'host', 'active', 'lang', 'sort'].forEach(function (k) {
    if (params.get(k)) state[k] = params.get(k);
  });
  if (qInput) qInput.value = state.q;
  if (sortSel) sortSel.value = state.sort;

  function matches(card) {
    var d = card.dataset;
    if (state.type !== 'all' && d.type !== state.type) return false;
    if (state.scene !== 'all' && d.scene !== state.scene) return false;
    if (state.tier !== 'all' && d.tier !== state.tier) return false;
    if (state.host !== 'all' && d.host !== state.host) return false;
    if (state.lang !== 'all' && d.lang !== state.lang) return false;
    if (state.active !== 'all') {
      var age = parseInt(d.age, 10);
      if (state.active === '30' && age > 30) return false;
      if (state.active === '180' && age > 180) return false;
      if (state.active === 'stale' && age <= 365) return false;
    }
    if (state.q) {
      var q = state.q.toLowerCase();
      if ((d.s || '').indexOf(q) === -1) return false;
    }
    return true;
  }

  function sortCards(list) {
    var copy = list.slice();
    if (state.sort === 'stars') {
      copy.sort(function (a, b) { return (+b.dataset.stars) - (+a.dataset.stars); });
    } else if (state.sort === 'updated') {
      copy.sort(function (a, b) { return (b.dataset.updated || '').localeCompare(a.dataset.updated || ''); });
    } else if (state.sort === 'name') {
      copy.sort(function (a, b) { return (a.dataset.name || '').localeCompare(b.dataset.name || ''); });
    } else {
      copy.sort(function (a, b) { return (+a.dataset.rank) - (+b.dataset.rank); });
    }
    copy.forEach(function (c) { grid.appendChild(c); });
  }

  function render() {
    var visible = [];
    cards.forEach(function (c) {
      var ok = matches(c);
      c.classList.toggle('hidden', !ok);
      if (ok) visible.push(c);
    });
    sortCards(visible);
    if (shownEl) shownEl.textContent = visible.length;
    var fc = document.getElementById('fcount');
    if (fc) {
      var n = 0;
      ['scene', 'type', 'tier', 'host', 'active', 'lang'].forEach(function (k) {
        if (state[k] !== 'all') n++;
      });
      fc.textContent = n;
      fc.classList.toggle('on', n > 0);
    }
    if (emptyEl) emptyEl.classList.toggle('hidden', visible.length !== 0);
    var p = new URLSearchParams();
    if (state.q) p.set('q', state.q);
    ['scene', 'type', 'tier', 'host', 'active', 'lang'].forEach(function (k) {
      if (state[k] !== 'all') p.set(k, state[k]);
    });
    if (state.sort !== 'rec') p.set('sort', state.sort);
    var qs = p.toString();
    try { history.replaceState(null, '', qs ? '?' + qs : location.pathname); } catch (e) {}
  }

  function setChips(key) {
    document.querySelectorAll('.chips[data-key="' + key + '"] .chip').forEach(function (c) {
      c.classList.toggle('on', c.dataset.v === state[key]);
    });
  }

  function setSide() {
    document.querySelectorAll('.side-item').forEach(function (n) {
      if (n.dataset.scene !== undefined) n.classList.toggle('on', n.dataset.scene === state.scene);
      else if (n.dataset.type !== undefined) n.classList.toggle('on', n.dataset.type === state.type);
      else n.classList.remove('on');
    });
  }

  document.querySelectorAll('.chips').forEach(function (box) {
    var key = box.dataset.key;
    box.addEventListener('click', function (e) {
      var btn = e.target.closest('.chip');
      if (!btn) return;
      state[key] = btn.dataset.v;
      setChips(key);
      render();
    });
  });

  document.querySelectorAll('.side-item').forEach(function (n) {
    n.setAttribute('role', 'button');
    n.setAttribute('tabindex', '0');
    n.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); n.click(); }
    });
    n.addEventListener('click', function () {
      if (n.dataset.scene !== undefined) {
        state.scene = n.dataset.scene;
      } else if (n.dataset.type !== undefined) {
        state.type = (state.type === n.dataset.type) ? 'all' : n.dataset.type;
      } else return;
      setSide();
      render();
    });
  });

  if (qInput) {
    qInput.addEventListener('input', function () {
      state.q = qInput.value.trim();
      render();
      var top = document.querySelector('.toolbar');
      if (top && state.q && window.scrollY > 400) top.scrollIntoView({ block: 'start' });
    });
  }
  if (sortSel) {
    sortSel.addEventListener('change', function () {
      state.sort = sortSel.value;
      render();
    });
  }

  var ftog = document.getElementById('ftog');
  if (ftog) {
    ftog.addEventListener('click', function () {
      var box = document.getElementById('filters');
      var open = box.classList.toggle('open');
      ftog.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  var reset = document.getElementById('reset');
  if (reset) {
    reset.addEventListener('click', function () {
      Object.assign(state, { q: '', scene: 'all', type: 'all', tier: 'all', host: 'all', active: 'all', lang: 'all', sort: 'rec' });
      if (qInput) qInput.value = '';
      if (sortSel) sortSel.value = 'rec';
      setChips('tier'); setChips('host'); setChips('active'); setChips('lang'); setSide();
      render();
    });
  }

  // 键盘
  document.addEventListener('keydown', function (e) {
    if (e.key === '/' && document.activeElement !== qInput && document.activeElement.tagName !== 'INPUT') {
      e.preventDefault();
      if (qInput) qInput.focus();
    }
    if (e.key === 'Escape' && qInput && document.activeElement === qInput) {
      qInput.value = ''; state.q = ''; render(); qInput.blur();
    }
  });

  // 给卡片补一个默认排序权重（服务端已按推荐顺序输出）
  cards.forEach(function (c, i) { c.dataset.rank = i; });

  setChips('tier'); setChips('host'); setChips('active'); setChips('lang'); setSide();
  render();
  wireTop();

  function wireTop() {
    var btn = document.getElementById('toTop');
    if (!btn) return;
    btn.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
    window.addEventListener('scroll', function () {
      btn.style.opacity = window.scrollY > 600 ? '1' : '0';
    }, { passive: true });
  }
})();
