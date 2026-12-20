/* 쪽 넘김 (대시보드 양식 · 규칙은 site.css 「쪽 넘김」) — 긴 본문을 한 쪽씩 넘겨 보여 줘요. 한 쪽 = 브라우저 화면 하나.
   - 판(.bk-sheet) 높이는 화면에서 정하고(site.css --desk-h), 덩어리(카드·절)를 실제로 그려 보며 스크롤 없이 들어가는 만큼 한 쪽에 담아요.
     그래서 쪽 수는 화면 크기에 따라 달라요. 장(단원)은 새 쪽에서 시작하고, 소단원 제목과 첫 카드는 떨어뜨리지 않아요.
   - 한 화면보다 큰 덩어리는 안의 문단·목록·표 줄 경계에서 나눠 다음 쪽으로 이어요. 그래도 안 되는 한 덩어리만 그 쪽 종이 안에서 스크롤해요.
   - 힌트·정답·풀이 펼치기, 필터, 비교 모드, 창 크기 바꾸기가 일어나면 다시 담고, 보던 덩어리가 있는 쪽을 계속 보여 줘요.
   - 기존 주소·앵커(#c12 #t-… #ch14 #p2-05 #q3 #sec-plan #u14a #p-14-domain …)는 그 앵커가 든 쪽을 펼쳐요.
   - 숨김은 이 스크립트가 붙이는 클래스(.bk-fit-sheet · .bk-paged · .bk-off)로만 해요. 스크립트가 꺼지거나 실패하면 지금처럼 긴 한 장이에요.
   - 인쇄할 때는 쪽 나눔 없이 전부 찍혀요(site.css 의 숨김·맞춤 규칙이 화면 전용).
   - 저장소(localStorage)나 외부 요청은 쓰지 않아요. 쪽 위치는 주소의 # 에만 남겨요(새로고침해도 같은 자리). */
