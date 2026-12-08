# -*- coding: utf-8 -*-
"""기말고사 모의고사 A–E 세트 (final/mock.html?set=1~5) — 문제 · 정답 · 풀이 원본과 sympy·mpmath 검산.

옛 final/mock.html 의 5세트 50문항을 옮겼어요(문제·정답·풀이는 그대로). 세트마다 기말 범위 15개 주제(TOPICS)를
10문항(각 10점)에 빠짐없이 담았고, 권장 시간 합이 75–90분이에요. 중간고사 tools/mock_sets.py 와 같은 형식이에요.
문항마다 id, no, type(유형 이름), ref(교재 절), mins(권장 시간), topics(주제 번호), stem, parts, answer, solution,
types(문제 은행 유형 키 — '비슷한 문제' 링크), check(검산 함수) 를 가져요. 원래 문항이 단계를 나눠 묻는 경우에만
(a)(b) 소문항으로 나누고 소문항마다 [N점] 배점(합 10점)을 적었어요. 한 번에 묻는 문항은 parts=[] 이고 10점이에요.
"""
from lib import *  # noqa: F401,F403

TOPICS = {
    1: "직교함수·푸리에 급수 계수",
    2: "반구간 전개(FCS·FSS)·급수의 합",
    3: "푸리에 적분·특이적분 계산",
    4: "푸리에(사인·코사인) 변환과 성질",
    5: "복소수 극형식·n제곱근",
    6: "코시-리만 방정식·해석성 판별",
    7: "조화함수·조화켤레함수 복원",
    8: "복소 로그·삼각·쌍곡선 방정식",
    9: "복소 선적분·경로 무관성",
    10: "코시 적분 공식(고계 도함수 포함)",
    11: "테일러·로랑 급수 (환형 영역 전개)",
    12: "고립 특이점 분류·영점과 극점의 상쇄",
    13: "유수 계산·유수 정리",
    14: "삼각함수 유리식 정적분 (단위원)",
    15: "실수 이상적분·우회 경로(P.V.)",
}

SETS = []


def Q(store, **kw):
    for key in ("id", "no", "type", "ref", "mins", "topics", "stem", "parts", "answer", "solution", "types", "check"):
        assert key in kw, f"{kw.get('id')} missing {key}"
    store.append(kw)


# ════════════════════════════════════════════════════════════════════
# A세트
# ════════════════════════════════════════════════════════════════════
SA = []


def _c():
    mm = symbols('mm', integer=True, positive=True)
    assert EQ(2/pi*integrate(x, (x, 0, pi)), pi)
    assert EQ(2/pi*integrate(x*cos(mm*x), (x, 0, pi)) - 2*((-1)**mm - 1)/(pi*mm**2), 0)
    assert EQ(Sum(1/(2*k + 1)**2, (k, 0, oo)).doit(), pi**2/8)
Q(SA, id="q1", no="1", type=r"푸리에 급수 · 무한급수 합", ref="12.2", mins=8, topics=[1, 2],
  types=['12-fs', '12-half'],
  stem=r"구간 $-\pi < x < \pi$에서 정의된 함수 $f(x) = |x|$에 대하여",
  parts=[("a", r"$f(x)$의 푸리에 급수를 구하시오. [6점]"),
         ("b", r"(a)를 이용하여 무한급수 $\displaystyle\sum_{k=0}^{\infty} \frac{1}{(2k+1)^2}$의 값을 구하시오. [4점]")],
  answer=[("a", r"$f(x) = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=0}^{\infty} \frac{\cos((2k+1)x)}{(2k+1)^2}$"),
          ("b", r"급수 합 $= \frac{\pi^2}{8}$")],
  solution=[("a", [r"$f(x)=|x|$는 우함수이므로 $b_n = 0$입니다.",
                   r"① $a_0 = \frac{2}{\pi}\int_0^\pi x\,dx = \pi \implies \frac{a_0}{2} = \frac{\pi}{2}$.",
                   r"② $a_n = \frac{2}{\pi}\int_0^\pi x\cos(nx)\,dx = \frac{2}{\pi}\left[\frac{x\sin nx}{n} + \frac{\cos nx}{n^2}\right]_0^\pi = \frac{2((-1)^n - 1)}{\pi n^2}$.",
                   r"짝수항은 $0$이고 $n=2k+1$일 때 $a_{2k+1} = -\frac{4}{\pi(2k+1)^2}$입니다."]),
            ("b", [r"③ 연속점 $x=0$을 대입하면 $0 = \frac{\pi}{2} - \frac{4}{\pi}\sum_{k=0}^{\infty}\frac{1}{(2k+1)^2} \implies \sum_{k=0}^{\infty}\frac{1}{(2k+1)^2} = \frac{\pi^2}{8}$."])],
  check=_c)


def _c():
    A = symbols('A', positive=True)
    assert EQ(integrate(cos(A*x), (x, -1, 1)), 2*sin(A)/A)
    v = mp.quadosc(lambda a: mp.sin(a)*mp.cos(a/2)/a, [0, mp.inf], period=4*mp.pi)
    assert abs(v - mp.pi/2) < 1e-9
Q(SA, id="q2", no="2", type=r"푸리에 적분 · 특이적분 계산", ref="15.3", mins=7, topics=[3],
  types=['15-fint'],
  stem=r"함수 $f(x) = \begin{cases} 1, & |x| < 1 \\ 0, & |x| > 1 \end{cases}$에 대하여",
  parts=[("a", r"$f(x)$를 푸리에 적분으로 나타내시오. [6점]"),
         ("b", r"(a)를 이용하여 $\displaystyle\int_0^{\infty} \frac{\sin\alpha \cos(\alpha/2)}{\alpha}\,d\alpha$의 값을 구하시오. [4점]")],
  answer=[("a", r"$f(x) \sim \frac{2}{\pi}\int_0^\infty \frac{\sin\alpha\cos(\alpha x)}{\alpha}\,d\alpha$"),
          ("b", r"적분값 $= \frac{\pi}{2}$")],
  solution=[("a", [r"$f(x)$는 우함수이므로 $B(\alpha)=0$이고, $A(\alpha) = 2\int_0^1 \cos(\alpha t)\,dt = \frac{2\sin\alpha}{\alpha}$입니다.",
                   r"따라서 $f(x) \sim \frac{2}{\pi}\int_0^\infty \frac{\sin\alpha\cos(\alpha x)}{\alpha}\,d\alpha$."]),
            ("b", [r"$x = \frac{1}{2}$에서 $f$는 연속이고 함숫값이 $1$이므로 $1 = \frac{2}{\pi}\int_0^\infty \frac{\sin\alpha\cos(\alpha/2)}{\alpha}\,d\alpha \implies \frac{\pi}{2}$."])],
  check=_c)


def _c():
    A = symbols('A', positive=True)
    assert EQ(integrate(exp(-2*x)*sin(A*x), (x, 0, oo), conds='none'), A/(A**2 + 4))
    for x0 in (mp.mpf(1), mp.mpf('0.6')):
        v = mp.quadosc(lambda a: a*mp.sin(a*x0)/(a*a + 4), [0, mp.inf], omega=x0)
        assert abs(v - mp.pi/2*mp.e**(-2*x0)) < 1e-8
Q(SA, id="q3", no="3", type=r"푸리에 사인 변환 역산", ref="15.4", mins=7, topics=[4],
  types=['15-ftrans'],
  stem=r"$x > 0$에서 정의된 함수 $f(x) = e^{-2x}$에 대하여",
  parts=[("a", r"푸리에 사인 변환 $\mathcal{F}_s\{f(x)\}$를 구하시오. [5점]"),
         ("b", r"역변환 공식을 이용하여 $\displaystyle\int_0^{\infty} \frac{\alpha\sin(\alpha x)}{\alpha^2 + 4}\,d\alpha$ ($x > 0$)를 계산하시오. [5점]")],
  answer=[("a", r"$\mathcal{F}_s\{e^{-2x}\} = \frac{\alpha}{\alpha^2 + 4}$"),
          ("b", r"적분값 $= \frac{\pi}{2}e^{-2x}$")],
  solution=[("a", [r"부분적분 공식에 의해 $\mathcal{F}_s\{e^{-2x}\} = \int_0^\infty e^{-2x}\sin(\alpha x)\,dx = \frac{\alpha}{\alpha^2 + 4}$입니다."]),
            ("b", [r"사인 역변환 공식 $f(x) = \frac{2}{\pi}\int_0^\infty \mathcal{F}_s\{f\}\sin(\alpha x)\,d\alpha$에 대입하면:",
                   r"$e^{-2x} = \frac{2}{\pi}\int_0^\infty \frac{\alpha}{\alpha^2 + 4}\sin(\alpha x)\,d\alpha \implies \int_0^\infty \frac{\alpha\sin(\alpha x)}{\alpha^2 + 4}\,d\alpha = \frac{\pi}{2}e^{-2x}$."])],
  check=_c)


def _c():
    for w in (sqrt(3) - I, 2*I, -sqrt(3) - I):
        assert EQ(expand(w**3), -8*I)
Q(SA, id="q4", no="4", type=r"복소수 극형식 · n제곱근", ref="17.2", mins=7, topics=[5],
  types=['17-roots'],
  stem=r"복소수 $z = -8i$의 세제곱근을 모두 구하여 직교형식($a + bi$)으로 나타내시오.",
  parts=[],
  answer=[("", r"$w_0 = \sqrt{3} - i,\quad w_1 = 2i,\quad w_2 = -\sqrt{3} - i$")],
  solution=[("", [r"$-8i = 8\left(\cos\left(-\frac{\pi}{2}\right) + i\sin\left(-\frac{\pi}{2}\right)\right)$이므로 $r^{1/3} = 2$입니다.",
                   r"$w_k = 2\left[\cos\left(\frac{-\pi/2 + 2k\pi}{3}\right) + i\sin\left(\frac{-\pi/2 + 2k\pi}{3}\right)\right]$ ($k=0,1,2$).",
                   r"• $k=0$ ($\theta = -\frac{\pi}{6}$): $2(\frac{\sqrt{3}}{2} - \frac{1}{2}i) = \sqrt{3} - i$",
                   r"• $k=1$ ($\theta = \frac{\pi}{2}$): $2i$",
                   r"• $k=2$ ($\theta = \frac{7\pi}{6}$): $2(-\frac{\sqrt{3}}{2} - \frac{1}{2}i) = -\sqrt{3} - i$"])],
  check=_c)


def _c():
    u = xr**3 - 3*xr*yr**2 + 2*yr
    v = 3*xr**2*yr - yr**3 - 2*xr + 1
    assert EQ(diff(u, xr, 2) + diff(u, yr, 2), 0)
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0) and v.subs({xr: 0, yr: 0}) == 1
Q(SA, id="q5", no="5", type=r"조화함수 · 조화켤레함수 복원", ref="17.5", mins=8, topics=[6, 7],
  types=['17-cr', '17-harmonic'],
  stem=r"실함수 $u(x,y) = x^3 - 3xy^2 + 2y$에 대하여",
  parts=[("a", r"$u$가 조화함수(harmonic function)임을 보이시오. [3점]"),
         ("b", r"$v(0,0) = 1$을 만족하는 조화켤레함수 $v(x,y)$를 구하시오. [7점]")],
  answer=[("a", r"$u_{xx} + u_{yy} = 6x - 6x = 0$이므로 조화함수"),
          ("b", r"$v(x,y) = 3x^2y - y^3 - 2x + 1$")],
  solution=[("a", [r"① $u_{xx} = 6x$, $u_{yy} = -6x \implies u_{xx} + u_{yy} = 0$이므로 조화함수입니다."]),
            ("b", [r"② 코시-리만 방정식 $v_y = u_x = 3x^2 - 3y^2$을 $y$로 적분하면 $v(x,y) = 3x^2y - y^3 + h(x)$.",
                   r"③ $v_x = 6xy + h'(x) = -u_y = 6xy - 2 \implies h'(x) = -2 \implies h(x) = -2x + C$.",
                   r"④ $v(0,0) = C = 1$이므로 $v(x,y) = 3x^2y - y^3 - 2x + 1$."])],
  check=_c)


