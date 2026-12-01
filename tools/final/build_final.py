"""기말고사 문제 은행·모의고사: 정답을 sympy·mpmath로 다시 계산해 확인한 뒤
assets/final-problems.js 와 assets/final-mock-problems.js 를 만든다.

중간고사 tools/build.py 와 같은 규칙(문자열 처리·검사)이고, 중간고사 생성물은 건드리지 않아요.
단계마다 120문제(PER_LEVEL)이고 단원별 문항 수(PER_CH)가 맞는지, 번호 누락 · id 중복 · 유형 키 · 단원/소단원을 확인해요.
문제 원본은 level1~4.py(1~30번)와 단원별 추가분 levelN_c12 · _c15 · _c17 · _c18 · _c19.py(31~120번)예요.

사용법 (저장소 루트에서):
    pip install sympy mpmath
    python3 tools/final/build_final.py      # 문제 은행 + 모의고사 검산 → assets/final-problems.js, assets/final-mock-problems.js
    python3 tools/final/build_final.py --partial   # 작업 중: 문제 수가 아직 120이 아닌 단계는 개수 확인을 건너뜀
    python3 tools/final/devcheck.py level3_c17     # 파일 하나만 빠르게 검산
    python3 tools/make_playbook.py --final  # 그다음 → final/playbook.html, assets/final-playbook-map.js
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

import lib  # noqa: E402
from lib import PROBLEMS, CHAPTERS, SECTIONS, TYPES, LEVELS, SKIP  # noqa: E402
for _lv in (1, 2, 3, 4):
    __import__(f"level{_lv}")                       # 1~30번
    for _ch in (12, 15, 17, 18, 19):
        __import__(f"level{_lv}_c{_ch}")            # 단원별 추가분 31~120번
import mock_sets  # noqa: E402  (tools/final/mock_sets.py)

OUT = os.path.join(ROOT, "assets", "final-problems.js")
MOCK_OUT = os.path.join(ROOT, "assets", "final-mock-problems.js")
MIGRATE = os.path.join(ROOT, "assets", "final-migrate.js")
BOOK_TITLE = "기초통신수학 II 기말고사 문제 은행"
PARTIAL = "--partial" in sys.argv
PER_LEVEL = 120  # 단계마다 문제 수
PER_CH = {12: 24, 15: 20, 17: 24, 18: 24, 19: 28}   # 단계마다 단원별 문항 수 (합 120)


# ── 문자열 처리: tools/build.py 의 fix_html · space_text · glue_math 와 같은 규칙 ──
def fix_html(text):
    """수식 안의 '<' 가 HTML 태그로 해석되지 않도록 \\lt 로 바꾼다 (<br>·<b>·<i> 는 유지)."""
    return re.sub(r"<(?!br>|/?b>|/?i>)", r"\\lt ", text)


def space_text(text):
    parts = re.split(r"(\$\$.*?\$\$|\$.*?\$)", text, flags=re.S)
    return "".join(seg if seg.startswith("$") else re.sub(r" {2,}", "&emsp;", seg) for seg in parts)


def bank_html(text):
    return space_text(fix_html(text.replace("&", "&amp;")))


def check_dollars(pid, field, text):
    if text.replace("$$", "").count("$") % 2:
        raise SystemExit(f"[{pid}] {field}: $ 짝이 맞지 않음")


def glue_math(text, max_math=20, max_tail=6):
    parts = re.split(r"(\$\$.*?\$\$|\$.*?\$)", text, flags=re.S)
    out = []
    for i, seg in enumerate(parts):
        if not seg:
            continue
        if seg.startswith("$") and not seg.startswith("$$") and i + 1 < len(parts):
            nxt = parts[i + 1]
            if len(seg) <= max_math:
                tail = re.match(r"[^\s$<&]+", nxt)
                if tail and len(tail.group(0)) <= max_tail:
                    out.append('<span class="nw">' + seg + tail.group(0) + "</span>")
                    parts[i + 1] = nxt[tail.end():]
                    continue
            else:
                punct = re.match(r"[.,:;)]+", nxt)
                if punct:
                    out.append(seg[:-1] + "\\text{" + punct.group(0) + "}$")
                    parts[i + 1] = nxt[punct.end():]
                    continue
        out.append(seg)
    return "".join(out)


def mock_html(pid, field, text):
    check_dollars(pid, field, text)
    return glue_math(space_text(fix_html(text.replace("&", "&amp;"))))


def num(pid):
    return int(pid.split("-")[1])


def check_migrate_table():
    """assets/final-migrate.js 의 옛 문제 은행 id 표가 원본(old=…)과 같은지 확인"""
    want = {p["old"]: p["id"] for p in PROBLEMS if str(p.get("old", "")).startswith("b")}
    with open(MIGRATE, encoding="utf-8") as fh:
        js = fh.read()
    m = re.search(r"var BANK = (\{.*?\});", js, re.S)
    got = json.loads(m.group(1)) if m else None
    if got != want:
        raise SystemExit(f"assets/final-migrate.js 의 BANK 표를 고쳐 주세요: {json.dumps(want, ensure_ascii=False)}")


def main():
    failed, skipped = [], []
    for p in PROBLEMS:
        if isinstance(p["check"], SKIP):
            skipped.append((p["id"], p["check"].why))
            continue
        try:
            p["check"]()
        except Exception as e:  # noqa: BLE001
            failed.append((p["id"], repr(e)))
    if failed:
        for pid, err in failed:
            print("FAIL", pid, err)
        raise SystemExit(f"{len(failed)}개 문제의 정답 확인 실패")

    ids = [p["id"] for p in PROBLEMS]
    assert len(ids) == len(set(ids)), "중복 id"
    for lv in (1, 2, 3, 4):
        nums = sorted(num(p["id"]) for p in PROBLEMS if p["lv"] == lv)
        assert nums == list(range(1, len(nums) + 1)), f"{lv}단계 번호 누락 {nums}"
        assert nums, f"{lv}단계에 문제가 없어요"
        if len(nums) != PER_LEVEL:
            if not PARTIAL:
                raise SystemExit(f"{lv}단계 문제 수 {len(nums)} (기대 {PER_LEVEL}) — 작업 중이면 --partial")
            print(f"  (작업 중) {lv}단계 {len(nums)}문제 — 개수 확인 건너뜀")
            continue
        per_ch = {c: sum(1 for p in PROBLEMS if p["lv"] == lv and p["ch"] == c) for c in CHAPTERS}
        if per_ch != PER_CH:
            raise SystemExit(f"{lv}단계 단원별 문항 수 {per_ch} (기대 {PER_CH})")
    unused = [k for k in TYPES if not any(p["type"] == k for p in PROBLEMS)]
    if os.path.exists(MIGRATE):
        check_migrate_table()

    order = sorted(CHAPTERS)
    out = []
    for p in sorted(PROBLEMS, key=lambda q: (q["lv"], num(q["id"]))):
        item = {k: p[k] for k in ("id", "lv", "ch", "sec", "type", "src", "q", "hint", "ans", "sol")}
        for f in ("q", "hint", "ans"):
            check_dollars(p["id"], f, item[f])
            item[f] = bank_html(item[f])
        for i, line in enumerate(item["sol"]):
            check_dollars(p["id"], f"sol[{i}]", line)
        item["sol"] = [bank_html(line) for line in item["sol"]]
        out.append(item)

    data = {
        "title": BOOK_TITLE,
        "chapterList": order,
        "chapters": {str(k): v for k, v in CHAPTERS.items()},
        "sections": SECTIONS,
        "types": TYPES,
        "levels": {str(k): v for k, v in LEVELS.items()},
        "problems": out,
    }
    js = ("/* 자동 생성 파일 — tools/final/ 의 원본을 고친 뒤 python3 tools/final/build_final.py 로 다시 만드세요. */\n"
          "window.CM_DATA = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(js)
    per = {lv: sum(1 for p in PROBLEMS if p["lv"] == lv) for lv in (1, 2, 3, 4)}
    print(f"기말 문제 은행: 정답 확인 {len(PROBLEMS) - len(skipped)}문제 통과 · check 생략 {len(skipped)}문제 · "
          f"단계별 {per} · 유형 {len(TYPES)}개 · {os.path.relpath(OUT, ROOT)} 작성")
    for pid, why in skipped:
        print(f"  check 생략 {pid}: {why}")
    if unused:
        print(f"  아직 문제가 없는 유형: {unused}")
    for lv in (1, 2, 3, 4):
        miss = [k for k in TYPES if not any(p["type"] == k and p["lv"] == lv for p in PROBLEMS)]
        if miss:
            print(f"  {lv}단계에 문제가 없는 유형: {miss}")
    build_mock(data)


MOCK_MINUTES = (75, 90)


def build_mock(bank):
    """기말 모의고사: 정답 검산, 세트마다 10문항 · 배점 합 100점 · 15개 주제 모두 · 권장 시간 합 75–90분인지 확인."""
    results = mock_sets.check_all()
    bad = [r for r in results if r[1] is False]
    if bad:
        for name, _, err in bad:
            print("FAIL mock", name, err)
        raise SystemExit(f"기말 모의고사 {len(bad)}문항 정답 확인 실패")
    skipped = [(name, why) for name, ok, why in results if ok is None]

    lv_of = {}   # 유형 → 문제가 있는 가장 높은 단계 ('비슷한 문제' 링크)
    for p in bank["problems"]:
        lv_of[p["type"]] = max(lv_of.get(p["type"], 0), p["lv"])
    topics = mock_sets.TOPICS
    sets = []
    for S in mock_sets.SETS:
        probs = []
        for q in S["problems"]:
            pid = f"{S['id']}-{q['id']}"
            for key in q["types"]:
                assert key in TYPES, f"{pid}: 모르는 유형 {key}"
            for tn in q["topics"]:
                assert tn in topics, f"{pid}: 모르는 주제 번호 {tn}"
            pts = [int(m) for _, txt in q["parts"] for m in re.findall(r"\[(\d+)점\]", txt)]
            assert len(pts) == len(q["parts"]) and (sum(pts) == 10 or not pts), f"{pid}: 소문항 배점 {pts} (합이 10점이어야 해요)"
            labels = [lab for lab, _ in q["parts"]] or [""]   # 소문항이 없으면 10점 한 문항
            assert labels in (["a", "b", "c", "d"][:len(labels)], [""]), f"{pid}: 소문항 이름 {labels}"
            assert [lab for lab, _ in q["answer"]] == labels, f"{pid}: 정답 칸 {[lab for lab, _ in q['answer']]} ≠ 소문항 {labels}"
            assert [lab for lab, _ in q["solution"]] == labels, f"{pid}: 풀이 칸 ≠ 소문항 {labels}"
            q["_pts"] = sum(pts) or 10
            probs.append({
                "id": q["id"], "no": q["no"], "type": q["type"], "ref": q["ref"], "mins": q["mins"],
                "topics": [[tn, topics[tn]] for tn in q["topics"]],
                "types": [[key, TYPES[key], lv_of[key]] for key in q["types"] if key in lv_of],
                "stem": mock_html(pid, "stem", q["stem"]),
                "parts": [[lab, mock_html(pid, f"part {lab}", txt)] for lab, txt in q["parts"]],
                "answer": [[lab, mock_html(pid, f"answer {lab}", txt)] for lab, txt in q["answer"]],
                "solution": [[lab, [mock_html(pid, f"sol {lab}", st) for st in steps]] for lab, steps in q["solution"]],
            })
        pids = [q["id"] for q in probs]
        assert pids == [f"q{i}" for i in range(1, 11)], f"{S['id']} 문항 번호 {pids}"
        covered = sorted({tn for q in S["problems"] for tn in q["topics"]})
        assert covered == sorted(topics), f"{S['id']} 세트에 빠진 주제: {sorted(set(topics) - set(covered))}"
        total = sum(q["_pts"] for q in S["problems"])
        assert total == 100, f"{S['id']} 세트 배점 합 {total}점 (100점이어야 해요)"
        mins = sum(q["mins"] for q in S["problems"])
        assert MOCK_MINUTES[0] <= mins <= MOCK_MINUTES[1], f"{S['id']} 세트 권장 시간 합 {mins}분"
        sets.append({"id": S["id"], "no": S["no"], "label": S["label"], "title": S["title"], "focus": S["focus"],
                     "lead": S["lead"], "mins": mins, "problems": probs})
    assert len({S["id"] for S in sets}) == len(sets), "세트 id 중복"
    assert all(not S["id"] in "abcde" for S in sets), "기말 세트 id 는 중간고사(a–e)와 달라야 해요"

    data = {"exam": "기말고사", "range": "Ch.12 · 15 · 17 – 19",
            "planNote": "문항은 교재 단원 순서(12 → 15 → 17 → 18 → 19)대로 놓았어요.",
            "topics": [[tn, name] for tn, name in sorted(topics.items())], "sets": sets}
    js = ("/* 자동 생성 파일 — tools/final/mock_sets.py 를 고친 뒤 python3 tools/final/build_final.py 로 다시 만드세요. */\n"
          "window.CM_MOCK = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
    with open(MOCK_OUT, "w", encoding="utf-8") as fh:
        fh.write(js)
    n = sum(len(S["problems"]) for S in sets)
    nparts = {S["label"]: sum(1 for q in S["problems"] if q["parts"]) for S in sets}
    print(f"  소문항으로 나눈 문항 수 {nparts} · 세트마다 배점 합 100점")
    print(f"기말 모의고사 {len(sets)}세트 · {n}문항: 정답 확인 {n - len(skipped)}문항 통과 · check 생략 {len(skipped)}문항 "
          f"(권장 {', '.join(str(S['mins']) + '분' for S in sets)}) · {os.path.relpath(MOCK_OUT, ROOT)} 작성")
    for name, why in skipped:
        print(f"  check 생략 {name}: {why}")


if __name__ == "__main__":
    main()
