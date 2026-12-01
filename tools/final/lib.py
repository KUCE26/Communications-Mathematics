"""기말고사 문제 은행 공통 정의: 단원·소단원·출제 유형·단계 메타데이터와 문제 등록/검증 도우미.

중간고사 tools/bank_lib.py 와 같은 형식이에요. 교재는 Dennis G. Zill, Advanced Engineering Mathematics
(Ch.12 직교함수와 푸리에 급수 · Ch.15 푸리에 적분·변환 · Ch.17 복소함수 · Ch.18 복소 적분 · Ch.19 급수와 유수).
각 문제는 P(...)로 등록하고, check 함수에서 sympy·mpmath로 정답을 다시 계산해 확인해요.
기호 계산으로 확인하기 어려운 개념형(참·거짓의 정의 판별, 증명)은 check=SKIP("이유") 로 두고 이유를 적어요.
tools/final/build_final.py 가 모든 check 를 실행한 뒤 assets/final-problems.js 를 만들어요.
"""
import mpmath as mp
from sympy import (I, Matrix, Rational as R, sqrt, pi, E, exp, log, sin, cos, tan, sinh, cosh, atan, integrate,
                   diff, simplify, symbols, limit, solve, N, sympify, oo, residue, Sum, factor, expand, apart, series,
                   re, im, factorial)

x, y, z, t, s, n, k = symbols('x y z t s n k')
xr, yr = symbols('x y', real=True)
al = symbols('alpha', real=True)
nn = symbols('nn', integer=True, positive=True)   # 푸리에 계수의 n (양의 정수)
A = symbols('A', positive=True)                   # 변환 변수 α (>0)

CHAPTERS = {
    12: {"name": "직교함수와 푸리에 급수", "range": "12.1–12.3"},
    15: {"name": "푸리에 적분과 푸리에 변환", "range": "15.3–15.4"},
    17: {"name": "복소함수", "range": "17.1–17.8"},
    18: {"name": "복소 적분", "range": "18.1–18.4"},
    19: {"name": "급수와 유수", "range": "19.1–19.6"},
}

# 소단원 이름은 교재(Zill) 절 제목을 따랐어요.
SECTIONS = {
    "12.1": "직교함수", "12.2": "푸리에 급수", "12.3": "푸리에 코사인·사인 급수",
    "15.3": "푸리에 적분", "15.4": "푸리에 변환",
    "17.1": "복소수", "17.2": "복소수의 거듭제곱과 제곱근", "17.3": "복소평면의 집합", "17.4": "복소함수",
    "17.5": "코시-리만 방정식", "17.6": "지수함수와 로그함수", "17.7": "삼각함수와 쌍곡선함수",
    "17.8": "역삼각함수와 역쌍곡선함수",
    "18.1": "복소 선적분", "18.2": "코시-구르사 정리", "18.3": "경로 무관성", "18.4": "코시 적분 공식",
    "19.1": "수열과 급수", "19.2": "테일러 급수", "19.3": "로랑 급수", "19.4": "영점과 극점",
    "19.5": "유수와 유수 정리", "19.6": "실수 적분의 계산",
}

# 출제 유형 (final/concepts.html 의 유형 카드 id="t-키" · data-type 과 같은 키)
TYPES = {
    "12-ortho": "직교성 판별·일반화된 푸리에 계수",
    "12-fs": "푸리에 급수 전개 (대칭성 활용)",
    "12-half": "반구간 전개 (FCS·FSS)·무한급수 합",
    "15-fint": "푸리에 적분 표현·특이적분 계산",
    "15-ftrans": "푸리에 변환·사인/코사인 변환 역산",
    "17-roots": "복소수 거듭제곱·n제곱근",
    "17-cr": "코시-리만 방정식·해석성 판별",
    "17-harmonic": "조화함수·조화켤레함수",
    "17-trans": "복소 지수·삼각방정식",
    "18-path": "경로 무관성·역도함수 적분",
    "18-cif": "코시 적분 공식 적용",
    "19-laurent": "환형 영역별 로랑 급수 전개",
    "19-res": "유수 계산·본질적 특이점 적분",
    "19-indent": "실수 이상적분·우회 경로(P.V.)",
}