def _c():
    for nn in (-1, 0, 1, 2):
        assert EQ(exp(2*(log(2)/2 + I*(pi/3 + nn*pi))), -1 + sqrt(3)*I)
    assert EQ(log(-exp(2)), 2 + pi*I)
Q(SA, id="q6", no="6", type=r"복소 지수·로그 방정식", ref="17.6", mins=8, topics=[8],
  types=['17-trans'],
  stem=r"다음 물음에 답하시오.",
  parts=[("a", r"복소 방정식 $e^{2z} = -1 + \sqrt{3}i$의 모든 해 $z$를 구하시오. [6점]"),
         ("b", r"주분지 로그 $\text{Ln}(-e^2)$의 값을 구하시오. [4점]")],
  answer=[("a", r"$z = \frac{1}{2}\ln 2 + i\left(\frac{\pi}{3} + n\pi\right)$ ($n \in \mathbb{Z}$)"),
          ("b", r"$2 + \pi i$")],
  solution=[("a", [r"$|-1+\sqrt{3}i| = 2$, $\text{Arg}(-1+\sqrt{3}i) = \frac{2\pi}{3}$이므로 $2z = \ln(-1+\sqrt{3}i) = \ln 2 + i\left(\frac{2\pi}{3} + 2n\pi\right)$. 양변을 $2$로 나누면 $z = \frac{1}{2}\ln 2 + i\left(\frac{\pi}{3} + n\pi\right)$."]),
            ("b", [r"$|-e^2| = e^2$, $\text{Arg}(-e^2) = \pi$이므로 $\text{Ln}(-e^2) = \ln(e^2) + i\pi = 2 + \pi i$."])],
  check=_c)


def _c():
    a, b = 1j, 1 + 1j
    v = complex(mp.quad(lambda u: (a + (b - a)*u)*mp.exp((a + (b - a)*u)**2)*(b - a), [0, 1]))
    assert NEAR(v, complex((exp(2*I) - exp(-1))/2))
    assert NEAR(contour(lambda w: mp.cos(mp.pi*w)/(w*w - 1), 0, 2), 0)
Q(SA, id="q7", no="7", type=r"경로 무관성 · 코시 적분 공식", ref="18.3–4", mins=8, topics=[9, 10],
  types=['18-path', '18-cif'],
  stem=r"다음 두 복소 선적분을 계산하시오. (단, 닫힌 경로는 양의 방향이다.)",
  parts=[("a", r"$\displaystyle\int_{i}^{1+i} z e^{z^2}\,dz$ [4점]"),
         ("b", r"$\displaystyle\oint_{|z|=2} \frac{\cos(\pi z)}{z^2 - 1}\,dz$ [6점]")],
  answer=[("a", r"$\frac{1}{2}(e^{2i} - e^{-1})$"),
          ("b", r"$0$")],
  solution=[("a", [r"$z e^{z^2}$는 전해석함수이므로 역도함수 $F(z) = \frac{1}{2}e^{z^2}$을 대입하면 $\frac{1}{2}\big(e^{(1+i)^2} - e^{i^2}\big) = \frac{1}{2}(e^{2i} - e^{-1})$."]),
            ("b", [r"특이점 $z = 1, -1$ 모두 원 $|z|=2$ 내부에 있습니다. 유수정리(또는 부분분수 CIF)에 의해:",
                   r"$\text{Res}(f, 1) = \frac{\cos\pi}{2} = -\frac{1}{2}$, $\text{Res}(f, -1) = \frac{\cos(-\pi)}{-2} = \frac{1}{2}$.",
                   r"합이 $0$이므로 적분값은 $2\pi i(-\frac{1}{2} + \frac{1}{2}) = 0$."])],
  check=_c)


def _c():
    f = 1/((z - 1)*(z - 3))
    z0 = mp.mpf(2)
    ser = -mp.nsum(lambda kk: z0**kk/3**(kk + 1), [0, mp.inf])/2 - mp.nsum(lambda kk: z0**(-kk), [1, mp.inf])/2
    assert abs(ser - complex(f.subs(z, 2))) < 1e-12
Q(SA, id="q8", no="8", type=r"로랑 급수 (환형 영역 전개)", ref="19.3", mins=9, topics=[11, 12],
  types=['19-laurent', '19-res'],
  stem=r"함수 $f(z) = \frac{1}{(z-1)(z-3)}$을 환형 영역 $1 < |z| < 3$에서 로랑 급수(Laurent series)로 전개하시오.",
  parts=[],
  answer=[("", r"$-\frac{1}{2}\sum_{k=0}^{\infty} \frac{z^k}{3^{k+1}} - \frac{1}{2}\sum_{k=1}^{\infty} \frac{1}{z^k}$")],
  solution=[("", [r"부분분수 분해: $f(z) = \frac{1}{2}\left(\frac{1}{z-3} - \frac{1}{z-1}\right)$.",
                   r"① $|z| < 3$이므로 $|z/3| < 1$: $\frac{1}{z-3} = -\frac{1}{3}\cdot\frac{1}{1 - z/3} = -\sum_{k=0}^\infty \frac{z^k}{3^{k+1}}$.",
                   r"② $|z| > 1$이므로 $|1/z| < 1$: $-\frac{1}{z-1} = -\frac{1}{z}\cdot\frac{1}{1 - 1/z} = -\sum_{k=0}^\infty \frac{1}{z^{k+1}} = -\sum_{k=1}^\infty \frac{1}{z^k}$.",
                   r"두 급수를 합치면 $-\frac{1}{2}\sum_{k=0}^\infty \frac{z^k}{3^{k+1}} - \frac{1}{2}\sum_{k=1}^\infty \frac{1}{z^k}$."])],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: (w*w + 1)/((w - 1)**2*(w + 4)), 0, 2), complex(16*pi*I/25))
Q(SA, id="q9", no="9", type=r"코시 유수정리 (2차 극점)", ref="19.5", mins=9, topics=[13],
  types=['19-res'],
  stem=r"반시계 방향 원 $C: |z| = 2$에 대하여 복소 선적분 $\displaystyle\oint_C \frac{z^2 + 1}{(z-1)^2(z+4)}\,dz$의 값을 구하시오.",
  parts=[],
  answer=[("", r"$\frac{16\pi i}{25}$")],
  solution=[("", [r"특이점 중 $z = -4$는 $|z|=2$ 외부에 있고, $z = 1$만 내부에 있는 2차 극점입니다.",
                   r"$\text{Res}(f, 1) = \lim_{z\to 1}\frac{d}{dz}\left(\frac{z^2+1}{z+4}\right) = \left.\frac{2z(z+4) - (z^2+1)}{(z+4)^2}\right|_{z=1} = \frac{10 - 2}{25} = \frac{8}{25}$.",
                   r"코시 유수정리에 의해 $\oint_C f(z)\,dz = 2\pi i \cdot \frac{8}{25} = \frac{16\pi i}{25}$."])],
  check=_c)


def _c():
    assert EQ(integrate(1/((x**2 + 1)*(x**2 + 4)), (x, -oo, oo)), pi/6)
Q(SA, id="q10", no="10", type=r"실수 유리함수 이상적분", ref="19.6", mins=10, topics=[14, 15],
  types=['19-indent'],
  stem=r"유수정리를 이용하여 실수 이상적분 $\displaystyle\int_{-\infty}^{\infty} \frac{dx}{(x^2 + 1)(x^2 + 4)}$의 값을 구하시오.",
  parts=[],
  answer=[("", r"$\frac{\pi}{6}$")],
  solution=[("", [r"상반평면($\text{Im}\,z > 0$)에 속한 단순극점은 $z = i$와 $z = 2i$입니다.",
                   r"• $\text{Res}(f, i) = \lim_{z\to i}\frac{1}{(z+i)(z^2+4)} = \frac{1}{(2i)(3)} = \frac{1}{6i}$.",
                   r"• $\text{Res}(f, 2i) = \lim_{z\to 2i}\frac{1}{(z^2+1)(z+2i)} = \frac{1}{(-3)(4i)} = -\frac{1}{12i}$.",
                   r"따라서 $\int_{-\infty}^\infty f(x)\,dx = 2\pi i\left(\frac{1}{6i} - \frac{1}{12i}\right) = 2\pi i \cdot \frac{1}{12i} = \frac{\pi}{6}$."])],
  check=_c)

SETS.append({"id": "fa", "no": 1, "label": "A", "title": "모의고사 A세트", "focus": "15개 주제 · 10문항 · 각 10점",
             "lead": "기말 범위의 15개 주제를 10문항에 모두 담은 첫 번째 세트예요. |x| 의 푸리에 급수와 급수의 합으로 시작해서 사각 펄스의 푸리에 적분, 지수함수의 사인 변환, 세제곱근, 조화켤레함수, 복소 지수·로그 방정식, 역도함수와 코시 적분 공식, 로랑 급수, 2차 극점의 유수, 상반평면 반원으로 구하는 이상적분을 다뤄요. 권장 시간 합은 시험 시간(75–90분)에 맞췄어요.",
             "problems": SA})


# ════════════════════════════════════════════════════════════════════
# B세트
# ════════════════════════════════════════════════════════════════════
SB = []


def _c():
    mm = symbols('mm', integer=True, positive=True)
    assert EQ(2/pi*integrate(sin(x), (x, 0, pi)), 4/pi)
    assert EQ(2/pi*integrate(sin(x)*cos(2*mm*x), (x, 0, pi)) + 4/(pi*(4*mm**2 - 1)), 0)
    assert EQ(Sum(1/(4*k**2 - 1), (k, 1, oo)).doit(), R(1, 2))
Q(SB, id="q1", no="1", type=r"반구간 코사인 급수 · 급수 합", ref="12.3", mins=8, topics=[1, 2],
  types=['12-fs', '12-half'],
  stem=r"구간 $0 < x < \pi$에서 $f(x) = \sin x$에 대하여",
  parts=[("a", r"$f$를 푸리에 코사인 급수(FCS)로 전개하시오. [6점]"),
         ("b", r"(a)를 이용해 $\displaystyle\sum_{k=1}^{\infty} \frac{1}{4k^2 - 1}$의 값을 구하시오. [4점]")],
  answer=[("a", r"$\sin x = \frac{2}{\pi} - \frac{4}{\pi}\sum_{k=1}^{\infty} \frac{\cos(2kx)}{4k^2 - 1}$"),
          ("b", r"급수 합 $= \frac{1}{2}$")],
  solution=[("a", [r"$a_0 = \frac{2}{\pi}\int_0^\pi \sin x\,dx = \frac{4}{\pi} \implies \frac{a_0}{2} = \frac{2}{\pi}$.",
                   r"$a_n = \frac{2}{\pi}\int_0^\pi \sin x\cos(nx)\,dx = \frac{1}{\pi}\int_0^\pi [\sin((n+1)x) - \sin((n-1)x)]\,dx$.",
                   r"$n=1$이면 $0$, $n \ge 2$일 때 $n=2k$(짝수)이면 $a_{2k} = \frac{1}{\pi}\left(\frac{2}{2k+1} - \frac{2}{2k-1}\right) = -\frac{4}{\pi(4k^2-1)}$."]),
            ("b", [r"$x=0$을 대입하면 $0 = \frac{2}{\pi} - \frac{4}{\pi}\sum_{k=1}^\infty \frac{1}{4k^2-1} \implies \sum_{k=1}^\infty \frac{1}{4k^2-1} = \frac{1}{2}$."])],
  check=_c)


