/* 쪽 넘김 (책 양식 book.css v1.1.0) — 긴 본문을 책장 넘기듯 한 쪽씩 보여 줘요.
   - 쪽 경계는 화면 폭이 아니라 내용으로 정해요. 글자 수·목록·표·수식으로 휴대폰 높이를 어림해서 묶기 때문에
     PC와 휴대폰에서 "3쪽"이 같은 내용이에요. 장(단원)은 항상 새 쪽에서 시작하고, 소단원 제목과 첫 카드는 떨어뜨리지 않아요.
   - 기존 주소·앵커(#c12 #t-… #ch14 #p2-05 #q3 #sec-plan #u14a #p-14-domain …)는 그 앵커가 든 쪽을 펼친 뒤 그 자리로 가요.
   - 숨김은 이 스크립트가 붙이는 클래스(.bk-paged · .bk-off)로만 해요. 스크립트가 꺼지거나 실패하면 지금처럼 긴 한 장이에요.
   - 인쇄할 때는 쪽 나눔 없이 전부 찍혀요(book.css 의 숨김 규칙이 화면 전용).
   - 저장소(localStorage)나 외부 요청은 쓰지 않아요. 쪽 위치는 주소의 # 에만 남겨요(새로고침해도 같은 쪽). */
(function () {
  'use strict';
  var root = document.querySelector('[data-bk-pages]');
  var sheet = root && root.closest('.bk-sheet');
  if (!root || !sheet || !window.Map || !document.createTreeWalker) return;
  var kind = root.getAttribute('data-bk-pages');

  /* ── 쪽 크기 어림: 휴대폰(360px) 높이 px. 측정 1,000여 개로 맞춘 식 (평균 오차 9%) ── */
  var BUDGET = 1900;      // 한 쪽 목표 (휴대폰 약 2.5화면, PC 약 1.2화면)
  var STRETCH = 1.12;     // 묶음을 떼지 않으려고 넘겨도 되는 여유
  var OUT_MS = 170, IN_MS = 260;
  var SKIP = '.katex-mathml, [hidden], .reveal, textarea, .pb-memo, .pb-memo-print, .pb-ck, .bk-cont-tag, script, style';
  function chars(el) {
    var n = 0;
    var w = document.createTreeWalker(el, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT, {
      acceptNode: function (t) {
        if (t.nodeType === 1) return t.matches(SKIP) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_SKIP;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    while (w.nextNode()) n += w.currentNode.nodeValue.replace(/\s+/g, ' ').length;
    return n;
  }
  // 높이 어림식 계수 [기본, 글자, 디스플레이 수식, 목록 항목, 표 줄] — 페이지마다 카드 모양이 달라 따로 맞췄어요
  var COEF = {
    concepts: [75, 0.97, 11.8, 18, 25],
    bank: [166, 1.16, 22.3, 0, 25],
    mock: [181, 1.34, 6.5, 0, 25],
    playbook: [68, 0.54, 0, 66, 45]
  }[kind] || [70, 1.2, 10, 20, 25];
  function weight(el) {
    var c = COEF;
    return c[0] + c[1] * chars(el) + c[2] * el.querySelectorAll('.katex-display').length +
      c[3] * el.querySelectorAll('li').length + c[4] * el.querySelectorAll('tr').length;
  }
  function headWeight(el) { return 30 + chars(el); }   // 제목·장 머리
  function kids(el, sel) { return Array.prototype.filter.call(el.children, function (c) { return c.matches(sel); }); }
  function shown(el) { return !el.hidden; }

  /* ── 페이지별 구조: 장(chapter) → 묶음(group) → 단위(unit = 같은 쪽에 둘 카드들) ── */
  function grid(box, per) {   // 2열·3열 격자는 한 줄씩 묶어 PC에서 줄이 반만 차지 않게
    var cs = kids(box, '*').filter(shown), out = [];
    for (var i = 0; i < cs.length; i += per) out.push(cs.slice(i, i + per));
    return out;
  }
  var COLLECT = {
    concepts: function () {
      return kids(root, 'section.sec').map(function (sec) {
        var head = sec.querySelector(':scope > .sec-h');
        var ch = { el: sec, head: head, mark: head && head.querySelector('h2'), contHide: head ? kids(head, 'p:not(.k)') : [], groups: [] };
        var g = { heads: [], units: [] };
        kids(sec, '*').forEach(function (k) {
          if (k === head) return;
          if (k.matches('h3.sub')) { if (g.units.length) ch.groups.push(g); g = { heads: [k], units: [] }; return; }
          if (k.matches('.fgrid, .types')) { grid(k, 2).forEach(function (row) { g.units.push(row); }); return; }
          if (k.matches('.grid3')) { grid(k, 3).forEach(function (row) { g.units.push(row); }); return; }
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
          el: sec, head: h2, mark: h2, contHide: [],
          groups: kids(sec, '.secgroup').filter(shown).map(function (sg) {
            return { heads: [sg.querySelector('.secname')], units: kids(sg, '.prob').filter(shown).map(function (p) { return [p]; }) };
          }).filter(function (g) { return g.units.length; })
        };
      }).filter(function (c) { return c.groups.length; });
    },
    mock: function () {
      var out = [];
      var exam = document.getElementById('sec-exam'), plan = document.getElementById('sec-plan');
      if (exam) {
        var cards = Array.prototype.slice.call(exam.querySelectorAll('.prob'));
        var units = [];
        for (var i = 0; i < cards.length; i += 2) units.push(cards.slice(i, i + 2));   // 시험지처럼 문항 2개씩
        var h = exam.querySelector(':scope > h2');
        out.push({ el: exam, head: h, mark: h, contHide: [], groups: [{ heads: [], units: units, fixed: 1 }] });
      }
      if (plan) {
        var h2 = plan.querySelector(':scope > h2');
        out.push({ el: plan, head: h2, mark: h2, contHide: [], groups: [{ heads: [], units: [kids(plan, '*').filter(function (k) { return k !== h2; })] }] });
      }
      return out;
    },
    playbook: function () {
      return kids(root, 'section.pb-unit').map(function (sec) {
        var head = sec.querySelector(':scope > .sec-h');
        var mini = sec.querySelector(':scope > .pb-mini');
        var ch = { el: sec, head: head, extraHeads: mini ? [mini] : [], mark: head && head.querySelector('h2'), contHide: head ? kids(head, 'p:not(.k)') : [], groups: [] };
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
  var OPENER = { concepts: ['.bk-sheet > .hero'], bank: ['.bk-sheet > .hero'], mock: ['.bk-sheet > .hero'], playbook: ['.bk-sheet > .hero', '.bk-sheet > .pb-panel'] };
  var TAIL = { concepts: ['main .next'], bank: ['.bk-sheet .next'], mock: ['.bk-sheet .next'], playbook: ['main .next'] };
  if (!COLLECT[kind]) return;

  /* ── 쪽 나누기 ── */
  var pages = [], leafPage = new Map(), boxPages = new Map(), heads = [], managed = [], cur = 0;
  function sum(a) { var s = 0; for (var i = 0; i < a.length; i++) s += a[i]; return s; }
  function paginate() {
    pages = []; heads = []; leafPage = new Map(); boxPages = new Map();
    var chapters = COLLECT[kind]();
    var page = null, used = 0;
    function open() { if (page) page.w = used; page = { units: [], anchor: null, ch: chi }; pages.push(page); used = 0; }
    function put(u) { page.units.push(u); used += u.w; }
    var chi = -1;
    chapters.forEach(function (ch) {
      chi++;
      open();                                   // 장은 늘 새 쪽에서 시작
      page.anchor = ch.el.id ? ch.el : (ch.head && ch.head.id ? ch.head : null);
      used = (ch.head ? headWeight(ch.head) : 0) + sum((ch.extraHeads || []).map(headWeight));
      ch.groups.forEach(function (g) {
        var units = g.units.map(function (els) { return { els: els, w: sum(els.map(weight)) }; });
        if (!units.length) return;
        units[0].w += sum(g.heads.map(headWeight));  // 묶음 제목은 첫 카드와 같은 쪽에
        var total = sum(units.map(function (u) { return u.w; }));
        if (g.fixed) {                           // 단위 하나 = 한 쪽 (모의고사: 문항 2개씩)
          units.forEach(function (u) { if (page.units.length) open(); put(u); });
          return;
        }
        if (used + total <= BUDGET * STRETCH) { units.forEach(put); return; }   // 지금 쪽에 다 들어감
        if (total <= BUDGET * STRETCH && (!page.units.length || used >= BUDGET * 0.45)) { if (page.units.length) open(); units.forEach(put); return; }   // 묶음째 다음 쪽
        // 한 쪽보다 큰 묶음: 지금 쪽에 자리가 넉넉하면 한 쪽 크기까지 채우고, 나머지는 가장 긴 쪽이 가장 짧아지게 k 쪽으로 나눠요
        var i0 = 0;
        if (page.units.length && BUDGET - used >= BUDGET * 0.35) {
          while (i0 < units.length && used + units[i0].w <= BUDGET) put(units[i0++]);
        }
        var rest = units.slice(i0);
        if (!rest.length) return;
        if (page.units.length) open();
        split(rest, Math.ceil(sum(rest.map(function (u) { return u.w; })) / BUDGET)).forEach(function (chunk, ci) {
          if (ci > 0) open();
          chunk.forEach(put);
        });
      });
    });
    if (page) page.w = used;
    pages = pages.filter(function (p) { return p.units.length; });
    // 같은 장 끝에 아주 짧은 쪽이 남으면 앞 쪽에 붙여요
    for (var q = pages.length - 1; q > 0; q--) {
      var a = pages[q - 1], z = pages[q];
      if (a.ch === z.ch && (z.w < BUDGET * 0.3 || a.w < BUDGET * 0.3) && a.w + z.w <= BUDGET * 1.25) {
        a.units = a.units.concat(z.units); a.w += z.w; pages.splice(q, 1);
      }
    }
    pages.forEach(function (p, i) {
      p.leaves = [];
      p.units.forEach(function (u) { u.els.forEach(function (el) { p.leaves.push(el); leafPage.set(el, i); }); });
      if (!p.anchor) p.anchor = firstWithId(p.leaves);
      p.leaves.forEach(function (el) {
        for (var a = el.parentElement; a && a !== root && root.contains(a); a = a.parentElement) {
          var s = boxPages.get(a); if (!s) { s = {}; boxPages.set(a, s); }
          s[i] = true;
        }
      });
    });
    chapters.forEach(function (ch) {
      var first = firstPageOf(ch.el);
      var all = pagesOf(ch.el);
      [ch.head].concat(ch.extraHeads || []).forEach(function (h) { if (h) heads.push({ el: h, pages: all, first: first, mark: h === ch.head ? ch.mark : null, contHide: h === ch.head ? ch.contHide : [] }); });
      ch.groups.forEach(function (g) {
        var gp = {}, gfirst = Infinity;
        g.units.forEach(function (els) { els.forEach(function (el) { var pi = leafPage.get(el); if (pi != null) { gp[pi] = true; gfirst = Math.min(gfirst, pi); } }); });
        g.heads.forEach(function (h) { heads.push({ el: h, pages: gp, first: gfirst, mark: h, contHide: [] }); });
      });
    });
  }
  function split(units, k) {   // 이어진 단위들을 k 묶음으로: 가장 무거운 묶음이 가장 가볍게
    var n = units.length;
    k = Math.max(1, Math.min(k, n));
    var pre = [0];
    units.forEach(function (u, i) { pre.push(pre[i] + u.w); });
    var best = [], cut = [];
    for (var j = 0; j <= k; j++) { best.push([]); cut.push([]); }
    for (var i = 0; i <= n; i++) { best[1][i] = pre[i]; cut[1][i] = 0; }
    for (j = 2; j <= k; j++) {
      for (i = 0; i <= n; i++) {
        best[j][i] = Infinity;
        for (var m = j - 1; m < i; m++) {
          var v = Math.max(best[j - 1][m], pre[i] - pre[m]);
          if (v < best[j][i]) { best[j][i] = v; cut[j][i] = m; }
        }
        if (best[j][i] === Infinity) { best[j][i] = best[j - 1][i]; cut[j][i] = i; }
      }
    }
    var out = [], end = n;
    for (j = k; j >= 1; j--) { var st = cut[j][end]; out.unshift(units.slice(st, end)); end = st; }
    return out.filter(function (c) { return c.length; });
  }
  function firstWithId(els) {
    for (var i = 0; i < els.length; i++) {
      if (els[i].id) return els[i];
      var d = els[i].querySelector('[id]');
      if (d) return d;
    }
    return null;
  }
  function pagesOf(el) { var s = {}; leafPage.forEach(function (pi, leaf) { if (el.contains(leaf)) s[pi] = true; }); return s; }
  function firstPageOf(el) { var m = Infinity; leafPage.forEach(function (pi, leaf) { if (el.contains(leaf) && pi < m) m = pi; }); return m; }

  function tag(mark) {
    if (!mark || mark.querySelector(':scope > .bk-cont-tag')) return;
    var t = document.createElement('span');
    t.className = 'bk-cont-tag';
    t.textContent = '이어서';
    mark.appendChild(t);
  }

  /* ── 한 쪽 보이기 ── */
  function off(el, yes) { if (!el) return; el.classList.toggle('bk-off', !!yes); if (yes) managed.push(el); }
  function clearAll() { managed.forEach(function (el) { el.classList.remove('bk-off'); }); managed = []; }
  function show(i) {
    cur = Math.max(0, Math.min(i, pages.length - 1));
    clearAll();
    leafPage.forEach(function (pi, el) { off(el, pi !== cur); });
    boxPages.forEach(function (s, el) { off(el, !s[cur]); });
    heads.forEach(function (h) {
      var on = !!h.pages[cur], cont = on && h.first < cur;
      off(h.el, !on);
      if (h.mark) { tag(h.mark); h.mark.classList.toggle('bk-cont', cont); }
      h.contHide.forEach(function (el) { off(el, cont); });
    });
    (OPENER[kind] || []).forEach(function (s) { Array.prototype.forEach.call(document.querySelectorAll(s), function (el) { off(el, cur !== 0); }); });
    (TAIL[kind] || []).forEach(function (s) { Array.prototype.forEach.call(document.querySelectorAll(s), function (el) { off(el, cur !== pages.length - 1); }); });
    renderPagers();
    markChips();
  }

  /* ── 쪽 넘김 막대 (위: 작게, 아래: 판권 자리) ── */
  var folioNav = sheet.querySelector('.bk-folio-nav');
  var firstLink = folioNav && folioNav.querySelector('a');
  var lastLink = folioNav && folioNav.querySelector('a:last-of-type');
  var top = document.createElement('nav');
  top.className = 'bk-pager bk-pager-top';
  top.setAttribute('aria-label', '쪽 넘기기');
  var bottom = document.createElement('nav');
  bottom.className = 'bk-pager';
  bottom.setAttribute('aria-label', '쪽 넘기기');
  var afterRoot = root;
  var nx = sheet.querySelector('.next');
  if (nx && !root.contains(nx)) afterRoot = nx.closest('.wrap') || nx;   // 문제 은행·모의고사: 아래쪽 이동 묶음 다음
  root.parentNode.insertBefore(top, root);
  afterRoot.parentNode.insertBefore(bottom, afterRoot.nextSibling);
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function link(a, cls) { return a ? '<a class="bk-pg-btn ' + cls + '" href="' + esc(a.getAttribute('href')) + '">' + esc(a.textContent) + '</a>' : '<span></span>'; }
  function renderPagers() {
    var n = pages.length, no = '<span class="bk-pg-no"><b>' + (cur + 1) + '</b> / ' + n + ' 쪽</span>';
    top.innerHTML =
      '<button class="bk-pg-btn bk-pg-mini" type="button" data-go="-1" aria-label="앞 쪽"' + (cur ? '' : ' disabled') + '>‹</button>' +
      no.replace('<span class="bk-pg-no">', '<span class="bk-pg-no" aria-live="polite">') +
      '<button class="bk-pg-btn bk-pg-mini" type="button" data-go="1" aria-label="다음 쪽"' + (cur < n - 1 ? '' : ' disabled') + '>›</button>';
    bottom.innerHTML =
      (cur ? '<button class="bk-pg-btn bk-pg-prev" type="button" data-go="-1">← 앞 쪽</button>' : link(firstLink, 'bk-pg-prev')) +
      no +
      (cur < n - 1 ? '<button class="bk-pg-btn bk-pg-next bk-pg-main" type="button" data-go="1">다음 쪽 →</button>' : link(lastLink, 'bk-pg-next bk-pg-main'));
  }
  function onPager(e) {
    var b = e.target.closest('[data-go]');
    if (!b) return;
    turn(cur + parseInt(b.getAttribute('data-go'), 10), null, true);
  }
  top.addEventListener('click', onPager);
  bottom.addEventListener('click', onPager);

  /* 색인 띠: 지금 쪽에 든 칸 표시 */
  var chips = Array.prototype.slice.call(sheet.querySelectorAll('.toc a[href^="#"], .filterbar a[href^="#"]'));
  function markChips() {
    chips.forEach(function (a) {
      var t = byHash(a.getAttribute('href'));
      var on = !!t && !!pagesOf(t)[cur];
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
    var hit = -1;
    leafPage.forEach(function (pi, leaf) { if (hit < 0 && (leaf === t || leaf.contains(t))) hit = pi; });
    if (hit >= 0) return hit;
    var f = firstPageOf(t);
    if (f !== Infinity) return f;
    for (var i = 0; i < heads.length; i++) if (heads[i].el === t || heads[i].el.contains(t)) return heads[i].first;
    return sheet.contains(t) && !root.contains(t) ? 0 : -1;
  }

  /* ── 스크롤 ── */
  var html = document.documentElement;
  function instant(fn) { var b = html.style.scrollBehavior; html.style.scrollBehavior = 'auto'; fn(); html.style.scrollBehavior = b; }
  function toSheetTop() {
    var y = sheet.getBoundingClientRect().top + window.pageYOffset - 10;
    if (window.pageYOffset > y) instant(function () { window.scrollTo(0, y); });
  }
  function toTarget(t) { if (t) instant(function () { t.scrollIntoView({ block: 'start' }); }); }
  /* 앵커가 색인 띠에 가리지 않게: 띠가 두 줄로 접혀 높아지면(문제 은행 PC 83px) 스크롤 여백도 같이 늘려요 */
  var band = sheet.querySelector('.toc, .filterbar');
  var basePad = parseFloat(getComputedStyle(html).scrollPaddingTop) || 0;
  function fitPadding() {
    if (!band) return;
    var need = Math.ceil(band.getBoundingClientRect().height) + 23;
    html.style.scrollPaddingTop = need > basePad ? need + 'px' : '';
  }
  window.addEventListener('resize', fitPadding);

  /* ── 넘기기 ── */
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
  var busy = false;
  function setHash(i, t) {
    var a = t || pages[i].anchor;
    var url = location.pathname + location.search + (i === 0 && !t ? '' : a && a.id ? '#' + a.id : location.hash);
    try { history.replaceState({ bkPage: i }, '', url); } catch (e) { /* file:// 등 */ }   // 쪽을 넘겨 생긴 # 인지 표시
  }
  function turn(i, t, fromPager) {
    if (!pages.length) return;
    i = Math.max(0, Math.min(i, pages.length - 1));
    function land() {
      if (t) { var pi = pageOf(t); if (pi >= 0) i = pi; }
      show(i);
      if (t) toTarget(t); else toSheetTop();
      if (fromPager) { setHash(i, null); root.focus({ preventScroll: true }); }
    }
    if (i === cur) { if (t) toTarget(t); return; }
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

  /* 주소의 # 이 바뀌면(색인 띠·카드 링크·다른 쪽 앵커) 그 쪽을 펼치고 그 자리로. bank.js·mock.js 의 # 처리(필터 풀기·반짝임) 뒤에 이어서 돌아요 */
  window.addEventListener('hashchange', function () {
    var t = byHash(location.hash);
    var p = pageOf(t);
    if (p >= 0) turn(p, t, false);
  });

  /* 키보드 ← →: 입력칸·편집 중이 아니고, 가로로 넘기는 칸(수식·표·칩 막대) 안이 아닐 때만 */
  document.addEventListener('keydown', function (e) {
    if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
    var t = e.target;
    if (t && t.closest && t.closest('input, textarea, select, [contenteditable=""], [contenteditable="true"]')) return;
    for (var p = t; p && p !== document.body && p.nodeType === 1; p = p.parentElement) {
      if (p.scrollWidth > p.clientWidth + 1 && /auto|scroll/.test(getComputedStyle(p).overflowX)) return;
    }
    var to = cur + (e.key === 'ArrowRight' ? 1 : -1);
    if (to < 0 || to >= pages.length) return;
    e.preventDefault();
    turn(to, null, true);
  });

  /* 문제 은행: 필터로 보이는 카드가 바뀌면 다시 나눠요 (필터 칩·유형 해제는 1쪽부터, 표시 바꾸기는 지금 자리 유지) */
  var fromFilter = false;
  if (kind === 'bank') {
    document.addEventListener('click', function (e) {
      if (e.target.closest('.filterbar .chip, #type-pill button, #clear-filter')) fromFilter = true;
    }, true);
    var again = null;
    new MutationObserver(function () {
      if (again) return;
      again = window.requestAnimationFrame(function () {
        again = null;
        var keep = pages[cur] && pages[cur].leaves.filter(function (el) { return !el.hidden; })[0];
        paginate();
        if (pages.length < 2) { unpage(); return; }
        sheet.classList.add('bk-paged');
        // 처음 열 때 다른 스크립트가 필터를 풀어 앵커 카드가 보이게 된 경우(예: ?type= 과 맞지 않는 #p2-05)도 그 쪽으로
        if (!pending && !fromFilter && Date.now() - bootAt < 3000) pending = byHash(location.hash);
        var want = pending ? pageOf(pending) : -1;
        if (want >= 0) { show(want); toTarget(pending); }
        else if (fromFilter) { show(0); toSheetTop(); setHash(0, null); }
        else show(keep ? Math.max(0, pageOf(keep)) : cur);
        pending = null; fromFilter = false;
      });
    }).observe(root, { attributes: true, attributeFilter: ['hidden'], subtree: true });
  }
  var pending = null, bootAt = Date.now();
  window.addEventListener('hashchange', function () { pending = byHash(location.hash); setTimeout(function () { pending = null; }, 400); });

  function unpage() {
    clearAll();
    sheet.classList.remove('bk-paged');
    heads.forEach(function (h) { if (h.mark) h.mark.classList.remove('bk-cont'); });
  }

  /* ── 시작 ── */
  try {
    paginate();
    if (pages.length < 2) { unpage(); return; }
    root.setAttribute('tabindex', '-1');
    sheet.classList.add('bk-paged');
    fitPadding();
    var t0 = byHash(location.hash), p0 = pageOf(t0);
    show(p0 >= 0 ? p0 : 0);
    if (t0 && p0 >= 0) {
      // 쪽을 넘기다 새로고침한 경우는 그 쪽 맨 위부터, 다른 곳에서 앵커로 들어온 경우는 그 앵커 자리로
      var atStart = !!(history.state && history.state.bkPage === p0) && pages[p0].anchor === t0;
      var settle = function () { if (atStart) toSheetTop(); else toTarget(t0); };
      settle();
      window.addEventListener('load', function () { window.requestAnimationFrame(settle); });
    }
  } catch (err) {
    unpage();
    if (window.console) console.warn('쪽 넘김을 끄고 긴 한 장으로 보여요:', err);
  }
})();
