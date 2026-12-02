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

  var SUBS = {}, SUBCOUNT = {};
  try { SUBS = JSON.parse(document.getElementById('submap').textContent); } catch (e) {}
  try { SUBCOUNT = JSON.parse(document.getElementById('subcount').textContent); } catch (e) {}

  var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));
  var state = { q: '', type: 'all', sub: 'all', scene: 'all', quality: 'all', sort: 'rec' };

  var params = new URLSearchParams(location.search);
  ['q', 'type', 'sub', 'scene', 'quality', 'sort'].forEach(function (k) {
    if (params.get(k)) state[k] = params.get(k);
  });
  var sideMode = (state.scene !== 'all' && state.type === 'all') ? 'scene' : 'type';
  if (qInput) qInput.value = state.q;
  if (sortSel) sortSel.value = state.sort;

  function matches(card) {
    var d = card.dataset;
    if (state.type !== 'all' && d.type !== state.type) return false;
    if (state.sub !== 'all' && d.sub !== state.sub) return false;
    if (state.scene !== 'all' && d.scene !== state.scene) return false;
    if (state.quality === 'recent' && d.fresh !== '1') return false;
    if (state.quality === 'star' && (+d.stars) < 10000) return false;
    if (state.quality === 'trend' && d.trend !== '1') return false;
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
    } else if (state.sort === 'growth') {
      copy.sort(function (a, b) { return (+b.dataset.d7) - (+a.dataset.d7); });
    } else if (state.sort === 'updated') {
      copy.sort(function (a, b) { return (b.dataset.updated || '').localeCompare(a.dataset.updated || ''); });
    } else if (state.sort === 'name') {
      copy.sort(function (a, b) { return (a.dataset.name || '').localeCompare(b.dataset.name || ''); });
    } else {
      copy.sort(function (a, b) { return (+a.dataset.rank) - (+b.dataset.rank); });
    }
    copy.forEach(function (c) { grid.appendChild(c); });
  }

  function renderSubChips() {
    var box = document.getElementById('subchips');
    if (!box) return;
    var subs = state.type === 'all' ? [] : (SUBS[state.type] || []);
    var count = state.type === 'all' ? {} : (SUBCOUNT[state.type] || {});
    var html = '<button class="chip' + (state.sub === 'all' ? ' on' : '') + '" data-v="all">全部</button>';
    subs.forEach(function (s) {
      var n = count[s] || 0;
      html += '<button class="chip' + (state.sub === s ? ' on' : '') + '" data-v="' + s + '">' +
        s + (n ? ' <i>' + n + '</i>' : '') + '</button>';
    });
    box.innerHTML = html;
    box.classList.toggle('dim', state.type === 'all');
    if (state.type === 'all') {
      box.insertAdjacentHTML('beforeend', '<span class="chip-hint">选一个类型后可按二级分类细筛</span>');
    }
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
      if (state.type !== 'all') n++;
      if (state.sub !== 'all') n++;
      if (state.scene !== 'all') n++;
      if (state.quality !== 'all') n++;
      fc.textContent = n;
      fc.classList.toggle('on', n > 0);
    }
    if (emptyEl) emptyEl.classList.toggle('hidden', visible.length !== 0);
    setSide();
    setSceneSide();
    var p = new URLSearchParams();
    if (state.q) p.set('q', state.q);
    if (state.type !== 'all') p.set('type', state.type);
    if (state.sub !== 'all') p.set('sub', state.sub);
    if (state.scene !== 'all') p.set('scene', state.scene);
    if (state.quality !== 'all') p.set('quality', state.quality);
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
    document.querySelectorAll('.side-item[data-type]').forEach(function (n) {
      n.classList.toggle('on', n.dataset.type === state.type);
    });
  }

  function setSceneSide() {
    document.querySelectorAll('.side-item[data-scene]').forEach(function (n) {
      n.classList.toggle('on', n.dataset.scene === state.scene);
    });
  }

  function setSideMode(mode) {
    sideMode = mode;
    document.querySelectorAll('.side-tab').forEach(function (b) {
      var on = b.dataset.mode === mode;
      b.classList.toggle('on', on);
      b.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    var types = document.getElementById('side-types');
    var scenes = document.getElementById('side-scenes');
    if (types) types.hidden = mode !== 'type';
    if (scenes) scenes.hidden = mode !== 'scene';
    revealSideActive();
  }

  function revealSideActive() {
    var active = document.querySelector('.side-group:not([hidden]) .side-item.on');
    if (!active) return;
    var box = active.parentElement;
    if (box.scrollWidth > box.clientWidth) {
      box.scrollLeft = active.offsetLeft - (box.clientWidth - active.offsetWidth) / 2;
    }
  }

  document.querySelectorAll('.chips').forEach(function (box) {
    var key = box.dataset.key;
    box.addEventListener('click', function (e) {
      var btn = e.target.closest('.chip');
      if (!btn) return;
      state[key] = btn.dataset.v;
      if (key === 'scene' && state.scene !== 'all' && state.type === 'all') setSideMode('scene');
      if (key === 'sub') setChips('sub'); else setChips(key);
      render();
    });
  });

  document.querySelectorAll('.side-item[data-type]').forEach(function (n) {
    n.setAttribute('role', 'button');
    n.setAttribute('tabindex', '0');
    n.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); n.click(); }
    });
    n.addEventListener('click', function () {
      var t = n.dataset.type;
      state.type = (t !== 'all' && state.type === t) ? 'all' : t;
      state.sub = 'all';
      setSideMode('type');
      setSide();
      renderSubChips();
      render();
    });
  });

  document.querySelectorAll('.side-item[data-scene]').forEach(function (n) {
    n.setAttribute('role', 'button');
    n.setAttribute('tabindex', '0');
    n.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); n.click(); }
    });
    n.addEventListener('click', function () {
      var sc = n.dataset.scene;
      state.scene = (sc !== 'all' && state.scene === sc) ? 'all' : sc;
      state.type = 'all';
      state.sub = 'all';
      setSideMode('scene');
      setSide();
      setChips('scene');
      setSceneSide();
      renderSubChips();
      render();
    });
  });

  document.querySelectorAll('.side-tab').forEach(function (b) {
    b.addEventListener('click', function () {
      var mode = b.dataset.mode;
      if (mode === 'scene' && state.type !== 'all') {
        state.type = 'all';
        state.sub = 'all';
        setSide();
        renderSubChips();
      }
      setSideMode(mode);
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
      Object.assign(state, { q: '', type: 'all', sub: 'all', scene: 'all', quality: 'all', sort: 'rec' });
      if (qInput) qInput.value = '';
      if (sortSel) sortSel.value = 'rec';
      setChips('quality'); setChips('scene'); setSide(); setSceneSide(); setSideMode('type'); renderSubChips();
      render();
    });
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === '/' && document.activeElement !== qInput && document.activeElement.tagName !== 'INPUT') {
      e.preventDefault();
      if (qInput) qInput.focus();
    }
    if (e.key === 'Escape' && qInput && document.activeElement === qInput) {
      qInput.value = ''; state.q = ''; render(); qInput.blur();
    }
  });

  cards.forEach(function (c, i) { c.dataset.rank = i; });

  setChips('quality'); setChips('scene'); setSide(); setSceneSide(); setSideMode(sideMode); renderSubChips();
  render();
  revealSideActive();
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