def _c():
    a, A = symbols('a A', positive=True)
    assert EQ(integrate(exp(I*A*x), (x, -a, a)) - 2*sin(A*a)/A, 0)
    assert integrate(1, (x, -a, a)) == 2*a
Q(SB, id="q2", no="2", type=r"푸리에 변환 · 사각 펄스", ref="15.3–4", mins=7, topics=[3, 4],
  types=['15-fint', '15-ftrans'],
  stem=r"실수 $a > 0$에 대하여 $f(x) = \begin{cases} 1, & |x| < a \\ 0, & |x| > a \end{cases}$의 푸리에 변환 $\mathcal{F}\{f(x)\} = \int_{-\infty}^{\infty} f(x)e^{i\alpha x}\,dx$를 구하시오.",
  parts=[],
  answer=[("", r"$F(\alpha) = \frac{2\sin(\alpha a)}{\alpha}$ ($\alpha \ne 0$), $\ F(0) = 2a$")],
  solution=[("", [r"$F(\alpha) = \int_{-a}^a e^{i\alpha x}\,dx = \left[\frac{e^{i\alpha x}}{i\alpha}\right]_{-a}^a = \frac{e^{i\alpha a} - e^{-i\alpha a}}{i\alpha} = \frac{2\sin(\alpha a)}{\alpha}$."])],
  check=_c)


def _c():
    for x0 in (mp.mpf('0.5'), mp.mpf(2)):
        v = 2/mp.pi*mp.quad(lambda a: mp.e**(-a)*mp.cos(a*x0), [0, mp.inf])
        assert abs(v - 2/(mp.pi*(1 + x0**2))) < 1e-12
    v = mp.quadosc(lambda q: 2/(mp.pi*(1 + q*q))*mp.cos(mp.mpf('1.3')*q), [0, mp.inf], omega=mp.mpf('1.3'))
    assert abs(v - mp.e**mp.mpf('-1.3')) < 1e-9
Q(SB, id="q3", no="3", type=r"푸리에 코사인 역변환 적분방정식", ref="15.4", mins=8, topics=[4],
  types=['15-ftrans'],
  stem=r"모든 $\alpha > 0$에 대하여 $\displaystyle\int_0^{\infty} f(x)\cos(\alpha x)\,dx = e^{-\alpha}$를 만족하는 함수 $f(x)$ ($x > 0$)를 구하시오.",
  parts=[],
  answer=[("", r"$f(x) = \frac{2}{\pi(1 + x^2)}$")],
  solution=[("", [r"좌변이 $\mathcal{F}_c\{f(x)\} = e^{-\alpha}$이므로, 푸리에 코사인 역변환 공식을 바로 적용합니다:",
                   r"$f(x) = \frac{2}{\pi}\int_0^\infty e^{-\alpha}\cos(\alpha x)\,d\alpha = \frac{2}{\pi}\cdot\frac{1}{1 + x^2}$."])],
  check=_c)


def _c():
    v = complex(-1, 1)**1j
    assert NEAR(v, complex(N(exp(-3*pi/4)*(cos(log(sqrt(2))) + I*sin(log(sqrt(2)))), 30)))
Q(SB, id="q4", no="4", type=r"복소 거듭제곱 주값", ref="17.6", mins=8, topics=[5, 8],
  types=['17-roots', '17-trans'],
  stem=r"복소 거듭제곱 $(-1 + i)^i$의 주값(principal value)을 $a + bi$ 형태로 나타내시오.",
  parts=[],
  answer=[("", r"$e^{-3\pi/4}\left[\cos(\ln\sqrt{2}) + i\sin(\ln\sqrt{2})\right]$")],
  solution=[("", [r"주값 정의에 의해 $(-1+i)^i = e^{i\,\text{Ln}(-1+i)}$입니다.",
                   r"$|-1+i| = \sqrt{2}$, $\text{Arg}(-1+i) = \frac{3\pi}{4}$이므로 $\text{Ln}(-1+i) = \ln\sqrt{2} + i\frac{3\pi}{4}$.",
                   r"지수에 $i$를 곱하면 $-\frac{3\pi}{4} + i\ln\sqrt{2}$이므로 $e^{-3\pi/4}[\cos(\ln\sqrt{2}) + i\sin(\ln\sqrt{2})]$."])],
  check=_c)


def _c():
    u, v = xr**2, xr*yr                     # z Re z = x² + ixy
    sol = solve([diff(u, xr) - diff(v, yr), diff(u, yr) + diff(v, xr)], [xr, yr], dict=True)
    assert sol == [{xr: 0, yr: 0}]
    hh = symbols('hh', positive=True)
    assert limit((hh*hh)/hh, hh, 0) == 0 and limit((I*hh)*0/(I*hh), hh, 0) == 0   # f(h)/h = Re h → 0
Q(SB, id="q5", no="5", type=r"코시-리만 방정식 · 해석성 판별", ref="17.4", mins=8, topics=[6, 7],
  types=['17-cr', '17-harmonic'],
  stem=r"복소함수 $f(z) = z\,\text{Re}(z)$에 대하여 다음을 구하고 그 이유를 서술하시오.",
  parts=[("a", r"$f$가 미분가능한 점의 집합 [6점]"),
         ("b", r"$f$가 해석적인 점의 집합 [4점]")],
  answer=[("a", r"원점 $z = 0$에서만 미분가능 ($f'(0) = 0$)"),
          ("b", r"어디에서도 해석적이지 않음(nowhere analytic)")],
  solution=[("a", [r"$z = x + iy$로 두면 $f(z) = (x+iy)x = x^2 + ixy$, 즉 $u = x^2$, $v = xy$입니다.",
                   r"코시-리만 방정식: $u_x = 2x = v_y = x \implies x = 0$, 그리고 $u_y = 0 = -v_x = -y \implies y = 0$."]),
            ("b", [r"편도함수들이 연속이므로 오직 한 점 $z = 0$에서만 미분가능하며, $z=0$의 어떤 열린 근방에서도 미분가능하지 않으므로 nowhere analytic입니다."])],
  check=_c)


def _c():
    for nn in (-1, 0, 1):
        for sg in (1, -1):
            assert EQ(sin(pi/2 + 2*nn*pi + sg*I*log(4 + sqrt(15))), 4)
Q(SB, id="q6", no="6", type=r"복소 삼각방정식", ref="17.7", mins=8, topics=[8],
  types=['17-trans'],
  stem=r"복소 방정식 $\sin z = 4$를 만족하는 모든 복소수 $z$를 구하시오.",
  parts=[],
  answer=[("", r"$z = \frac{\pi}{2} + 2n\pi \pm i\ln(4 + \sqrt{15})$ ($n \in \mathbb{Z}$)")],
  solution=[("", [r"$\frac{e^{iz} - e^{-iz}}{2i} = 4 \implies (e^{iz})^2 - 8i e^{iz} - 1 = 0$.",
                   r"근의 공식에 의해 $e^{iz} = 4i \pm \sqrt{-16 + 1} = (4 \pm \sqrt{15})i$.",
                   r"$4 \pm \sqrt{15} > 0$이므로 편각은 $\frac{\pi}{2}$입니다.",
                   r"$iz = \ln(4 \pm \sqrt{15}) + i\left(\frac{\pi}{2} + 2n\pi\right) \implies z = \frac{\pi}{2} + 2n\pi - i\ln(4 \pm \sqrt{15})$. $(4-\sqrt{15})(4+\sqrt{15})=1$ 이므로 $z = \frac{\pi}{2} + 2n\pi \pm i\ln(4 + \sqrt{15})$."])],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: mp.exp(w*w)/(w*(w - 1)**2), 0.5, 1), complex(2*pi*I*(1 + E)))
Q(SB, id="q7", no="7", type=r"다중연결영역 · 코시 적분 공식", ref="18.4", mins=8, topics=[9, 10],
  types=['18-path', '18-cif'],
  stem=r"양의 방향 원 $C: \left|z - \frac{1}{2}\right| = 1$에 대하여 $\displaystyle\oint_C \frac{e^{z^2}}{z(z-1)^2}\,dz$의 값을 구하시오.",
  parts=[],
  answer=[("", r"$2\pi i(1 + e)$")],
  solution=[("", [r"원 $C$의 중심은 $1/2$, 반지름은 $1$이므로 $z = 0$과 $z = 1$ 모두 원 내부에 있습니다.",
                   r"• $\text{Res}(f, 0) = \lim_{z\to 0}\frac{e^{z^2}}{(z-1)^2} = 1$.",
                   r"• $\text{Res}(f, 1) = \lim_{z\to 1}\frac{d}{dz}\left(\frac{e^{z^2}}{z}\right) = \left.\frac{2z^2 e^{z^2} - e^{z^2}}{z^2}\right|_{z=1} = e$.",
                   r"따라서 적분값은 $2\pi i(1 + e)$입니다."])],
  check=_c)


def _c():
    f = sin(z)/(z**3 - pi*z**2)
    assert EQ(residue(f, z, 0), -1/pi) and limit(z*f, z, 0) == -1/pi
    assert limit(f, z, pi) == -1/pi**2 and residue(f, z, pi) == 0        # z = π 는 제거가능
Q(SB, id="q8", no="8", type=r"고립 특이점 분류 · 영점-극점 상쇄", ref="19.3–4", mins=8, topics=[12, 13],
  types=['19-res'],
  stem=r"함수 $f(z) = \frac{\sin z}{z^3 - \pi z^2}$의 모든 고립 특이점을 찾고, 각각의 특이점 유형(제거가능 특이점, $m$차 극점 등)과 유수(Residue)를 구하시오.",
  parts=[("a", r"모든 고립 특이점을 찾고, $z = 0$의 유형과 유수 [5점]"),
         ("b", r"나머지 특이점의 유형과 유수 [5점]")],
  answer=[("a", r"고립 특이점 $z = 0,\ \pi$ · $z=0$은 1차 극점, $\text{Res}(f,0) = -\frac{1}{\pi}$"),
          ("b", r"$z=\pi$는 제거가능 특이점, $\text{Res}(f,\pi) = 0$")],
  solution=[("a", [r"분모 $z^2(z-\pi) = 0$에서 후보점은 $z = 0, \pi$입니다.",
                   r"$z = 0$: 분자 $\sin z$가 $1$차 영점, 분모가 $2$차 영점이므로 상쇄되어 <b>1차 극점(simple pole)</b>입니다. $\text{Res}(f, 0) = \lim_{z\to 0}\frac{\sin z}{z(z-\pi)} = -\frac{1}{\pi}$."]),
            ("b", [r"$z = \pi$: $\lim_{z\to\pi}\frac{\sin z}{z^2(z-\pi)} = \lim_{z\to\pi}\frac{\cos z}{3z^2 - 2\pi z} = -\frac{1}{\pi^2}$(유한)이므로 <b>제거가능 특이점(removable singularity)</b>이며 유수는 $0$입니다."])],
  check=_c)


def _c():
    z0 = mp.mpf('1.5')
    ser = -1/(2*z0) - mp.nsum(lambda kk: z0**(-kk), [2, mp.inf]) - mp.nsum(lambda kk: z0**kk/2**(kk + 2), [0, mp.inf])
    assert abs(ser - 1/(z0*(z0 - 1)*(z0 - 2))) < 1e-12
