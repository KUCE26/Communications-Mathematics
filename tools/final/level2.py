"""기말고사 문제 은행 2단계 · 표준 — 옛 final/bank.html·final/concepts.html 에서 옮긴 문제.

문제 문장과 풀이는 옮기기만 했고, 정답 검산에서 틀린 곳만 고쳤어요(PR 설명의 「고친 내용」 표).
"""
from lib import *  # noqa: F401,F403


def _c():
    L = symbols('L', positive=True)
    m = symbols('m', integer=True, positive=True)
    assert EQ(2/L*integrate(x**2, (x, 0, L)), 2*L**2/3)
    assert EQ(2/L*integrate(x**2*cos(m*pi*x/L), (x, 0, L)), 4*L**2*(-1)**m/(m**2*pi**2))
    assert EQ(Sum((-1)**(m - 1)/m**2, (m, 1, oo)).doit(), pi**2/12)
    assert EQ(Sum(1/m**2, (m, 1, oo)).doit(), pi**2/6)
P(id="F2-01", old="b12-2", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 · 옛 기말 문제 은행 b12-2 (개념 정리 예상 문제 12-1과 같은 문제)",
  q=r"구간 $0 < x < L$ 에서 $f(x) = x^2$ 을 푸리에 코사인 급수(FCS)로 전개하고, $x=0$ 과 $x=L$ 을 대입하여 $\sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n^2}$ 과 $\sum_{n=1}^{\infty} \frac{1}{n^2}$ 의 합을 구하시오.",
  hint=r"우함수로 확장해 $p=L$ 로 계수를 구하고, 급수에 $x=0$ 과 $x=L$ 을 넣어요. 상수항은 $\frac{a_0}{2}$ 예요.",
  ans=r"$x^2\sim\frac{L^2}{3}+\frac{4L^2}{\pi^2}\sum_{n=1}^\infty\frac{(-1)^n}{n^2}\cos\frac{n\pi x}{L}$, $\ \sum_{n=1}^\infty\frac{(-1)^{n-1}}{n^2}=\frac{\pi^2}{12}$, $\ \sum_{n=1}^\infty\frac{1}{n^2}=\frac{\pi^2}{6}$",
  sol=[r"우함수 확장으로 $a_0 = \frac{2}{L}\int_0^L x^2\,dx = \frac{2L^2}{3}$ (상수항 $\frac{a_0}{2} = \frac{L^2}{3}$), $a_n = \frac{2}{L}\int_0^L x^2\cos\left(\frac{n\pi x}{L}\right)dx = \frac{4L^2}{n^2\pi^2}(-1)^n$.",
       r"따라서 $f(x) \sim \frac{L^2}{3} + \frac{4L^2}{\pi^2}\sum_{n=1}^{\infty} \frac{(-1)^n}{n^2}\cos\left(\frac{n\pi x}{L}\right)$.",
       r"• $x=0$: $0 = \frac{L^2}{3} + \frac{4L^2}{\pi^2}\sum_{n=1}^{\infty}\frac{(-1)^n}{n^2} \implies \sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n^2} = \frac{\pi^2}{12}$.",
       r"• $x=L$: $L^2 = \frac{L^2}{3} + \frac{4L^2}{\pi^2}\sum_{n=1}^{\infty}\frac{1}{n^2} \implies \sum_{n=1}^{\infty}\frac{1}{n^2} = \frac{\pi^2}{6}$."],
  check=_c)


def _c():
    a, A = symbols('a A', positive=True)
    assert EQ(integrate(exp(-a*x)*cos(A*x), (x, 0, oo), conds='none'), a/(a**2 + A**2))
    assert EQ(integrate(exp(-a*x)*sin(A*x), (x, 0, oo), conds='none'), A/(a**2 + A**2))