LEVELS = {
    1: {"name": "기본", "eyebrow": "LEVEL 1 · BASIC", "title": "1단계 · 기본",
        "focus": "공식 바로 적용",
        "lead": "정의와 공식을 그대로 대입하면 풀리는 문제예요. 우함수·기함수로 푸리에 계수 줄이기, 복소수의 n제곱근, 안에 특이점이 없는 닫힌 경로의 적분처럼 시험에서 절대 놓치면 안 되는 계산을 손에 익혀요. 수업 자료(강의 슬라이드·숙제)에 나온 내용만 골랐어요."},
    2: {"name": "표준", "eyebrow": "LEVEL 2 · STANDARD", "title": "2단계 · 표준",
        "focus": "교재 예제 유형",
        "lead": "교재 예제를 숫자만 바꾼 유사 문제예요. 반구간 코사인 급수와 급수의 합, 지수함수의 푸리에 코사인·사인 변환, 코시-리만 방정식으로 미분가능한 점 찾기, 코시 적분 공식, 환형 영역의 로랑 급수처럼 시험에 그대로 나올 수 있는 유형이에요."},
    3: {"name": "응용", "eyebrow": "LEVEL 3 · APPLIED", "title": "3단계 · 응용",
        "focus": "교재 연습문제 유형",
        "lead": "교재 연습문제 수준의 여러 단계 문제와 개념 참·거짓 문제예요. 불연속점에서 급수가 수렴하는 값, 역변환으로 구하는 이상적분, 조화켤레함수로 해석함수 복원, cos z = 10 같은 복소 방정식, 고계 도함수 코시 적분 공식, 영점과 극점의 상쇄까지 연결해요."},
    4: {"name": "심화", "eyebrow": "LEVEL 4 · ADVANCED", "title": "4단계 · 심화",
        "focus": "개념을 엮는 심화",
        "lead": "개념 두세 개를 엮어야 풀리는 문제예요. 푸리에 변환의 미분 성질, 연산 성질로 구하는 사인·코사인 변환, 사인 급수로 구하는 급수의 합, 경로 안의 극점 두 개, 본질적 특이점의 로랑 급수, 상반평면 반원과 우회 경로로 구하는 실수 이상적분까지 다뤄요. 막히면 힌트 → 정답 → 풀이 순서로 열어 보세요."},
}


PROBLEMS = []


class SKIP:
    """기호 계산으로 확인하기 어려운 문제: check 를 건너뛰고 이유를 남겨요 (build_final.py 가 목록으로 보여 줘요)."""
    def __init__(self, why):
        self.why = why

    def __call__(self):
        return None


def P(**kw):
    required = ["id", "ch", "sec", "type", "src", "q", "hint", "ans", "sol", "check"]
    for key in required:
        assert key in kw, f"{kw.get('id')} missing {key}"
    assert kw["type"] in TYPES, f"{kw['id']}: unknown type {kw['type']}"
    assert kw["sec"] in SECTIONS, f"{kw['id']}: unknown sec {kw['sec']}"
    assert str(kw["ch"]) == kw["sec"].split(".")[0], f"{kw['id']}: chapter/section mismatch"
    assert kw["id"].startswith("F"), f"{kw['id']}: 기말 문제 id 는 F 로 시작해요 (중간고사 id 와 겹치지 않게)"
    kw["lv"] = int(kw["id"][1:].split("-")[0])
    PROBLEMS.append(kw)


def EQ(a, b, tol=1e-12):
    """sympy 식이 같은지 (기호적으로, 안 되면 수치적으로) 확인"""
    d = sympify(a) - sympify(b)
    try:
        if simplify(d) == 0:
            return True
    except Exception:
        pass
    try:
        return abs(complex(N(d, 40))) < tol
    except Exception:
        return False


def NEAR(a, b, tol=1e-9):
    return abs(complex(a) - complex(b)) < tol


def contour(f, c=0, r=1):
    """양의 방향 원 |z - c| = r 위의 복소 선적분 (mpmath 수치적분). f 는 복소수 → 복소수 함수."""
    c = mp.mpc(complex(c))
    g = lambda th: f(c + r * mp.expj(th)) * 1j * r * mp.expj(th)
    return complex(mp.quad(g, [0, mp.pi / 2, mp.pi, 3 * mp.pi / 2, 2 * mp.pi]))


def seg(f, a, b):
    """a 에서 b 까지 선분 위의 복소 선적분 (수치)."""
    a, b = mp.mpc(complex(a)), mp.mpc(complex(b))
    return complex(mp.quad(lambda u: f(a + (b - a) * u) * (b - a), [0, 1]))


def polygon(f, verts):
    """꼭짓점을 차례로 잇는 닫힌 꺾은선 경로 위의 복소 선적분 (수치)."""
    tot = 0
    for a, b in zip(verts, verts[1:] + verts[:1]):
        a, b = mp.mpc(complex(a)), mp.mpc(complex(b))
        tot += mp.quad(lambda u: f(a + (b - a) * u) * (b - a), [0, 1])
    return complex(tot)