Q(SB, id="q9", no="9", type=r"환형 영역 로랑 급수 전개", ref="19.3", mins=9, topics=[11],
  types=['19-laurent'],
  stem=r"함수 $f(z) = \frac{1}{z(z-1)(z-2)}$을 환형 영역 $1 < |z| < 2$에서 로랑 급수로 전개하시오.",
  parts=[],
  answer=[("", r"$-\frac{1}{2z} - \sum_{k=2}^{\infty} \frac{1}{z^k} - \sum_{k=0}^{\infty} \frac{z^k}{2^{k+2}}$")],
  solution=[("", [r"부분분수 분해: $f(z) = \frac{1}{2z} - \frac{1}{z-1} + \frac{1}{2(z-2)}$.",
                   r"• $|z| > 1$: $-\frac{1}{z-1} = -\frac{1}{z}\cdot\frac{1}{1-1/z} = -\sum_{k=1}^\infty \frac{1}{z^k}$.",
                   r"• $|z| < 2$: $\frac{1}{2(z-2)} = -\frac{1}{4}\cdot\frac{1}{1-z/2} = -\sum_{k=0}^\infty \frac{z^k}{2^{k+2}}$.",
                   r"$\frac{1}{2z}$와 $-\frac{1}{z}$를 합치면 $-\frac{1}{2z} - \sum_{k=2}^\infty \frac{1}{z^k} - \sum_{k=0}^\infty \frac{z^k}{2^{k+2}}$."])],
  check=_c)


def _c():
    v = mp.quad(lambda th: mp.cos(2*th)/(5 - 4*mp.cos(th)), [0, mp.pi, 2*mp.pi])
    assert abs(v - mp.pi/6) < 1e-12
Q(SB, id="q10", no="10", type=r"삼각함수 유리식 정적분", ref="19.6", mins=9, topics=[14, 15],
  types=['19-indent'],
  stem=r"단위원 $C: |z| = 1$ 위에서의 복소 선적분을 이용하여 정적분 $\displaystyle\int_0^{2\pi} \frac{\cos 2\theta}{5 - 4\cos\theta}\,d\theta$의 값을 구하시오.",
  parts=[],
  answer=[("", r"$\frac{\pi}{6}$")],
  solution=[("", [r"$z = e^{i\theta}$로 두면 $\cos\theta = \frac{z+z^{-1}}{2}$, $d\theta = \frac{dz}{iz}$이고 $\cos 2\theta = \text{Re}(z^2)$입니다.",
                   r"주어진 적분 $= \text{Re}\oint_{|z|=1} \frac{z^2}{5 - 2(z+z^{-1})}\frac{dz}{iz} = \text{Re}\left[-\frac{1}{i}\oint_{|z|=1}\frac{z^2}{(2z-1)(z-2)}\,dz\right]$.",
                   r"단위원 내부 극점은 $z = \frac{1}{2}$뿐이므로 $\text{Res} = \frac{(1/2)^2}{2(1/2 - 2)} = -\frac{1}{12}$.",
                   r"따라서 $\text{Re}\left[-\frac{1}{i}\cdot 2\pi i\left(-\frac{1}{12}\right)\right] = \frac{\pi}{6}$."])],
  check=_c)

SETS.append({"id": "fb", "no": 2, "label": "B", "title": "모의고사 B세트", "focus": "15개 주제 · 10문항 · 각 10점",
             "lead": "같은 15개 주제를 다른 조합으로 묶은 두 번째 세트예요. sin x 의 반구간 코사인 급수, 사각 펄스의 푸리에 변환, 코사인 변환으로 푸는 적분방정식, 복소 거듭제곱의 주값, z Re z 의 미분가능성, sin z = 2, 두 극점을 감싸는 코시 적분 공식, 특이점 분류와 유수, 세 인수 유리함수의 로랑 급수, 단위원 치환 정적분을 다뤄요. 권장 시간 합은 시험 시간(75–90분)에 맞췄어요.",
             "problems": SB})


# ════════════════════════════════════════════════════════════════════
# C세트
# ════════════════════════════════════════════════════════════════════
SC = []


def _c():
    s1 = mp.nsum(lambda nn: (-1)**nn/(nn*nn + 1), [1, mp.inf])
    assert abs(s1 - (mp.pi/(2*mp.sinh(mp.pi)) - mp.mpf(1)/2)) < 1e-12
    mm = symbols('mm', integer=True, positive=True)
    assert EQ(integrate(exp(x), (x, -pi, pi))/(2*pi), sinh(pi)/pi)
    assert EQ(integrate(exp(x)*cos(mm*x), (x, -pi, pi))/pi - 2*sinh(pi)*(-1)**mm/(pi*(mm**2 + 1)), 0)
Q(SC, id="q1", no="1", type=r"지수함수의 푸리에 급수 · 급수 합", ref="12.2", mins=8, topics=[1, 2],
  types=['12-fs', '12-half'],
  stem=r"구간 $-\pi < x < \pi$에서 $f(x) = e^x$에 대하여",
  parts=[("a", r"$f$의 푸리에 급수를 구하시오. [6점]"),
         ("b", r"(a)를 이용하여 $\displaystyle\sum_{n=1}^{\infty} \frac{(-1)^n}{n^2 + 1}$의 값을 구하시오. [4점]")],
  answer=[("a", r"$e^x = \frac{\sinh\pi}{\pi} + \frac{2\sinh\pi}{\pi}\sum_{n=1}^{\infty} \frac{(-1)^n}{n^2+1}(\cos nx - n\sin nx)$"),
          ("b", r"합 $= \frac{\pi}{2\sinh\pi} - \frac{1}{2}$")],
  solution=[("a", [r"$a_0 = \frac{1}{\pi}\int_{-\pi}^\pi e^x\,dx = \frac{e^\pi - e^{-\pi}}{\pi} = \frac{2\sinh\pi}{\pi}$.",
                   r"$a_n = \frac{1}{\pi}\int_{-\pi}^\pi e^x\cos(nx)\,dx = \frac{2(-1)^n\sinh\pi}{\pi(n^2+1)}$, $b_n = -\frac{2n(-1)^n\sinh\pi}{\pi(n^2+1)}$."]),
            ("b", [r"$x = 0$을 대입하면 $1 = \frac{\sinh\pi}{\pi} + \frac{2\sinh\pi}{\pi}\sum_{n=1}^\infty \frac{(-1)^n}{n^2+1} \implies \frac{\pi}{2\sinh\pi} - \frac{1}{2}$."])],
  check=_c)


def _c():
    a, A = symbols('a A', positive=True)
    assert EQ(2*integrate(exp(-a*x)*cos(A*x), (x, 0, oo), conds='none'), 2*a/(a**2 + A**2))
    v = 2*mp.quadosc(lambda q: mp.cos(q*mp.mpf('0.8'))/(4 + q*q), [0, mp.inf], omega=mp.mpf('0.8'))
    assert abs(v - mp.pi/2*mp.e**(-2*mp.mpf('0.8'))) < 1e-9
Q(SC, id="q2", no="2", type=r"양측 지수함수 푸리에 변환", ref="15.4", mins=8, topics=[3, 4],
  types=['15-fint', '15-ftrans'],
  stem=r"양수 $a > 0$에 대하여 $f(x) = e^{-a|x|}$ ($-\infty < x < \infty$)일 때",
  parts=[("a", r"푸리에 변환 $\mathcal{F}\{f(x)\}$를 구하시오. [5점]"),
         ("b", r"역변환을 이용하여 $\displaystyle\int_{-\infty}^{\infty} \frac{\cos(\alpha x)}{a^2 + \alpha^2}\,d\alpha$를 구하시오. [5점]")],
  answer=[("a", r"$F(\alpha) = \frac{2a}{a^2 + \alpha^2}$"),
          ("b", r"적분값 $= \frac{\pi}{a}e^{-a|x|}$")],
  solution=[("a", [r"$F(\alpha) = \int_{-\infty}^0 e^{(a+i\alpha)x}\,dx + \int_0^\infty e^{-(a-i\alpha)x}\,dx = \frac{1}{a+i\alpha} + \frac{1}{a-i\alpha} = \frac{2a}{a^2+\alpha^2}$."]),
            ("b", [r"역변환 공식 $e^{-a|x|} = \frac{1}{2\pi}\int_{-\infty}^\infty \frac{2a}{a^2+\alpha^2}e^{-i\alpha x}\,d\alpha$에서 양변의 실수부를 취하면 $\int_{-\infty}^\infty \frac{\cos(\alpha x)}{a^2+\alpha^2}\,d\alpha = \frac{\pi}{a}e^{-a|x|}$."])],
  check=_c)


def _c():
    A = symbols('A', real=True)
    f = exp(-x**2)
    F = integrate(f*exp(I*A*x), (x, -oo, oo))
    assert EQ(integrate(diff(f, x)*exp(I*A*x), (x, -oo, oo)) + I*A*F, 0)
    assert EQ(integrate(diff(f, x, 2)*exp(I*A*x), (x, -oo, oo)) + A**2*F, 0)
Q(SC, id="q3", no="3", type=r"푸리에 변환 미분 성질 (Zill 규약)", ref="15.4", mins=7, topics=[4],
  types=['15-ftrans'],
  stem=r"Zill 교재의 푸리에 변환 정의 $F(\alpha) = \int_{-\infty}^{\infty} f(x)e^{i\alpha x}\,dx$를 따를 때 ($\lim_{|x|\to\infty} f(x) = 0$ 가정), 다음을 $F(\alpha)$로 나타내시오. ($\lim_{|x|\to\infty} f'(x) = 0$ 도 가정)",
  parts=[("a", r"$\mathcal{F}\{f'(x)\}$ [5점]"),
         ("b", r"$\mathcal{F}\{f''(x)\}$ [5점]")],
  answer=[("a", r"$-i\alpha F(\alpha)$"),
          ("b", r"$-\alpha^2 F(\alpha)$")],
  solution=[("a", [r"부분적분: $\int_{-\infty}^\infty f'(x)e^{i\alpha x}\,dx = \big[f(x)e^{i\alpha x}\big]_{-\infty}^\infty - i\alpha\int_{-\infty}^\infty f(x)e^{i\alpha x}\,dx = -i\alpha F(\alpha)$."]),
            ("b", [r"(a)의 결과를 $f'$에 한 번 더 적용합니다: $\mathcal{F}\{f''(x)\} = -i\alpha\,\mathcal{F}\{f'(x)\} = (-i\alpha)^2 F(\alpha) = -\alpha^2 F(\alpha)$."])],
  check=_c)


def _c():
    u, v = log(xr**2 + yr**2), 2*atan(yr/xr)
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
    w = complex(1.3, -0.7)
    assert NEAR(2*mp.log(w), complex(N(u.subs({xr: 1.3, yr: -0.7})), N(v.subs({xr: 1.3, yr: -0.7}))))