P(id="F2-02", old="b15-1", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 · 옛 기말 문제 은행 b15-1",
  q=r"$a > 0$ 에 대하여 $f(x) = e^{-ax}$ ($x > 0$)의 푸리에 코사인 변환 $\mathcal{F}_c\{f(x)\}$ 와 푸리에 사인 변환 $\mathcal{F}_s\{f(x)\}$ 를 구하시오.",
  hint=r"정의대로 $\int_0^\infty e^{-ax}\cos\alpha x\,dx$, $\int_0^\infty e^{-ax}\sin\alpha x\,dx$ 를 부분적분(두 번)으로 계산해요.",
  ans=r"$\mathcal F_c\{e^{-ax}\}=\dfrac{a}{a^2+\alpha^2}$, $\ \mathcal F_s\{e^{-ax}\}=\dfrac{\alpha}{a^2+\alpha^2}$",
  sol=[r"$\mathcal{F}_c\{e^{-ax}\} = \int_0^{\infty} e^{-ax}\cos(\alpha x)\,dx = \frac{a}{a^2+\alpha^2}$.",
       r"$\mathcal{F}_s\{e^{-ax}\} = \int_0^{\infty} e^{-ax}\sin(\alpha x)\,dx = \frac{\alpha}{a^2+\alpha^2}$."],
  check=_c)


def _c():
    u, v = 3*xr**2*yr**2, -6*xr**2*yr**2
    e1, e2 = diff(u, xr) - diff(v, yr), diff(u, yr) + diff(v, xr)
    assert EQ(e1 - 6*xr*yr*(yr + 2*xr), 0) and EQ(e2 - 6*xr*yr*(xr - 2*yr), 0)
    sols = solve([e1, e2], [xr, yr], dict=True)
    assert all(sd.get(xr, xr) == 0 or sd.get(yr, yr) == 0 for sd in sols)   # 축 위의 점뿐
    assert e1.subs(xr, 0) == 0 and e2.subs(xr, 0) == 0 and e1.subs(yr, 0) == 0 and e2.subs(yr, 0) == 0
P(id="F2-03", old="b17-2", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 · 옛 기말 문제 은행 b17-2 (개념 정리 예상 문제 17-2와 같은 문제)",
  q=r"$f(z) = 3x^2y^2 - i(6x^2y^2)$ 에 대하여 코시-리만(C-R) 방정식을 적용해 미분가능한 점과 해석적인 점의 집합을 구하시오.",
  hint=r"$u=3x^2y^2,\ v=-6x^2y^2$ 로 나누고 $u_x=v_y$, $u_y=-v_x$ 를 동시에 만족하는 점을 찾아요. 해석적이려면 그 점의 근방 전체에서 성립해야 해요.",
  ans=r"미분가능: $x$축과 $y$축 위의 점 ($xy=0$), 해석적인 점: 없음 (nowhere analytic)",
  sol=[r"$u = 3x^2y^2$, $v = -6x^2y^2$. $u_x = 6xy^2$, $u_y = 6x^2y$, $v_x = -12xy^2$, $v_y = -12x^2y$.",
       r"• $u_x = v_y \implies 6xy^2 = -12x^2y \implies 6xy(y+2x) = 0$.",
       r"• $u_y = -v_x \implies 6x^2y = 12xy^2 \implies 6xy(x-2y) = 0$.",
       r"두 조건을 동시에 만족하는 점은 $x=0$ (허수축) 또는 $y=0$ (실수축) 위입니다. 각 점의 열린 근방(open disk)에 C-R 방정식이 성립하지 않는 점이 있으므로 <b>해석적인 점은 없음(nowhere analytic)</b>입니다."],
  check=_c)


def _c():
    assert abs(3j - 2j) < 4 < abs(-3j - 2j)
    assert NEAR(contour(lambda w: w/(w**2 + 9), 2j, 4), complex(pi*I))
P(id="F2-04", old="ex18-1a", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 · 옛 개념 정리 예상 문제 18-1(a) ((b)는 3단계 코시 적분 공식 문제와 같아요)",
  q=r"양의 방향 원 $C: |z - 2i| = 4$에 대하여 $\displaystyle\oint_C \frac{z}{z^2 + 9}\,dz$ 를 계산하시오.",
  hint=r"특이점 $z=\pm3i$ 와 중심 $2i$ 사이의 거리를 반지름 $4$ 와 비교해 안에 있는 점만 남겨요.",
  ans=r"$\pi i$",
  sol=[r"특이점 $z = \pm 3i$ 중 중심 $2i$, 반지름 $4$ 원 내부에 있는 점은 $z = 3i$뿐입니다 ($|-3i - 2i| = 5 > 4$는 외부).",
       r"$f(z) = \frac{z}{z+3i}$로 두면 $\oint_C \frac{f(z)}{z-3i}\,dz = 2\pi i\,f(3i) = 2\pi i \cdot \frac{3i}{6i} = \mathbf{\pi i}$."],
  check=_c)