(function () {
  'use strict';
  var root = document.querySelector('[data-bk-pages]');
  var sheet = root && root.closest('.bk-sheet');
  if (!root || !sheet || !window.Map || !window.Set || !window.MutationObserver) return;
  var kind = root.getAttribute('data-bk-pages');
  var OUT_MS = 170, IN_MS = 260;

  function kids(el, sel) { return Array.prototype.filter.call(el.children, function (c) { return c.matches(sel); }); }
  function shown(el) { return !el.hidden; }
  function cols(box) {   // 격자 열 수 (PC 2열 · 휴대폰 1열)
    var t = getComputedStyle(box).gridTemplateColumns;
    return t && t !== 'none' ? t.split(' ').length : 1;
  }
  function rows(box) {
    var cs = kids(box, '*').filter(shown), n = cols(box), out = [];
    for (var i = 0; i < cs.length; i += n) out.push(cs.slice(i, i + n));
    return out;
  }

  /* ── 페이지별 구조: 장(chapter) → 묶음(group: 제목 + 덩어리들) ── */
  var COLLECT = {
    concepts: function () {
      return kids(root, 'section.sec').map(function (sec) {
        var head = sec.querySelector(':scope > .sec-h');
        var ch = { el: sec, heads: head ? [head] : [], mark: head && head.querySelector('h2'), contHide: head ? kids(head, 'p:not(.k)') : [], groups: [] };
        var g = { heads: [], units: [] };
        kids(sec, '*').forEach(function (k) {
          if (k === head) return;
          if (k.matches('h3.sub')) { if (g.units.length) ch.groups.push(g); g = { heads: [k], units: [] }; return; }
          if (k.matches('.fgrid, .types, .grid3')) { rows(k).forEach(function (r) { g.units.push(r); }); return; }
          g.units.push([k]);
        });
        if (g.units.length) ch.groups.push(g);
        return ch;
      });
    },
    bank: function () {
      return kids(root, 'section.chapter').filter(shown).map(function (sec) {
        var h2 = sec.querySelector(':scope > h2');
        return {
          el: sec, heads: [h2], mark: h2, contHide: [],
          groups: kids(sec, '.secgroup').filter(shown).map(function (sg) {
            return { heads: [sg.querySelector('.secname')], units: kids(sg, '.prob').filter(shown).map(function (p) { return [p]; }) };
          }).filter(function (g) { return g.units.length; })
        };
      }).filter(function (c) { return c.groups.length; });
    },
    mock: function () {
      return kids(root, 'section.chapter').map(function (sec) {
        var h2 = sec.querySelector(':scope > h2');
        var units = [];
        kids(sec, '*').forEach(function (k) {
          if (k === h2) return;
          if (k.id === 'exam-list') kids(k, '.prob').forEach(function (p) { units.push([p]); });
          else units.push([k]);
        });
        return { el: sec, heads: [h2], mark: h2, contHide: [], groups: [{ heads: [], units: units }] };
      });
    },
    playbook: function () {
      return kids(root, 'section.pb-unit').map(function (sec) {
        var head = sec.querySelector(':scope > .sec-h');
        var mini = sec.querySelector(':scope > .pb-mini');
        var ch = { el: sec, heads: [head, mini].filter(Boolean), mark: head && head.querySelector('h2'), contHide: head ? kids(head, 'p:not(.k)') : [], groups: [] };
        var g = { heads: [], units: [] };
        kids(sec, '*').forEach(function (k) {
          if (k === head || k === mini) return;
          if (k.matches('h3.sub')) { if (g.units.length) ch.groups.push(g); g = { heads: [k], units: [] }; return; }
          g.units.push([k]);
        });
        if (g.units.length) ch.groups.push(g);
        return ch;
      });
    }
  };
  if (!COLLECT[kind]) return;

  /* 종이 위 크롬(늘 보임): 머리글 · 색인 띠 · 쪽 넘김 막대. 나머지 종이 자식은 앞(장 표제·도구 줄)·뒤(다음 장·판권) 덩어리 */
  var band = sheet.querySelector(':scope > .toc, :scope > .filterbar');
  function aside(el) { return getComputedStyle(el).position === 'absolute'; }   // 넓은 화면에서 옆 기둥에 놓인 칸(안내 카드 · 단원/기록): 쪽마다 그대로 보여요
  function isChrome(el) {
    return el === root || el === band || el.hidden || el.matches('.bk-runhead, .bk-pager, script, noscript, .pb-float') || aside(el);
  }

  /* ── 상태 ── */
  var atoms = [], heads = [], pages = [], cur = 0, chFirst = {};
  var managed = new Set(), containers = new Set(), cardFirst = new Map(), marked = new Set();
  var CARD = '.prob, .pb-card, .pb-signal, .type, .fcard, .card, .purpose, .pitfall, .cmp-table, .pb-panel-in';
  function cardOf(a) { return a.part ? a.els[0].parentElement && a.els[0].parentElement.closest(CARD) : null; }
  function off(el, yes) { if (!el) return; el.classList.toggle('bk-off', !!yes); if (yes) managed.add(el); }
  function clearAll() { managed.forEach(function (el) { el.classList.remove('bk-off'); }); managed = new Set(); }

  function build() {
    var pre = [], post = [], before = true;
    atoms = []; heads = [];
    Array.prototype.forEach.call(sheet.children, function (el) {
      if (el === root) { before = false; return; }
      if (isChrome(el)) return;
      (before ? pre : post).push({ els: [el], ch: before ? -1 : -2 });
    });
    atoms = pre;
    var inCh = new Set();
    COLLECT[kind]().forEach(function (ch, ci) {
      ch.heads.forEach(function (h, hi) { heads.push({ el: h, ch: ci, g: null, mark: hi === 0 ? ch.mark : null, contHide: hi === 0 ? ch.contHide : [] }); });
      ch.groups.forEach(function (g, gi) {
        var gid = ci + ':' + gi;
        g.heads.forEach(function (h) { heads.push({ el: h, ch: ci, g: gid, mark: h, contHide: [] }); });
        g.units.forEach(function (els) { atoms.push({ els: els, ch: ci, g: gid }); });
      });
      inCh.add(ch.el);
    });
    kids(root, '*').forEach(function (k) {     // 장에 들지 않는 main 자식: 다음 장 링크(.next) · 빈 결과 안내 등
      if (!inCh.has(k) && !k.hidden && !k.matches('script, noscript')) atoms.push({ els: [k], ch: -2 });
    });
    atoms = atoms.concat(post);
  }

  /* 한 쪽(덩어리 목록 list)을 그려요. pi = 그 쪽 번호(이어지는 장 표시용) */
  function apply(list, pi) {
    var on = new Set(), chOn = {}, gOn = {}, vis = new Set();
    function up(e) { for (var p = e.parentElement; p && p !== sheet; p = p.parentElement) vis.add(p); }
    list.forEach(function (a) {
      chOn[a.ch] = true; if (a.g) gOn[a.g] = true;
      a.els.forEach(function (e) { on.add(e); up(e); });
    });
    atoms.forEach(function (a) { a.els.forEach(function (e) { off(e, !on.has(e)); }); });
    heads.forEach(function (h) {
      var show = h.g ? !!gOn[h.g] : !!chOn[h.ch];
      off(h.el, !show);
      if (show) up(h.el);
      if (h.mark) {
        var cont = show && chFirst[h.ch] != null && chFirst[h.ch] < pi;
        tag(h.mark);
        h.mark.classList.toggle('bk-cont', cont);
        h.contHide.forEach(function (el) { off(el, cont); });
      }
    });
    containers.forEach(function (c) { if (!on.has(c)) off(c, !vis.has(c)); });
    /* 앞 쪽에서 이어지는 카드에 "이어서" 표시 */
    var now = new Set();
    list.forEach(function (a) { var c = cardOf(a); if (c && cardFirst.has(c) && cardFirst.get(c) < pi) now.add(c); });
    marked.forEach(function (c) { if (!now.has(c)) c.classList.remove('bk-split-cont'); });
    now.forEach(function (c) { c.classList.add('bk-split-cont'); });
    marked = now;
  }
  function addContainers(a) {
    a.els.forEach(function (e) { for (var p = e.parentElement; p && p !== sheet; p = p.parentElement) containers.add(p); });
  }
  function tag(mark) {
    if (mark.querySelector(':scope > .bk-cont-tag')) return;
    var t = document.createElement('span');
    t.className = 'bk-cont-tag';
    t.textContent = '이어서';
    mark.appendChild(t);
  }
  function fits() { return sheet.scrollHeight <= sheet.clientHeight + 1; }
  function height(a) {   // 지금 그려진 덩어리의 높이
    var t = Infinity, b = -Infinity;
    a.els.forEach(function (e) { var r = e.getBoundingClientRect(); t = Math.min(t, r.top); b = Math.max(b, r.bottom); });
    return b - t;
  }
  function capacity() {  // 머리글·색인 띠·쪽 막대를 뺀 종이 안 높이
    var h = sheet.clientHeight;
    Array.prototype.forEach.call(sheet.children, function (c) {
      if (c === bottom || (c === band && !aside(c)) || c.classList.contains('bk-runhead')) h -= c.getBoundingClientRect().height;
    });
    return h - 24;
  }

  /* 한 화면보다 큰 덩어리는 안쪽의 "줄"(문단·목록 항목·표 줄·제목·수식 블록 등)로 풀어요. 나눌 수 없으면 null
     블록 상자(div·section·article·ol·ul·표·1열 격자)만 열고, 줄 하나·여러 열 격자·가로 줄(flex)은 열지 않아요 */
  var LINE = 'li, tr, p, h1, h2, h3, h4, h5, h6, pre, dt, dd, img, svg, textarea, .katex-display, .prob-actions, .prob-h, .pb-h, header';
  function openable(el) {
    if (el.matches(LINE)) return false;
    if (el.matches('ol, ul, table, thead, tbody, tfoot')) return true;
    var cs = getComputedStyle(el);
    if (cs.display === 'grid') return cols(el) === 1;
    return cs.display === 'block' || cs.display === 'flow-root';
  }
  function visibleKids(el) {
    return Array.prototype.filter.call(el.children, function (c) {
      return !c.hidden && !c.matches('script, style, .bk-cont-tag') && getComputedStyle(c).display !== 'none';
    });
  }
  function lines(el) {
    var cs = openable(el) ? visibleKids(el) : [];
    if (cs.length < 1) return [el];
    var out = [];
    cs.forEach(function (c) { out = out.concat(lines(c)); });
    return out;
  }
  function splitAtom(a) {
    var out = [];
    a.els.forEach(function (e) { out = out.concat(lines(e)); });
    if (out.length < 2) return null;
    return out.map(function (e) { return { els: [e], ch: a.ch, g: a.g, part: true, lead: e.matches('h1, h2, h3, h4, h5, h6, .lbl, .pb-grp, caption, thead, .prob-h, .pb-h, header') }; });
  }

  /* ── 쪽 나누기: 종이에 실제로 그려 보며 넘치기 직전까지 담아요 ── */
  function place() {     // 판 높이 = 화면에서 판 위쪽(머리띠 · 제목 띠)을 뺀 나머지 (site.css --desk-h)
    document.documentElement.style.setProperty('--sheet-top', Math.ceil(sheet.getBoundingClientRect().top + (window.pageYOffset || 0)) + 'px');
  }
  function paginate() {
    clearAll();
    place();
    sheet.classList.add('bk-fit-sheet', 'bk-paged');
    sheet.classList.remove('bk-scroll');
    document.documentElement.classList.add('bk-fit-on');
    renderPager(0, 99);
    build();
    containers = new Set();
    atoms.forEach(addContainers);
    pages = []; chFirst = {}; cardFirst = new Map();
    var i = 0;
    while (i < atoms.length) {
      var pi = pages.length, pg = [], scroll = false;
      while (i < atoms.length) {
        var a = atoms[i];
        if (pg.length && a.ch >= 0 && pg.some(function (x) { return x.ch >= 0 && x.ch !== a.ch; })) break;   // 장은 새 쪽에서
        var add = [a];
        if (a.lead && i + 1 < atoms.length && atoms[i + 1].part && atoms[i + 1].ch === a.ch) add.push(atoms[i + 1]);   // 제목 줄은 다음 줄과 함께
        var trial = pg.concat(add);
        var first = a.ch >= 0 && chFirst[a.ch] == null;
        if (first) chFirst[a.ch] = pi;
        apply(trial, pi);
        if (fits()) { pg = trial; i += add.length; continue; }
        if (first) delete chFirst[a.ch];
        if (pg.length && height(a) <= capacity() * 0.9) break;   // 다음 쪽에 통째로 들어가면 넘겨요
        var parts = splitAtom(a);                // 한 화면보다 크면 안쪽 경계에서 나눠, 지금 쪽부터 채워요
        if (parts) { atoms.splice.apply(atoms, [i, 1].concat(parts)); parts.forEach(addContainers); continue; }
        if (pg.length) break;
        if (first) chFirst[a.ch] = pi;
        pg = [a]; i++; scroll = true;            // 나눌 수 없는 한 덩어리: 이 쪽만 종이 안에서 스크롤
        break;
      }
      pg.forEach(function (x) { var c = cardOf(x); if (c && !cardFirst.has(c)) cardFirst.set(c, pi); });
      pages.push({ atoms: pg, scroll: scroll });
    }
    if (pages.length < 2) { unpage(); return false; }
    return true;
  }
  function unpage() {
    clearAll();
    sheet.classList.remove('bk-fit-sheet', 'bk-paged', 'bk-scroll');
    document.documentElement.classList.remove('bk-fit-on');
    Array.prototype.forEach.call(sheet.querySelectorAll('.bk-cont, .bk-split-cont'), function (m) { m.classList.remove('bk-cont', 'bk-split-cont'); });
    marked = new Set();
    pages = [];
    top.hidden = true;
    bottom.hidden = true;
  }

  /* ── 한 쪽 보이기 ── */
  function show(i) {
    cur = Math.max(0, Math.min(i, pages.length - 1));
    apply(pages[cur].atoms, cur);
    sheet.classList.toggle('bk-scroll', !!pages[cur].scroll);
    sheet.scrollTop = 0;
    renderPager(cur, pages.length);
    markChips();
  }

  /* ── 쪽 넘김 막대: 종이 맨 아래(판권 자리). 위 막대는 긴 한 장일 때만 쓰던 것이라 화면 맞춤에서는 숨겨요 ── */
  var folioNav = sheet.querySelector('.bk-folio-nav');
  var firstLink = folioNav && folioNav.querySelector('a');
  var lastLink = folioNav && folioNav.querySelector('a:last-of-type');
  var top = document.createElement('nav');
  top.className = 'bk-pager bk-pager-top';
  top.setAttribute('aria-label', '쪽 넘기기');
  var bottom = document.createElement('nav');
  bottom.className = 'bk-pager';
  bottom.setAttribute('aria-label', '쪽 넘기기');
  root.parentNode.insertBefore(top, root);
  sheet.appendChild(bottom);
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function link(a, cls) { return a ? '<a class="bk-pg-btn ' + cls + '" href="' + esc(a.getAttribute('href')) + '">' + esc(a.textContent) + '</a>' : '<span></span>'; }
  function renderPager(c, n) {
    top.hidden = false;
    bottom.hidden = false;
    var no = '<span class="bk-pg-no"><b>' + (c + 1) + '</b> / ' + n + ' 쪽</span>';
    top.innerHTML =
      '<button class="bk-pg-btn bk-pg-mini" type="button" data-go="-1" aria-label="앞 쪽"' + (c ? '' : ' disabled') + '>‹</button>' + no +
      '<button class="bk-pg-btn bk-pg-mini" type="button" data-go="1" aria-label="다음 쪽"' + (c < n - 1 ? '' : ' disabled') + '>›</button>';
    bottom.innerHTML =
      (c ? '<button class="bk-pg-btn bk-pg-prev" type="button" data-go="-1">← 앞 쪽</button>' : link(firstLink, 'bk-pg-prev')) +
      no.replace('<span class="bk-pg-no">', '<span class="bk-pg-no" aria-live="polite">') +
      (c < n - 1 ? '<button class="bk-pg-btn bk-pg-next bk-pg-main" type="button" data-go="1">다음 쪽 →</button>' : link(lastLink, 'bk-pg-next bk-pg-main'));
  }
  function onPager(e) {
    var b = e.target.closest('[data-go]');
    if (b) turn(cur + parseInt(b.getAttribute('data-go'), 10), null, true);
  }
  top.addEventListener('click', onPager);
  bottom.addEventListener('click', onPager);

  /* 색인 띠: 지금 쪽에 든 칸 표시 */
  var chips = Array.prototype.slice.call(sheet.querySelectorAll('.toc a[href^="#"], .filterbar a[href^="#"]'));
  function onPage(el, pi) {
    var p = pages[pi];
    return !!p && p.atoms.some(function (a) { return a.els.some(function (e) { return e === el || e.contains(el) || el.contains(e); }); });
  }
  function markChips() {
    chips.forEach(function (a) {
      var t = byHash(a.getAttribute('href'));
      var on = !!t && onPage(t, cur);
      a.classList.toggle('bk-here', on);
      if (on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
  }

  /* ── 앵커 → 쪽 ── */
  function byHash(h) {
    if (!h || h.length < 2) return null;
    try { return document.getElementById(decodeURIComponent(h.slice(1))); } catch (e) { return document.getElementById(h.slice(1)); }
  }
  function pageOf(t) {
    if (!t) return -1;
    for (var i = 0; i < pages.length; i++) if (onPage(t, i)) return i;
    for (var j = 0; j < heads.length; j++) {
      var h = heads[j];
      if (h.el === t || h.el.contains(t)) {
        for (var k = 0; k < pages.length; k++) if (pages[k].atoms.some(function (a) { return a.ch === h.ch && (!h.g || a.g === h.g); })) return k;
      }
    }
    return sheet.contains(t) ? 0 : -1;
  }
  function firstEl(i) { var p = pages[i]; return p && p.atoms.length ? p.atoms[0].els[0] : null; }
  function toTarget(t) {   // 한 쪽이 화면에 다 들어가므로 창은 맨 위 그대로. 종이 안 스크롤 쪽이면 그 자리로
    if (t && sheet.classList.contains('bk-scroll')) sheet.scrollTop = Math.max(0, t.getBoundingClientRect().top - sheet.getBoundingClientRect().top - 12);
    if (window.pageYOffset) window.scrollTo(0, 0);
  }

  /* ── 넘기기 ── */
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
  var busy = false;
  function firstWithId(p) {
    for (var i = 0; p && i < p.atoms.length; i++) {
      if (p.atoms[i].part) continue;
      var e = p.atoms[i].els[0];
      if (e.id) return e;
      var d = e.querySelector('[id]');
      if (d) return d;
    }
    return null;
  }
  function setHash(i) {
    var a = firstWithId(pages[i]);
    var url = location.pathname + location.search + (i === 0 ? '' : a ? '#' + a.id : location.hash);
    try { history.replaceState({ bkPage: i }, '', url); } catch (e) { /* file:// 등 */ }
  }
  function turn(i, t, fromPager) {
    if (!pages.length) return;
    i = Math.max(0, Math.min(i, pages.length - 1));
    function land() {
      if (t) { var pi = pageOf(t); if (pi >= 0) i = pi; }
      show(i);
      toTarget(t);
      if (fromPager) { setHash(i); root.focus({ preventScroll: true }); }
    }
    if (i === cur) { toTarget(t); return; }
    if (busy) return;
    if (reduce && reduce.matches) { land(); return; }
    busy = true;
    var dir = i > cur ? 'bk-turn-next' : 'bk-turn-prev';
    sheet.classList.add('bk-turning', dir);
    root.classList.add('bk-turn-out');
    setTimeout(function () {
      root.classList.remove('bk-turn-out');
      land();
      root.classList.add('bk-turn-in');
      setTimeout(function () {
        root.classList.remove('bk-turn-in');
        sheet.classList.remove('bk-turning', 'bk-turn-next', 'bk-turn-prev');
        busy = false;
      }, IN_MS);
    }, OUT_MS);
  }

  /* 주소의 # 이 바뀌면(색인 띠·카드 링크·다른 쪽 앵커) 그 쪽을 펼쳐요. bank.js·mock.js 의 # 처리(필터 풀기·반짝임) 뒤에 이어서 돌아요 */
  var pending = null, booting = true;
  ['pointerdown', 'keydown', 'wheel', 'touchstart'].forEach(function (t) { document.addEventListener(t, function () { booting = false; }, { capture: true, passive: true }); });
  window.addEventListener('hashchange', function () {
    pending = byHash(location.hash);
    var t = pending;
    setTimeout(function () { if (pending === t) pending = null; }, 400);
    var p = pageOf(t);
    if (p >= 0) turn(p, t, false);
  });

  /* 키보드 ← →: 입력칸·편집 중이 아니고, 가로로 넘기는 칸(수식·표·칩 막대) 안이 아닐 때만 */
  document.addEventListener('keydown', function (e) {
    if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || !pages.length) return;
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
    var t = e.target;
    if (t && t.closest && t.closest('input, textarea, select, [contenteditable=""], [contenteditable="true"]')) return;
    for (var p = t; p && p !== document.body && p.nodeType === 1; p = p.parentElement) {
      if (p !== sheet && p.scrollWidth > p.clientWidth + 1 && /auto|scroll/.test(getComputedStyle(p).overflowX)) return;
    }
    var to = cur + (e.key === 'ArrowRight' ? 1 : -1);
    if (to < 0 || to >= pages.length) return;
    e.preventDefault();
    turn(to, null, true);
  });

  /* ── 다시 담기: 힌트·정답·풀이 펼치기, 필터, 비교 모드·빠진 것만 보기, 창 크기 ──
     필터 칩·유형 해제는 1쪽부터, 그 밖에는 바뀐 곳(펼친 칸)이나 보던 첫 덩어리가 있는 쪽으로 */
  var fromFilter = false, working = false, again = null, focusEl = null;
  document.addEventListener('click', function (e) {
    if (e.target.closest('.filterbar .chip, #type-pill button, #clear-filter')) fromFilter = true;
  }, true);
  function relayout(keep) {
    if (again) return;
    var k0 = keep || firstEl(cur);
    again = window.requestAnimationFrame(function () {
      again = null;
      working = true;
      var k = focusEl || k0;
      focusEl = null;
      var was = pages.length;
      if (!paginate()) { quiet(); return; }
      var want = pending ? pageOf(pending) : -1;
      if (!pending && !fromFilter && booting) { var h = byHash(location.hash); if (h) want = pageOf(h); }   // 처음 여는 중(글꼴·수식이 늦게 그려짐)에는 주소의 앵커 쪽 유지
      if (want >= 0) show(want);
      else if (fromFilter || !was) { show(0); if (fromFilter) setHash(0); }
      else show(Math.max(0, k ? pageOf(k) : cur));
      pending = null; fromFilter = false;
      quiet();
    });
  }
  function quiet() {   // 다시 담는 동안 이 스크립트가 만든 변화는 버려요
    if (typeof mo1 !== 'undefined') { mo1.takeRecords(); mo2.takeRecords(); }
    working = false;
  }
  function ours(m) {   // 이 스크립트가 바꾼 클래스(bk-…)·반짝임·칩 표시만 바뀐 것은 무시
    if (m.type !== 'attributes' || m.attributeName !== 'class') return false;
    var a = (m.oldValue || '').split(/\s+/), b = (m.target.getAttribute('class') || '').split(/\s+/);
    var diff = a.filter(function (x) { return b.indexOf(x) < 0; }).concat(b.filter(function (x) { return a.indexOf(x) < 0; }));
    return diff.every(function (x) { return !x || /^bk-|^flash$|^on$|^armed$|^is-ok$|^is-retry$/.test(x); });
  }
  var mo1 = new MutationObserver(function (list) {
    if (working) return;
    var need = false;
    for (var i = 0; i < list.length; i++) {
      var m = list[i];
      if (top.contains(m.target) || bottom.contains(m.target) || ours(m)) continue;
      if (m.type === 'characterData' || (m.type === 'childList' && !root.contains(m.target))) continue;
      if (m.type === 'attributes' && m.attributeName === 'hidden' && !m.target.hidden && root.contains(m.target)) focusEl = m.target;   // 펼친 칸
      need = true;
    }
    if (need) relayout(null);
  });
  mo1.observe(sheet, { attributes: true, attributeFilter: ['hidden', 'class'], attributeOldValue: true, subtree: true, childList: true });
  var mo2 = new MutationObserver(function (list) {
    if (!working && list.some(function (m) { return !ours(m); })) relayout(null);
  });
  mo2.observe(document.body, { attributes: true, attributeFilter: ['class'], attributeOldValue: true });
  var rt = null;
  window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { relayout(firstEl(cur)); }, 150); });

  /* ── 시작 ── */
  try {
    var t0 = byHash(location.hash);
    working = true;
    if (paginate()) {
      root.setAttribute('tabindex', '-1');
      var p0 = pageOf(t0);
      show(p0 >= 0 ? p0 : 0);
      toTarget(t0);
    }
    quiet();
    var settle = function () { if (pages.length) relayout(firstEl(cur)); };
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(settle);
    window.addEventListener('load', function () { setTimeout(settle, 0); });
  } catch (err) {
    working = false;
    unpage();
    if (window.console) console.warn('쪽 넘김을 끄고 긴 한 장으로 보여요:', err);
  }
})();