Q(SC, id="q4", no="4", type=r"조화켤레 · 복소 함수 복원", ref="17.5", mins=8, topics=[5, 6, 7],
  types=['17-roots', '17-cr', '17-harmonic'],
  stem=r"우반평면 $x > 0$에서 정의된 조화함수 $u(x,y) = \ln(x^2 + y^2)$에 대하여",
  parts=[("a", r"조화켤레함수 $v(x,y)$를 구하시오. [4점]"),
         ("b", r"$f(z) = u + iv$를 주분지 로그 $\text{Ln}\,z$를 써서 나타내시오. [3점]"),
         ("c", r"코시-리만 방정식으로 $f$가 우반평면 $x > 0$에서 해석적임을 확인하시오. [3점]")],
  answer=[("a", r"$v(x,y) = 2\tan^{-1}\!\left(\frac{y}{x}\right) + C$"),
          ("b", r"$f(z) = 2\,\text{Ln}\,z + iC$"),
          ("c", r"$u_x = v_y = \frac{2x}{x^2+y^2}$, $\ u_y = -v_x = \frac{2y}{x^2+y^2}$가 $x > 0$ 전체에서 성립하고 편도함수가 연속 → 해석적")],
  solution=[("a", [r"$v_y = u_x = \frac{2x}{x^2+y^2}$을 $y$로 적분하면 $v = 2\tan^{-1}(y/x) + h(x)$.",
                   r"$v_x = \frac{-2y}{x^2+y^2} + h'(x) = -u_y = \frac{-2y}{x^2+y^2} \implies h'(x) = 0 \implies h(x) = C$."]),
            ("b", [r"$x>0$에서 $\text{Ln}\,z = \frac{1}{2}\ln(x^2+y^2) + i\tan^{-1}(y/x)$이므로 $f(z) = 2\,\text{Ln}\,z + iC$."]),
            ("c", [r"(a)의 $v$로 $u_x = \frac{2x}{x^2+y^2} = v_y$, $\ u_y = \frac{2y}{x^2+y^2} = -v_x$입니다.",
                   r"네 편도함수가 열린 영역 $x > 0$에서 연속이고 코시-리만 방정식이 그 영역 전체에서 성립하므로, $f$는 우반평면에서 해석적입니다."])],
  check=_c)


def _c():
    for nn in (-1, 0, 1):
        for sg in (1, -1):
            assert EQ(cosh(I*(sg*pi/3 + 2*nn*pi)), R(1, 2))
Q(SC, id="q5", no="5", type=r"복소 쌍곡선 방정식", ref="17.7", mins=7, topics=[8],
  types=['17-trans'],
  stem=r"복소 방정식 $\cosh z = \frac{1}{2}$의 모든 해 $z$를 구하시오.",
  parts=[],
  answer=[("", r"$z = i\left(\pm\frac{\pi}{3} + 2n\pi\right)$ ($n \in \mathbb{Z}$)")],
  solution=[("", [r"$\frac{e^z + e^{-z}}{2} = \frac{1}{2} \implies e^{2z} - e^z + 1 = 0 \implies e^z = \frac{1 \pm \sqrt{3}i}{2} = e^{\pm i\pi/3}$.",
                   r"따라서 $z = \ln(e^{\pm i\pi/3}) = i\left(\pm\frac{\pi}{3} + 2n\pi\right)$ ($n \in \mathbb{Z}$)."])],
  check=_c)


def _c():
    assert EQ(pi*I*diff(z**3 + 2*z, z, 2).subs(z, I), -6*pi)
    assert NEAR(contour(lambda w: (w**3 + 2*w)/(w - 1j)**3, 0, 2), complex(-6*pi))
Q(SC, id="q6", no="6", type=r"고계 코시 적분 공식", ref="18.4", mins=8, topics=[10],
  types=['18-cif'],
  stem=r"반시계 방향 원 $C: |z| = 2$에 대하여 $\displaystyle\oint_C \frac{z^3 + 2z}{(z - i)^3}\,dz$의 값을 구하시오.",
  parts=[],
  answer=[("", r"$-6\pi$")],
  solution=[("", [r"$f(z) = z^3 + 2z$는 전해석함수이고 $z_0 = i$는 $|z|=2$ 내부에 있습니다 ($n=2$).",
                   r"$f'(z) = 3z^2 + 2$, $f''(z) = 6z \implies f''(i) = 6i$.",
                   r"고계 코시 적분 공식에 의해 $\frac{2\pi i}{2!} f''(i) = \pi i(6i) = -6\pi$."])],
  check=_c)


def _c():
    tt = symbols('tt', real=True)
    assert EQ(integrate(2*exp(-I*tt)*2*I*exp(I*tt), (tt, 0, pi)), 4*pi*I)
    uu, vv = xr, -yr                        # z̄ = x - iy
    assert diff(uu, xr) - diff(vv, yr) == 2      # u_x ≠ v_y → 어디서도 미분가능하지 않음 (b)
Q(SC, id="q7", no="7", type=r"비해석 함수의 매개변수 선적분", ref="18.1–3", mins=8, topics=[9],
  types=['18-path'],
  stem=r"반원 경로 $C: z(t) = 2e^{it}$ ($0 \le t \le \pi$)에 대하여",
  parts=[("a", r"$\displaystyle\int_C \bar{z}\,dz$를 계산하시오. [6점]"),
         ("b", r"왜 복소 선적분의 기본정리(역도함수 대입)를 사용할 수 없는지 서술하시오. [4점]")],
  answer=[("a", r"$4\pi i$"),
          ("b", r"$\bar{z}$는 코시-리만 방정식을 만족하지 않아 nowhere analytic하므로 역도함수가 존재하지 않음")],
  solution=[("a", [r"매개변수화로 직접 계산하면 $\int_0^\pi (2e^{-it})(2ie^{it})\,dt = \int_0^\pi 4i\,dt = 4\pi i$."]),
            ("b", [r"$\bar{z} = x - iy$는 $u_x = 1 \ne v_y = -1$이므로 어디에서도 미분가능하지 않아 역도함수가 존재하지 않습니다."])],
  check=_c)


def _c():
    z0 = mp.mpf('4.5')
    ser = mp.nsum(lambda kk: (-1)**kk*(kk + 1)/(z0 - 2)**(kk + 2), [0, mp.inf])
    assert abs(ser - 1/(z0 - 1)**2) < 1e-12
Q(SC, id="q8", no="8", type=r"중심 이동 로랑 급수 전개", ref="19.3", mins=9, topics=[11],
  types=['19-laurent'],
  stem=r"함수 $f(z) = \frac{1}{(z-1)^2}$을 중심이 $z_0 = 2$인 영역 $|z - 2| > 1$에서 로랑 급수로 전개하시오.",
  parts=[],
  answer=[("", r"$\sum_{k=0}^{\infty} \frac{(-1)^k (k+1)}{(z-2)^{k+2}}$")],
  solution=[("", [r"$w = z - 2$ ($|w| > 1$)로 치환하면 $z - 1 = w + 1$입니다.",
                   r"$\frac{1}{(w+1)^2} = \frac{1}{w^2(1 + 1/w)^2} = \frac{1}{w^2}\sum_{k=0}^\infty (-1)^k (k+1)\left(\frac{1}{w}\right)^k = \sum_{k=0}^\infty \frac{(-1)^k (k+1)}{(z-2)^{k+2}}$."])],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: w**3*mp.exp(2/w**2), 0, 1), complex(4*pi*I))
Q(SC, id="q9", no="9", type=r"본질적 특이점 유수 계산", ref="19.5", mins=9, topics=[12, 13],
  types=['19-res'],
  stem=r"양의 방향 단위원 $C: |z| = 1$에 대하여 $\displaystyle\oint_C z^3 e^{2/z^2}\,dz$의 값을 구하시오.",
  parts=[],
  answer=[("", r"$4\pi i$")],
  solution=[("", [r"$z=0$은 본질적 특이점이므로 급수 전개로 $1/z$의 계수를 찾습니다.",
                   r"$z^3 e^{2/z^2} = z^3\left(1 + \frac{2}{z^2} + \frac{2^2}{2! z^4} + \frac{2^3}{3! z^6} + \cdots\right) = z^3 + 2z + \frac{2}{z} + \frac{4}{3z^3} + \cdots$.",
                   r"$a_{-1} = 2$이므로 적분값은 $2\pi i(2) = 4\pi i$."])],
  check=_c)


def _c():
    assert EQ(integrate(cos(2*x)/(x**2 + 9), (x, 0, oo)), pi*exp(-6)/6)
Q(SC, id="q10", no="10", type=r"푸리에형 실수 이상적분", ref="19.6", mins=9, topics=[14, 15],
  types=['19-indent'],
  stem=r"유수정리를 이용하여 이상적분 $\displaystyle\int_0^{\infty} \frac{\cos(2x)}{x^2 + 9}\,dx$의 값을 구하시오.",
  parts=[],
  answer=[("", r"$\frac{\pi e^{-6}}{6}$")],
  solution=[("", [r"우함수 성질에 의해 $\frac{1}{2}\int_{-\infty}^\infty \frac{\cos(2x)}{x^2+9}\,dx = \frac{1}{2}\text{Re}\oint_{C_R} \frac{e^{2iz}}{z^2+9}\,dz$.",
                   r"상반평면 극점은 $z = 3i$뿐이며 $\text{Res}\left(\frac{e^{2iz}}{z^2+9}, 3i\right) = \frac{e^{2i(3i)}}{6i} = \frac{e^{-6}}{6i}$.",
                   r"따라서 $\frac{1}{2}\text{Re}\left(2\pi i \cdot \frac{e^{-6}}{6i}\right) = \frac{\pi e^{-6}}{6}$."])],
  check=_c)

SETS.append({"id": "fc", "no": 3, "label": "C", "title": "모의고사 C세트", "focus": "15개 주제 · 10문항 · 각 10점",
             "lead": "15개 주제를 세 번째 조합으로 묶은 세트예요. eˣ 의 푸리에 급수, e^(−a|x|) 의 푸리에 변환, 푸리에 변환의 미분 성질, ln(x²+y²) 의 조화켤레, cosh z = 1/2, 고계 도함수 코시 적분 공식, 켤레 z̄ 의 선적분, 중심을 옮긴 로랑 급수, 본질적 특이점의 유수, cos 2x 가 들어간 이상적분을 다뤄요. 권장 시간 합은 시험 시간(75–90분)에 맞췄어요.",
             "problems": SC})


# ════════════════════════════════════════════════════════════════════
# D세트
# ════════════════════════════════════════════════════════════════════
SD = []


def _c():
    L = symbols('L', positive=True)
    mm = symbols('mm', integer=True, positive=True)
    assert EQ(2/L*integrate(sin(mm*pi*x/L), (x, 0, L)) - 2*(1 - (-1)**mm)/(mm*pi), 0)
    assert EQ(Sum((-1)**k/(2*k + 1), (k, 0, oo)).doit(), pi/4)
Q(SD, id="q1", no="1", type=r"반구간 사인 급수 · 라이프니츠 급수", ref="12.3", mins=7, topics=[1, 2],
  types=['12-fs', '12-half'],
  stem=r"구간 $0 < x < L$에서 상수함수 $f(x) = 1$에 대하여",
  parts=[("a", r"$f$를 푸리에 사인 급수(FSS)로 전개하시오. [6점]"),
         ("b", r"$x = \frac{L}{2}$를 대입해 $\displaystyle\sum_{k=0}^{\infty} \frac{(-1)^k}{2k+1}$의 값을 구하시오. [4점]")],
  answer=[("a", r"$1 = \frac{4}{\pi}\sum_{k=0}^{\infty} \frac{1}{2k+1}\sin\frac{(2k+1)\pi x}{L}$"),
          ("b", r"급수 합 $= \frac{\pi}{4}$")],
  solution=[("a", [r"$b_n = \frac{2}{L}\int_0^L \sin\frac{n\pi x}{L}\,dx = \frac{2(1 - (-1)^n)}{n\pi}$이므로 홀수항($n=2k+1$)만 남습니다.",
                   r"$1 = \frac{4}{\pi}\sum_{k=0}^\infty \frac{1}{2k+1}\sin\frac{(2k+1)\pi x}{L}$."]),
            ("b", [r"$x = L/2$를 대입하면 $\sin\frac{(2k+1)\pi}{2} = (-1)^k$이므로 $\sum_{k=0}^\infty \frac{(-1)^k}{2k+1} = \frac{\pi}{4}$."])],
  check=_c)


