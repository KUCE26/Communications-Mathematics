/* 옛 기말 페이지(2026-11 업로드판) 기록을 지금 저장 형식으로 한 번만 옮겨요.
   - 문제 은행 'engmath2_final_bank_solved_v1' (푼 문제 id 배열) → cm2.progress.v1 의 새 id 를 '맞음'으로
   - 모의고사 'cm2.final.mock.v1' ({"s1-q3": "ok"|"retry"}) → cm2.progress.v1 의 mock-fa-q3 … (A–E세트 = fa–fe)
   - 행동강령 'engmath2_final_playbook_v1' (「루틴 숙지 완료」 카드 배열) → cm2.playbook.v1 의 그 카드 메모에 한 줄
   이미 표시가 있는 문제·메모는 덮어쓰지 않아요. 옛 키는 지우지 않고 그대로 두고, 옮긴 뒤 cm2.progress.v1 안에
   'import:final-v1' 표시를 남겨 다시 옮기지 않아요. 기록은 이 브라우저에만 있고 어디로도 보내지 않아요.
   BANK 표는 tools/final/level*.py 의 old=… 와 같아야 해요(build_final.py 가 확인). */
(function () {
  if (!window.CM) return;
  var MARK = 'import:final-v1';
  var progress = CM.load();
  if (progress[MARK]) return;
  var s;
  try { s = window.localStorage; } catch (e) { return; }
  if (!s) return;
  function read(key) {
    try { var raw = s.getItem(key); return raw ? JSON.parse(raw) : null; } catch (e) { return null; }
  }

  var BANK = {"b12-1": "F1-01", "b17-1": "F1-02", "b18-1": "F1-03", "b12-2": "F2-01", "b15-1": "F2-02", "b17-2": "F2-03", "b18-2": "F2-05", "b19-1": "F2-06", "b12-3": "F3-02", "b15-2": "F3-03", "b17-3": "F3-05", "b17-4": "F3-08", "b18-3": "F3-10", "b19-2": "F3-12", "b15-3": "F4-02", "b19-3": "F4-07"};
  var PB = { pb1: 'f-12-fourier', pb2: 'f-15-transform', pb3: 'f-17-analytic', pb4: 'f-18-contour', pb5: 'f-19-laurent', pb6: 'f-19-residue' };
  var NOTE = '예전 기말 행동강령 페이지에서 「루틴 숙지 완료」로 체크했던 카드예요.';

  var bank = read('engmath2_final_bank_solved_v1');
  if (Object.prototype.toString.call(bank) === '[object Array]') {
    bank.forEach(function (id) {
      var to = BANK[id];
      if (to && !progress[to]) progress[to] = 'ok';
    });
  }

  var mock = read('cm2.final.mock.v1');
  if (mock && typeof mock === 'object') {
    for (var k in mock) {
      if (!Object.prototype.hasOwnProperty.call(mock, k)) continue;
      var m = /^s([1-5])-q([1-9]|10)$/.exec(k);
      var st = mock[k];
      if (!m || (st !== 'ok' && st !== 'retry')) continue;
      var key = 'mock-f' + 'abcde'.charAt(parseInt(m[1], 10) - 1) + '-q' + m[2];
      if (!progress[key]) progress[key] = st;
    }
  }

  var pbOld = read('engmath2_final_playbook_v1');
  if (Object.prototype.toString.call(pbOld) === '[object Array]' && pbOld.length) {
    var pb = read('cm2.playbook.v1');
    if (!pb || typeof pb !== 'object') pb = {};
    if (!pb.memo || typeof pb.memo !== 'object') pb.memo = {};
    var changed = false;
    pbOld.forEach(function (id) {
      var card = PB[id];
      if (card && !pb.memo[card]) { pb.memo[card] = NOTE; changed = true; }
    });
    if (changed) {
      try { s.setItem('cm2.playbook.v1', JSON.stringify(pb)); } catch (e) { return; }   // 못 쓰면 다음에 다시 시도
    }
  }

  progress[MARK] = 'done';
  CM.save(progress);
})();
