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
  if (state.type === 'all') state.sub = 'all';
  var sideMode = (state.scene !== 'all' && state.type === 'all') ? 'scene' : 'type';
  if (qInput) qInput.value = state.q;
  if (sortSel) sortSel.value = state.sort;

  function qualityOK(d, q) {
    if (q === 'recent') return d.fresh === '1';
    if (q === 'star') return (+d.stars) >= 10000;
    if (q === 'trend') return d.trend === '1';
    return true;
  }

  // 分面计数：统计某一维度时，忽略该维度自身的选中值，只受其他条件约束。
  function facetMatch(d, skip, query, ignoreSub) {
    if (query && (d.s || '').indexOf(query) === -1) return false;
    if (skip !== 'type' && state.type !== 'all' && d.type !== state.type) return false;
    if (!ignoreSub && skip !== 'sub' && state.sub !== 'all' && d.sub !== state.sub) return false;
    if (skip !== 'scene' && state.scene !== 'all' && d.scene !== state.scene) return false;
    if (skip !== 'quality' && !qualityOK(d, state.quality)) return false;
    return true;
  }

  function countFacet(key, value) {
    var query = state.q ? state.q.toLowerCase() : '';
    var n = 0;
    var ignoreSub = key === 'type';
    cards.forEach(function (c) {
      if (!facetMatch(c.dataset, key, query, ignoreSub)) return;
      if (value !== 'all' && c.dataset[key] !== value) return;
      n++;
    });
    return n;
  }

  function matches(card) {
    return facetMatch(card.dataset, '', state.q ? state.q.toLowerCase() : '');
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
    var row = document.getElementById('subrow');
    var filters = document.getElementById('filters');
    if (!box) return;
    var hasType = state.type !== 'all';
    if (row) row.hidden = !hasType;
    if (filters) filters.classList.toggle('no-sub', !hasType);
    if (!hasType) {
      box.innerHTML = '';
      box.classList.add('dim');
      return;
    }
    var subs = SUBS[state.type] || [];
    var allN = countFacet('sub', 'all');
    var html = '<button class="chip' + (state.sub === 'all' ? ' on' : '') +
      (allN === 0 && state.sub !== 'all' ? ' zero' : '') + '" data-v="all">全部 <i>' + allN + '</i></button>';
    subs.forEach(function (s) {
      var n = countFacet('sub', s);
      html += '<button class="chip' + (state.sub === s ? ' on' : '') +
        (n === 0 && state.sub !== s ? ' zero' : '') + '" data-v="' + s + '">' +
        s + ' <i>' + n + '</i></button>';
    });
    box.innerHTML = html;
    box.classList.remove('dim');
    revealChipActive(box);
    updateChipFade(box);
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
    renderSubChips();
    updateFacetCounts();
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

  function setFacetCount(el, n) {
    var badge = el.querySelector('i, em');
    if (!badge) {
      badge = document.createElement(el.tagName === 'BUTTON' ? 'em' : 'i');
      el.appendChild(badge);
    }
    badge.textContent = n;
    el.classList.toggle('zero', n === 0 && !el.classList.contains('on'));
  }

  function updateFacetCounts() {
    document.querySelectorAll('.chips[data-key="scene"] .chip').forEach(function (c) {
      setFacetCount(c, countFacet('scene', c.dataset.v));
    });
    document.querySelectorAll('.side-item[data-type]').forEach(function (n) {
      setFacetCount(n, countFacet('type', n.dataset.type));
    });
    document.querySelectorAll('.side-item[data-scene]').forEach(function (n) {
      setFacetCount(n, countFacet('scene', n.dataset.scene));
    });
    var sceneBox = document.getElementById('scenechips');
    if (sceneBox) {
      revealChipActive(sceneBox);
      updateChipFade(sceneBox);
    }
  }

  function revealChipActive(box) {
    if (!box || box.scrollWidth <= box.clientWidth) return;
    var active = box.querySelector('.chip.on');
    if (!active) return;
    var br = box.getBoundingClientRect();
    var ar = active.getBoundingClientRect();
    if (ar.left < br.left + 2 || ar.right > br.right - 2) {
      box.scrollLeft += ar.left - br.left - (box.clientWidth - active.offsetWidth) / 2;
    }
  }

  function updateChipFade(box) {
    if (!box) return;
    var max = box.scrollWidth - box.clientWidth;
    box.classList.toggle('more-left', box.scrollLeft > 2);
    box.classList.toggle('more-right', max - box.scrollLeft > 2);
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

  document.querySelectorAll('.filters .chips').forEach(function (box) {
    box.addEventListener('scroll', function () { updateChipFade(box); }, { passive: true });
    updateChipFade(box);
  });

  window.addEventListener('resize', function () {
    document.querySelectorAll('.filters .chips').forEach(function (box) {
      revealChipActive(box);
      updateChipFade(box);
    });
  }, { passive: true });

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
      if (open) {
        document.querySelectorAll('.filters .chips').forEach(function (c) {
          revealChipActive(c);
          updateChipFade(c);
        });
      }
    });
  }

  var reset = document.getElementById('reset');
  if (reset) {
    reset.addEventListener('click', function () {
      Object.assign(state, { q: '', type: 'all', sub: 'all', scene: 'all', quality: 'all', sort: 'rec' });
      if (qInput) qInput.value = '';
      if (sortSel) sortSel.value = 'rec';
      setChips('quality'); setChips('scene'); setSide(); setSceneSide(); setSideMode('type');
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

  setChips('quality'); setChips('scene'); setSide(); setSceneSide(); setSideMode(sideMode);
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