def _c():
    A = symbols('A', positive=True)
    assert EQ(integrate((1 - x)*cos(A*x), (x, 0, 1)) - (1 - cos(A))/A**2, 0)
    assert EQ(integrate((1 - cos(x))/x**2, (x, 0, oo)), pi/2)
Q(SD, id="q2", no="2", type=r"푸리에 코사인 적분 · 특이적분", ref="15.3", mins=8, topics=[3],
  types=['15-fint'],
  stem=r"$f(x) = \begin{cases} 1 - x, & 0 < x < 1 \\ 0, & x > 1 \end{cases}$에 대하여",
  parts=[("a", r"푸리에 코사인 적분 표현을 구하시오. [6점]"),
         ("b", r"(a)를 이용하여 $\displaystyle\int_0^{\infty} \frac{1 - \cos\alpha}{\alpha^2}\,d\alpha$의 값을 구하시오. [4점]")],
  answer=[("a", r"$f(x) = \frac{2}{\pi}\int_0^\infty \frac{1 - \cos\alpha}{\alpha^2}\cos(\alpha x)\,d\alpha$"),
          ("b", r"적분값 $= \frac{\pi}{2}$")],
  solution=[("a", [r"$A_1(\alpha) = \int_0^1 (1-x)\cos(\alpha x)\,dx = \left[\frac{(1-x)\sin(\alpha x)}{\alpha}\right]_0^1 + \frac{1}{\alpha}\int_0^1 \sin(\alpha x)\,dx = \frac{1 - \cos\alpha}{\alpha^2}$."]),
            ("b", [r"우함수 확장은 $x=0$에서 연속($f(0)=1$)이므로 $1 = \frac{2}{\pi}\int_0^\infty \frac{1-\cos\alpha}{\alpha^2}\,d\alpha \implies \frac{\pi}{2}$."])],
  check=_c)


def _c():
    Ap = symbols('Ap', positive=True)
    f = exp(-3*x)
    Fs = integrate(f*sin(Ap*x), (x, 0, oo), conds='none')
    assert EQ(Fs, Ap/(Ap**2 + 9))
    assert EQ(integrate(diff(f, x, 2)*sin(Ap*x), (x, 0, oo), conds='none'), -Ap**2*Fs + Ap*f.subs(x, 0))
Q(SD, id="q3", no="3", type=r"푸리에 사인 변환의 연산 성질", ref="15.4", mins=8, topics=[4],
  types=['15-ftrans'],
  stem=r"성질 $\mathcal{F}_s\{f''(x)\} = -\alpha^2 F(\alpha) + \alpha f(0)$ ($F(\alpha) = \mathcal{F}_s\{f(x)\} = \int_0^\infty f(x)\sin\alpha x\,dx$)를 이용하여 $f(x) = e^{-3x}$ ($x>0$)의 푸리에 사인 변환을 구하시오.",
  parts=[],
  answer=[("", r"$\mathcal{F}_s\{e^{-3x}\} = \frac{\alpha}{\alpha^2+9}$")],
  solution=[("", [r"$f''(x) = 9e^{-3x} = 9f(x)$이고 $f(0) = 1$이므로, 양변에 사인 변환을 취하면 $9F(\alpha) = -\alpha^2 F(\alpha) + \alpha$.",
                   r"$(\alpha^2+9)F(\alpha) = \alpha$이므로 $F(\alpha) = \frac{\alpha}{\alpha^2+9}$. (정의대로 적분해도 $\int_0^\infty e^{-3x}\sin\alpha x\,dx = \frac{\alpha}{\alpha^2+9}$.)"])],
  check=_c)


def _c():
    for w in (1 + I, -1 + I, -1 - I, 1 - I):
        assert expand(w**4) == -4
Q(SD, id="q4", no="4", type=r"음의 실수의 n제곱근", ref="17.2", mins=7, topics=[5],
  types=['17-roots'],
  stem=r"복소수 $z = -4$의 네제곱근을 모두 구하여 직교형식으로 나타내시오.",
  parts=[],
  answer=[("", r"$1 + i,\quad -1 + i,\quad -1 - i,\quad 1 - i$")],
  solution=[("", [r"$-4 = 4e^{i\pi}$이므로 $r^{1/4} = 4^{1/4} = \sqrt{2}$, 편각은 $\frac{\pi + 2k\pi}{4} = \frac{\pi}{4} + \frac{k\pi}{2}$ ($k=0,1,2,3$).",
                   r"따라서 $\sqrt{2}\left(\pm\frac{1}{\sqrt{2}} \pm \frac{i}{\sqrt{2}}\right) = \pm 1 \pm i$ (4개 모두)."])],
  check=_c)


def _c():
    u, v = xr**2 + yr**2 - 2*xr, 2*yr
    assert EQ(expand((xr + I*yr)*(xr - I*yr) - 2*(xr - I*yr)) - (u + I*v), 0)
    sol = solve([diff(u, xr) - diff(v, yr), diff(u, yr) + diff(v, xr)], [xr, yr], dict=True)
    assert sol == [{xr: 2, yr: 0}]
    assert (diff(u, xr) + I*diff(v, xr)).subs({xr: 2, yr: 0}) == 2
Q(SD, id="q5", no="5", type=r"절댓값 제곱이 든 함수의 해석성 증명", ref="17.4", mins=8, topics=[6, 7],
  types=['17-cr', '17-harmonic'],
  stem=r"함수 $f(z) = |z|^2 - 2\bar z$에 대하여",
  parts=[("a", r"미분가능한 점을 모두 찾고, 그 점에서 $f'(z)$를 구하시오. [5점]"),
         ("b", r"이 함수가 복소평면의 어느 영역에서도 해석적이지 않음을 코시-리만 방정식을 이용해 증명하시오. [5점]")],
  answer=[("a", r"$z = 2$에서만 미분가능, $f'(2)=2$"),
          ("b", r"열린 근방을 포함하지 않으므로 nowhere analytic")],
  solution=[("a", [r"$f(z) = x^2 + y^2 - 2(x - iy)$에서 $u = x^2 + y^2 - 2x, v = 2y$.",
                   r"C-R 방정식: $u_x = 2x - 2 = v_y = 2 \implies x=2$, $u_y = 2y = -v_x = 0 \implies y=0$.",
                   r"편도함수가 연속이므로 $z=2$에서 미분가능하고 $f'(2) = u_x + iv_x = 2$."]),
            ("b", [r"따라서 $z=2$ 한 점에서만 미분가능하며, 어떤 열린 원판 위에서도 미분가능하지 않으므로 nowhere analytic입니다."])],
  check=_c)


def _c():
    Wv = symbols('Wv')
    assert solve((Wv**2 - 1)/(I*(Wv**2 + 1)) - I, Wv) == [0]      # e^{iz} = 0 이어야 하므로 해 없음
Q(SD, id="q6", no="6", type=r"복소 삼각방정식의 해 존재성", ref="17.7", mins=8, topics=[8],
  types=['17-trans'],
  stem=r"복소 방정식 $\tan z = i$를 만족하는 복소수 $z$가 존재하지 않음을 대수적으로 증명하시오.",
  parts=[],
  answer=[("", r"$e^{2iz} = -1$이 모순으로 소거되어 $1 = -1$ (또는 $e^{iz}=0$)에 도달하므로 해 없음")],
  solution=[("", [r"$\tan z = \frac{\sin z}{\cos z} = \frac{1}{i}\frac{e^{iz} - e^{-iz}}{e^{iz} + e^{-iz}} = i$에서 양변에 $i(e^{iz} + e^{-iz})$를 곱하면:",
                   r"$e^{iz} - e^{-iz} = -(e^{iz} + e^{-iz}) \implies 2e^{iz} = 0 \implies e^{iz} = 0$.",
                   r"그러나 모든 $w \in \mathbb{C}$에 대해 $|e^w| = e^{\text{Re}\,w} > 0$이므로 해가 존재하지 않습니다."])],
  check=_c)


def _c():
    want = pi*I/5*(2*E - 2*cos(2) - sin(2))
    assert NEAR(contour(lambda w: mp.exp(w)/((w*w + 4)*(w - 1)), 0, 3), complex(N(want, 30)))
Q(SD, id="q7", no="7", type=r"다중 극점 코시 적분 공식", ref="18.4", mins=9, topics=[9, 10],
  types=['18-path', '18-cif'],
  stem=r"양의 방향 원 $C: |z| = 3$에 대하여 $\displaystyle\oint_C \frac{e^z}{(z^2 + 4)(z - 1)}\,dz$의 값을 구하시오.",
  parts=[],
  answer=[("", r"$\frac{\pi i}{5}(2e - 2\cos 2 - \sin 2)$")],
  solution=[("", [r"극점 $z = 1, 2i, -2i$ 모두 $|z|=3$ 내부에 있습니다.",
                   r"• $\text{Res}(f, 1) = \frac{e}{5}$",
                   r"• $\text{Res}(f, 2i) = \frac{e^{2i}}{(4i)(2i-1)} = \frac{e^{2i}(-2+i)}{20}$",
                   r"• $\text{Res}(f, -2i) = \frac{e^{-2i}}{(-4i)(-2i-1)} = \frac{e^{-2i}(-2-i)}{20}$",
                   r"세 유수의 합 $= \frac{e}{5} + \frac{-2(e^{2i}+e^{-2i}) + i(e^{2i}-e^{-2i})}{20} = \frac{e}{5} - \frac{2\cos 2 + \sin 2}{10}$.",
                   r"$2\pi i$를 곱하면 $\frac{\pi i}{5}(2e - 2\cos 2 - \sin 2)$."])],
  check=_c)


def _c():
    z0 = mp.mpf('1.5')
    ser = mp.nsum(lambda kk: (-1)**kk*z0**(-kk), [1, mp.inf]) + mp.nsum(lambda kk: (-1)**kk*z0**kk/2**kk, [0, mp.inf])
    assert abs(ser - z0/((z0 + 1)*(z0 + 2))) < 1e-12
Q(SD, id="q8", no="8", type=r"환형 영역 로랑 급수 전개", ref="19.3", mins=8, topics=[11],
  types=['19-laurent'],
  stem=r"함수 $f(z) = \frac{z}{(z+1)(z+2)}$를 환형 영역 $1 < |z| < 2$에서 로랑 급수로 전개하시오.",
  parts=[],
  answer=[("", r"$\sum_{k=1}^{\infty} \frac{(-1)^k}{z^k} + \sum_{k=0}^{\infty} (-1)^k \frac{z^k}{2^k}$")],
  solution=[("", [r"부분분수: $f(z) = \frac{-1}{z+1} + \frac{2}{z+2}$.",
                   r"• $|z| > 1$: $-\frac{1}{z+1} = -\frac{1}{z}\cdot\frac{1}{1+1/z} = \sum_{k=0}^\infty \frac{(-1)^{k+1}}{z^{k+1}} = \sum_{k=1}^\infty \frac{(-1)^k}{z^k}$.",
                   r"• $|z| < 2$: $\frac{2}{z+2} = \frac{1}{1+z/2} = \sum_{k=0}^\infty (-1)^k \frac{z^k}{2^k}$."])],
  check=_c)


def _c():
    assert EQ(residue(1/(z**2*sin(z)), z, 0), R(1, 6))
    assert NEAR(contour(lambda w: 1/(w*w*mp.sin(w)), 0, 2), complex(pi*I/3))