def _c():
    assert EQ(2*pi*I*((-I)**2 - 4*(-I) + 4), 2*pi*(-4 + 3*I))
    assert NEAR(contour(lambda w: (w**2 - 4*w + 4)/(w + 1j), 0, 2), complex(2*pi*(-4 + 3*I)))
P(id="F2-05", old="b18-2", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 · 옛 기말 문제 은행 b18-2",
  q=r"반시계 방향 원 $|z| = 2$ 위에서 $\oint_{|z|=2} \frac{z^2 - 4z + 4}{z + i}\,dz$ 를 계산하시오.",
  hint=r"$z_0=-i$ 가 원 안에 있는지 확인하고, 분자 $f(z)=z^2-4z+4$ 에 코시 적분 공식 $2\pi i f(z_0)$ 를 써요.",
  ans=r"$2\pi(-4+3i)$",
  sol=[r"$z_0 = -i$ 는 $|z|=2$ 내부에 있으며 $f(z) = z^2 - 4z + 4$ 는 해석적입니다.",
       r"코시 적분 공식에 의해 적분값은 $2\pi i f(-i) = 2\pi i((-i)^2 - 4(-i) + 4) = 2\pi i(3 + 4i) = 2\pi(-4 + 3i)$ 입니다."],
  check=_c)


def _c():
    f = (8*z + 1)/(z*(1 - z))
    assert EQ(f - (1/z + 9/(1 - z)), 0)
    # (a) |z|<1 의 합 1/z + 9/(1-z), (b) |z|>1 의 합 -8/z - 9 (1/z^2)/(1-1/z)
    assert EQ(-8/z - 9*(1/z**2)/(1 - 1/z) - f, 0)
    z0 = mp.mpf(3)
    assert abs(-8/z0 - 9*mp.nsum(lambda kk: z0**(-kk), [2, mp.inf]) - (8*z0 + 1)/(z0*(1 - z0))) < 1e-12
P(id="F2-06", old="b19-1", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 · 옛 기말 문제 은행 b19-1 (개념 정리 예상 문제 19-1과 같은 문제)",
  q=r"$f(z) = \frac{8z+1}{z(1-z)}$ 을 부분분수로 나눈 뒤, (a) $0 < |z| < 1$ 과 (b) $|z| > 1$ 에서 로랑 급수를 구하시오.",
  hint=r"부분분수 $\frac1z+\frac{9}{1-z}$ 로 나눈 뒤, $|z|>1$ 에서는 $\frac{1}{1-1/z}$ 꼴로 바꿔 공비의 크기가 $1$ 보다 작게 만들어요.",
  ans=r"(a) $\frac1z+9\sum_{k=0}^\infty z^k$ $\quad$ (b) $-\frac8z-9\sum_{k=2}^\infty\frac1{z^k}$",
  sol=[r"$\frac{8z+1}{z(1-z)} = \frac{1}{z} + \frac{9}{1-z}$.",
       r"• (a) $0 < |z| < 1$: $|z| < 1$ 이므로 $\frac{9}{1-z} = 9\sum_{k=0}^{\infty} z^k \implies f(z) = \frac{1}{z} + 9\sum_{k=0}^{\infty} z^k$.",
       r"• (b) $|z| > 1$: $\left|\frac{1}{z}\right| < 1$ 이므로 $\frac{9}{1-z} = -\frac{9}{z}\frac{1}{1 - 1/z} = -\sum_{k=1}^{\infty} \frac{9}{z^k}$. 따라서 $f(z) = \frac{1}{z} - \sum_{k=1}^{\infty} \frac{9}{z^k} = -\frac{8}{z} - 9\sum_{k=2}^{\infty}\frac{1}{z^k}$."],
  check=_c)