Q(SD, id="q9", no="9", type=r"고차 극점 급수 나눗셈 유수", ref="19.5", mins=9, topics=[12, 13],
  types=['19-res'],
  stem=r"양의 방향 원 $C: |z| = 2$에 대하여 $\displaystyle\oint_C \frac{1}{z^2 \sin z}\,dz$의 값을 구하시오.",
  parts=[],
  answer=[("", r"$\frac{\pi i}{3}$")],
  solution=[("", [r"$|z|=2$ 내부에서 분모가 $0$이 되는 점은 $z=0$뿐입니다 ($|\pm\pi| > 2$).",
                   r"$z^2\sin z = z^3\left(1 - \frac{z^2}{6} + \cdots\right)$이므로 $z=0$은 3차 극점입니다.",
                   r"기하급수로 역수를 취하면 $\frac{1}{z^2\sin z} = \frac{1}{z^3}\left(1 + \frac{z^2}{6} + O(z^4)\right) = \frac{1}{z^3} + \frac{1}{6z} + O(z)$.",
                   r"유수 $a_{-1} = \frac{1}{6}$이므로 적분값은 $2\pi i \cdot \frac{1}{6} = \frac{\pi i}{3}$."])],
  check=_c)


def _c():
    v = 2*mp.quadosc(lambda q: mp.sin(q)/q, [0, mp.inf], omega=1)
    assert abs(v - mp.pi) < 1e-9
    assert residue(exp(I*z)/z, z, 0) == 1                       # 작은 반원 기여 πi·Res = πi
Q(SD, id="q10", no="10", type=r"Indented Contour 디리클레 적분 유도", ref="19.6", mins=9, topics=[14, 15],
  types=['19-indent'],
  stem=r"원점 $z=0$을 작은 반원 $C_r$로 우회하는 상반평면 경로(Indented contour)와 유수정리를 이용하여 $\displaystyle\text{P.V.}\int_{-\infty}^{\infty} \frac{\sin x}{x}\,dx = \pi$임을 보이시오.",
  parts=[],
  answer=[("", r"$\text{P.V.}\int_{-\infty}^{\infty} \frac{\sin x}{x}\,dx = \pi$")],
  solution=[("", [r"$g(z) = \frac{e^{iz}}{z}$는 상반평면($\text{Im}\,z > 0$)에 특이점이 없고, 실축 위 $z = 0$에 단순극점을 가집니다.",
                   r"$\text{Res}(g, 0) = \lim_{z\to 0} z \cdot \frac{e^{iz}}{z} = 1$.",
                   r"우회 경로 정리에 의해 $\text{P.V.}\int_{-\infty}^\infty \frac{e^{ix}}{x}\,dx = \pi i\,\text{Res}(g, 0) = \pi i$.",
                   r"양변의 허수부를 취하면 $\text{P.V.}\int_{-\infty}^\infty \frac{\sin x}{x}\,dx = \pi$."])],
  check=_c)

SETS.append({"id": "fd", "no": 4, "label": "D", "title": "모의고사 D세트", "focus": "15개 주제 · 10문항 · 각 10점",
             "lead": "15개 주제를 네 번째 조합으로 묶은 세트예요. 상수함수의 사인 급수와 라이프니츠 급수, 삼각 펄스의 코사인 적분, 사인 변환의 연산 성질, −4 의 네제곱근, |z|² 의 해석성, tan z = i 의 해가 없음 보이기, 세 단순극점의 코시 적분 공식, 로랑 급수, 1/(z² sin z) 의 유수, 우회 경로로 구하는 디리클레 적분을 다뤄요. 권장 시간 합은 시험 시간(75–90분)에 맞췄어요.",
             "problems": SD})


# ════════════════════════════════════════════════════════════════════
# E세트
# ════════════════════════════════════════════════════════════════════
SE = []


def _c():
    mm = symbols('mm', integer=True, positive=True)
    assert EQ(integrate(x, (x, 0, pi))/pi, pi/2)
    assert EQ(integrate(x*cos(mm*x), (x, 0, pi))/pi - ((-1)**mm - 1)/(pi*mm**2), 0)
    assert EQ(integrate(x*sin(mm*x), (x, 0, pi))/pi - (-1)**(mm + 1)/mm, 0)
    assert (0 + 0)/2 == 0 and EQ((pi + 0)/2, pi/2)
Q(SE, id="q1", no="1", type=r"비대칭 구간함수 푸리에 급수 · 불연속점 수렴", ref="12.2", mins=8, topics=[1, 2],
  types=['12-fs', '12-half'],
  stem=r"구간 $-\pi < x < \pi$에서 $f(x) = \begin{cases} 0, & -\pi < x < 0 \\ x, & 0 < x < \pi \end{cases}$에 대하여",
  parts=[("a", r"$f$의 푸리에 급수를 구하시오. [6점]"),
         ("b", r"이 급수가 $x = 0$과 $x = \pi$에서 수렴하는 값을 각각 구하시오. [4점]")],
  answer=[("a", r"$f(x) \sim \frac{\pi}{4} + \sum_{n=1}^{\infty}\left[\frac{(-1)^n - 1}{\pi n^2}\cos nx + \frac{(-1)^{n+1}}{n}\sin nx\right]$"),
          ("b", r"$x=0$에서 $0$, $x=\pi$에서 $\frac{\pi}{2}$")],
  solution=[("a", [r"$a_0 = \frac{1}{\pi}\int_0^\pi x\,dx = \frac{\pi}{2} \implies \frac{a_0}{2} = \frac{\pi}{4}$.",
                   r"$a_n = \frac{1}{\pi}\int_0^\pi x\cos(nx)\,dx = \frac{(-1)^n - 1}{\pi n^2}$, $b_n = \frac{1}{\pi}\int_0^\pi x\sin(nx)\,dx = \frac{(-1)^{n+1}}{n}$."]),
            ("b", [r"디리클레 수렴 정리에 의해: $x=0$에서는 연속이므로 $0$, $x=\pi$에서는 좌극한 $\pi$와 우극한 $0$의 평균인 $\frac{\pi + 0}{2} = \frac{\pi}{2}$로 수렴합니다."])],
  check=_c)


def _c():
    A = symbols('A', real=True)
    assert EQ(integrate(exp(-x)*exp(I*A*x), (x, 0, oo), conds='none') - (1 + I*A)/(1 + A**2), 0)
    assert EQ(integrate(1/(1 + x**2), (x, -oo, oo)), pi)
Q(SE, id="q2", no="2", type=r"단측 지수함수 푸리에 변환", ref="15.4", mins=8, topics=[4],
  types=['15-ftrans'],
  stem=r"$f(x) = \begin{cases} e^{-x}, & x > 0 \\ 0, & x < 0 \end{cases}$에 대하여",
  parts=[("a", r"푸리에 변환 $\mathcal{F}\{f(x)\}$를 구하시오. [5점]"),
         ("b", r"$x = 0$에서의 푸리에 역변환 식을 이용해 $\displaystyle\int_{-\infty}^{\infty} \frac{d\alpha}{1 + \alpha^2}$의 값을 구하시오. [5점]")],
  answer=[("a", r"$F(\alpha) = \frac{1 + i\alpha}{1 + \alpha^2}$"),
          ("b", r"적분값 $= \pi$")],
  solution=[("a", [r"$F(\alpha) = \int_0^\infty e^{-(1 - i\alpha)x}\,dx = \frac{1}{1 - i\alpha} = \frac{1 + i\alpha}{1 + \alpha^2}$."]),
            ("b", [r"$x=0$에서 불연속 평균값은 $\frac{f(0^+)+f(0^-)}{2} = \frac{1}{2}$이므로 역변환 식에서:",
                   r"$\frac{1}{2} = \frac{1}{2\pi}\int_{-\infty}^\infty \frac{1 + i\alpha}{1 + \alpha^2}\,d\alpha \implies \int_{-\infty}^\infty \frac{d\alpha}{1 + \alpha^2} = \pi$."])],
  check=_c)


def _c():
    A = symbols('A', positive=True)
    assert EQ(integrate(sin(A*x), (x, 0, 1)) - (1 - cos(A))/A, 0)
    x0 = mp.mpf('0.5')
    v = 2/mp.pi*mp.quadosc(lambda a: (1 - mp.cos(a))/a*mp.sin(a*x0), [0, mp.inf], period=2*mp.pi/x0)
    assert abs(v - 1) < 1e-8                # (b) 역변환 식이 0<x<1 에서 1
Q(SE, id="q3", no="3", type=r"푸리에 사인 변환 · 역변환 표현", ref="15.4", mins=7, topics=[3, 4],
  types=['15-fint', '15-ftrans'],
  stem=r"$x > 0$에서 정의된 $f(x) = \begin{cases} 1, & 0 < x < 1 \\ 0, & x > 1 \end{cases}$에 대하여",
  parts=[("a", r"푸리에 사인 변환 $\mathcal{F}_s\{f(x)\}$를 구하시오. [6점]"),
         ("b", r"역변환 적분식을 쓰시오. [4점]")],
  answer=[("a", r"$\mathcal{F}_s\{f(x)\} = \frac{1 - \cos\alpha}{\alpha}$"),
          ("b", r"$f(x) \sim \frac{2}{\pi}\int_0^\infty \frac{1 - \cos\alpha}{\alpha}\sin(\alpha x)\,d\alpha$")],
  solution=[("a", [r"$\mathcal{F}_s\{f(x)\} = \int_0^1 \sin(\alpha x)\,dx = \left[-\frac{\cos(\alpha x)}{\alpha}\right]_0^1 = \frac{1 - \cos\alpha}{\alpha}$."]),
            ("b", [r"역변환 공식에 대입하면 $\frac{2}{\pi}\int_0^\infty \frac{1 - \cos\alpha}{\alpha}\sin(\alpha x)\,d\alpha$."])],
  check=_c)


def _c():
    p0 = complex(N(sqrt(2)*exp(pi/4)*(cos(log(sqrt(2)) - pi/4) + I*sin(log(sqrt(2)) - pi/4)), 30))
    assert NEAR(complex(1, -1)**complex(1, 1), p0)
    nn = 1
    v = mp.exp((1 + 1j)*(mp.log(mp.sqrt(2)) + 1j*(-mp.pi/4 + 2*nn*mp.pi)))
    assert NEAR(v, complex(mp.sqrt(2)*mp.e**(mp.pi/4 - 2*nn*mp.pi)*mp.expj(mp.log(mp.sqrt(2)) - mp.pi/4)))
Q(SE, id="q4", no="4", type=r"복소수 밑·지수 거듭제곱", ref="17.6", mins=8, topics=[5, 8],
  types=['17-roots', '17-trans'],
  stem=r"복소 거듭제곱 $(1 - i)^{1 + i}$의 모든 값을 구하고, 그중 주값(principal value)을 구하시오.",
  parts=[],
  answer=[("", r"모든 값: $\sqrt{2}\,e^{\pi/4 - 2n\pi}\,e^{i(\ln\sqrt{2} - \pi/4)}$ ($n\in\mathbb{Z}$), $\quad$ 주값($n=0$): $\sqrt{2}\,e^{\pi/4}\left[\cos\left(\ln\sqrt{2}-\frac{\pi}{4}\right) + i\sin\left(\ln\sqrt{2}-\frac{\pi}{4}\right)\right]$")],
  solution=[("", [r"$1 - i = \sqrt{2}e^{-i\pi/4}$이므로 $\ln(1-i) = \ln\sqrt{2} + i\left(-\frac{\pi}{4} + 2n\pi\right)$.",
                   r"$(1+i)\ln(1-i) = \left(\ln\sqrt{2} + \frac{\pi}{4} - 2n\pi\right) + i\left(\ln\sqrt{2} - \frac{\pi}{4} + 2n\pi\right)$.",
                   r"밑을 $e$로 취하면 $\sqrt{2}\,e^{\pi/4 - 2n\pi}\,e^{i(\ln\sqrt{2} - \pi/4)}$ ($n=0$일 때 주값)."])],
  check=_c)


def _c():
    f = sinh(xr + I*yr) + I
    assert EQ(re(expand(f, complex=True)) - sinh(xr)*cos(yr), 0) and f.subs({xr: 0, yr: 0}) == I
Q(SE, id="q5", no="5", type=r"조화켤레 · 복소 쌍곡선함수 복원", ref="17.5", mins=8, topics=[6, 7],
  types=['17-cr', '17-harmonic'],
  stem=r"조화함수 $u(x,y) = \sinh x \cos y$와 조건 $f(0) = i$를 만족하는 전해석함수 $f(z) = u(x,y) + iv(x,y)$를 구하시오.",
  parts=[],
  answer=[("", r"$f(z) = \sinh z + i$")],
  solution=[("", [r"$v_y = u_x = \cosh x \cos y \implies v = \cosh x \sin y + h(x)$.",
                   r"$v_x = \sinh x \sin y + h'(x) = -u_y = \sinh x \sin y \implies h'(x) = 0 \implies h(x) = C$.",
                   r"$f(0) = 0 + iC = i \implies C = 1$.",
                   r"$\sinh z = \sinh x\cos y + i\cosh x\sin y$이므로 $f(z) = \sinh z + i$."])],
  check=_c)


def _c():
    assert NEAR(polygon(lambda w: (w*w + 1)/(w*(w - 2)**2), [-1 - 1j, 3 - 1j, 3 + 1j, -1 + 1j]), complex(2*pi*I))
Q(SE, id="q6", no="6", type=r"직사각형 닫힌 경로 복소 적분", ref="18.4", mins=8, topics=[9, 10],
  types=['18-path', '18-cif'],
  stem=r"네 꼭짓점이 $-1-i$, $3-i$, $3+i$, $-1+i$인 양의 방향 직사각형 경로 $C$에 대하여 $\displaystyle\oint_C \frac{z^2 + 1}{z(z - 2)^2}\,dz$의 값을 구하시오.",
  parts=[],
  answer=[("", r"$2\pi i$")],
  solution=[("", [r"극점 $z = 0$과 $z = 2$ 모두 직사각형 $[-1, 3] \times [-1, 1]$ 내부에 있습니다.",
                   r"• $\text{Res}(f, 0) = \lim_{z\to 0}\frac{z^2+1}{(z-2)^2} = \frac{1}{4}$.",
                   r"• $\text{Res}(f, 2) = \lim_{z\to 2}\frac{d}{dz}\left(\frac{z^2+1}{z}\right) = \left.\frac{2z^2 - (z^2+1)}{z^2}\right|_{z=2} = \frac{3}{4}$.",
                   r"따라서 적분값은 $2\pi i\left(\frac{1}{4} + \frac{3}{4}\right) = 2\pi i$."])],
  check=_c)


def _c():
    f = (1 - cos(z))/z**4
    assert limit(z**2*f, z, 0) == R(1, 2) and residue(f, z, 0) == 0
Q(SE, id="q7", no="7", type=r"극점 차수 상쇄 · 테일러 전개 유수", ref="19.3–4", mins=8, topics=[12, 13],
  types=['19-res'],
  stem=r"함수 $f(z) = \frac{1 - \cos z}{z^4}$의 $z = 0$에서의 극점의 차수(order)와 유수 $\text{Res}(f, 0)$을 각각 구하시오.",
  parts=[],
  answer=[("", r"극점의 차수: $2$ (2차 극점), $\quad \text{Res}(f, 0) = 0$")],
  solution=[("", [r"$1 - \cos z = \frac{z^2}{2!} - \frac{z^4}{4!} + \frac{z^6}{6!} - \cdots$이므로 $z^4$으로 나누면:",
                   r"$f(z) = \frac{1}{2z^2} - \frac{1}{24} + \frac{z^2}{720} - \cdots$.",
                   r"분모의 $z^4$이 분자의 $z^2$과 약분되어 <b>차수가 2인 극점</b>이 되며, $\frac{1}{z}$ 항의 계수($a_{-1}$)가 존재하지 않으므로 $\text{Res}(f, 0) = 0$입니다."])],
  check=_c)


def _c():
    f = (z + 3)/(z*(z**2 - z - 2))
    assert EQ(apart(f, z) - (-R(3, 2)/z + R(5, 6)/(z - 2) + R(2, 3)/(z + 1)), 0)
    z0 = mp.mpf('1.5')
    ser = -mp.mpf(5)/(6*z0) + mp.mpf(2)/3*mp.nsum(lambda kk: (-1)**(kk - 1)*z0**(-kk), [2, mp.inf]) - mp.mpf(5)/12*mp.nsum(lambda kk: z0**kk/2**kk, [0, mp.inf])
    assert abs(ser - (z0 + 3)/(z0*(z0*z0 - z0 - 2))) < 1e-12
Q(SE, id="q8", no="8", type=r"3항 부분분수 로랑 급수", ref="19.3", mins=9, topics=[11],
  types=['19-laurent'],
  stem=r"함수 $f(z) = \frac{z + 3}{z(z^2 - z - 2)}$을 환형 영역 $1 < |z| < 2$에서 로랑 급수로 전개하시오.",
  parts=[],
  answer=[("", r"$-\frac{5}{6z} + \frac{2}{3}\sum_{k=2}^{\infty} \frac{(-1)^{k-1}}{z^k} - \frac{5}{12}\sum_{k=0}^{\infty} \frac{z^k}{2^k}$")],
  solution=[("", [r"부분분수 분해: $\frac{z+3}{z(z+1)(z-2)} = -\frac{3}{2z} + \frac{2}{3(z+1)} + \frac{5}{6(z-2)}$.",
                   r"• $|z| > 1$: $\frac{2}{3(z+1)} = \frac{2}{3z}\cdot\frac{1}{1+1/z} = \frac{2}{3}\sum_{k=1}^\infty \frac{(-1)^{k-1}}{z^k}$.",
                   r"• $|z| < 2$: $\frac{5}{6(z-2)} = -\frac{5}{12}\cdot\frac{1}{1-z/2} = -\frac{5}{12}\sum_{k=0}^\infty \frac{z^k}{2^k}$.",
                   r"$k=1$ 항($-\frac{3}{2z} + \frac{2}{3z} = -\frac{5}{6z}$)을 합치면 위 정답과 같습니다."])],
  check=_c)


def _c():
    assert abs(mp.quad(lambda th: 1/(13 + 5*mp.sin(th)), [0, 2*mp.pi]) - mp.pi/6) < 1e-12
Q(SE, id="q9", no="9", type=r"단위원 삼각함수 정적분", ref="19.6", mins=8, topics=[14],
  types=['19-indent'],
  stem=r"복소 선적분을 이용하여 정적분 $\displaystyle\int_0^{2\pi} \frac{d\theta}{13 + 5\sin\theta}$의 값을 구하시오.",
  parts=[],
  answer=[("", r"$\frac{\pi}{6}$")],
  solution=[("", [r"$\sin\theta = \frac{z-z^{-1}}{2i}$, $d\theta = \frac{dz}{iz}$를 대입하면 $\oint_{|z|=1} \frac{2}{5z^2 + 26iz - 5}\,dz$.",
                   r"$5z^2 + 26iz - 5 = 5\left(z + \frac{i}{5}\right)(z + 5i) = 0$에서 단위원 내부 극점은 $z = -\frac{i}{5}$뿐입니다.",
                   r"$\text{Res}\left(f, -\frac{i}{5}\right) = \frac{2}{5(-i/5 + 5i)} = \frac{2}{24i} = \frac{1}{12i}$.",
                   r"적분값 $= 2\pi i \cdot \frac{1}{12i} = \frac{\pi}{6}$."])],
  check=_c)


def _c():
    g = z*exp(I*z)/(z**2 - 4)
    tot = pi*I*(residue(g, z, 2) + residue(g, z, -2))
    assert EQ(im(expand(tot, complex=True)), pi*cos(2))
Q(SE, id="q10", no="10", type=r"다중 실축 극점 Indented Contour(P.V.)", ref="19.6", mins=9, topics=[15],
  types=['19-indent'],
  stem=r"실축 위 두 단순극점 $z = 2$와 $z = -2$를 각각 작은 반원으로 우회하는 경로(Indented contour)를 이용하여 다음 코시 주값(Cauchy Principal Value)을 구하시오.<br>$$\text{P.V.} \int_{-\infty}^{\infty} \frac{x\sin x}{x^2 - 4}\,dx$$",
  parts=[],
  answer=[("", r"$\pi \cos 2$")],
  solution=[("", [r"복소함수 $g(z) = \frac{z e^{iz}}{z^2 - 4} = \frac{z e^{iz}}{(z-2)(z+2)}$로 둡니다.",
                   r"상반평면($\text{Im}\,z > 0$)에는 극점이 없고, 실축 위에 두 단순극점 $z = 2, -2$가 존재합니다.",
                   r"• $\text{Res}(g, 2) = \frac{2e^{2i}}{4} = \frac{e^{2i}}{2}$, $\quad \text{Res}(g, -2) = \frac{-2e^{-2i}}{-4} = \frac{e^{-2i}}{2}$.",
                   r"우회 경로 정리에 의해 $\text{P.V.}\int_{-\infty}^\infty \frac{x e^{ix}}{x^2-4}\,dx = \pi i\left(\frac{e^{2i} + e^{-2i}}{2}\right) = \pi i \cos 2$.",
                   r"양변의 허수부를 취하면 $\text{P.V.}\int_{-\infty}^\infty \frac{x\sin x}{x^2-4}\,dx = \pi \cos 2$."])],
  check=_c)

SETS.append({"id": "fe", "no": 5, "label": "E", "title": "모의고사 E세트", "focus": "15개 주제 · 10문항 · 각 10점",
             "lead": "다섯 번째 세트예요. 구간마다 식이 다른 함수의 푸리에 급수와 불연속점의 값, 한쪽 지수함수의 푸리에 변환, 단위 펄스의 사인 변환, (1−i)^(1+i) 의 모든 값, sinh x cos y 로 해석함수 복원, 직사각형 경로의 적분, 극점 차수가 줄어드는 유수, 세 인수 로랑 급수, 단위원 정적분, 실축 위 극점 두 개를 우회하는 주값을 다뤄요. 권장 시간 합은 시험 시간(75–90분)에 맞췄어요.",
             "problems": SE})


def check_all():
    """모든 문항 검산: [(이름, True/False/None(생략), 오류·이유)]"""
    res = []
    for S in SETS:
        for q in S["problems"]:
            name = S["label"] + q["no"]
            if isinstance(q["check"], SKIP):
                res.append((name, None, q["check"].why))
                continue
            try:
                q["check"]()
                res.append((name, True, ""))
            except Exception as e:  # noqa: BLE001
                res.append((name, False, repr(e)))
    return res


if __name__ == "__main__":
    r = check_all()
    for name, ok, err in r:
        if ok is not True:
            print("생략" if ok is None else "FAIL", name, err)
    print(f"기말 모의고사 {len(r)}문항 중 통과 {sum(1 for _, ok, _ in r if ok)}")
