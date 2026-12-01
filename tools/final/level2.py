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


# ════════════════════════════════════════════════════════════════════
# 2단계 추가 문제 (F2-07 ~ F2-30) — 교재(Zill) 예제를 숫자만 바꾼 유사 문제
# ════════════════════════════════════════════════════════════════════

def _c():
    P0, P1, P2 = 1, x, (3*x**2 - 1)/2
    ip = lambda f, g: integrate(f*g, (x, -1, 1))
    assert ip(P0, P1) == 0 and ip(P0, P2) == 0 and ip(P1, P2) == 0
    c = [ip(x**2, Pk)/ip(Pk, Pk) for Pk in (P0, P1, P2)]
    assert c == [R(1, 3), 0, R(2, 3)] and EQ(c[0]*P0 + c[1]*P1 + c[2]*P2 - x**2, 0)
P(id="F2-07", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 예제 유형 · 새 문제",
  q=r"$\{1,\ x,\ \tfrac12(3x^2-1)\}$ 은 구간 $[-1,1]$ 에서 직교집합이다. $f(x)=x^2=c_0\cdot1+c_1x+c_2\cdot\tfrac12(3x^2-1)$ 의 계수 $c_0,\ c_1,\ c_2$ 를 구하시오.",
  hint=r"일반화된 푸리에 계수 $c_k=\dfrac{(f,\phi_k)}{\|\phi_k\|^2}$ 를 써요. 각 내적은 $[-1,1]$ 위의 적분이에요.",
  ans=r"$c_0=\dfrac13,\ \ c_1=0,\ \ c_2=\dfrac23$",
  sol=[r"$c_0=\frac{\int_{-1}^1x^2dx}{\int_{-1}^11\,dx}=\frac{2/3}{2}=\frac13$, $\ c_1=\frac{\int x^3dx}{\int x^2dx}=0$",
       r"$(x^2,\phi_2)=\int_{-1}^1x^2\cdot\frac{3x^2-1}{2}dx=\frac4{15}$, $\ \|\phi_2\|^2=\int_{-1}^1\frac{(3x^2-1)^2}{4}dx=\frac25$ → $c_2=\frac23$",
       r"확인: $\frac13+\frac23\cdot\frac{3x^2-1}{2}=x^2$"],
  check=_c)


def _c():
    assert EQ(integrate(x**2, (x, -pi, pi))/pi, 2*pi**2/3)
    assert EQ(2/pi*integrate(x**2*cos(nn*x), (x, 0, pi)), 4*(-1)**nn/nn**2)
    assert EQ(Sum(1/k**2, (k, 1, oo)).doit(), pi**2/6)
P(id="F2-08", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 예제 유형 · 새 문제",
  q=r"$f(x)=x^2\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하고, $x=\pi$ 를 대입해 $\displaystyle\sum_{n=1}^\infty\frac1{n^2}$ 의 값을 구하시오.",
  hint=r"우함수라 $b_n=0$. $a_n=\frac2\pi\int_0^\pi x^2\cos nx\,dx$ 는 부분적분 두 번. $x=\pi$ 에서 주기 확장한 함수는 연속이에요.",
  ans=r"$x^2\sim\dfrac{\pi^2}3+4\sum_{n=1}^\infty\dfrac{(-1)^n}{n^2}\cos nx$, $\ \sum\dfrac1{n^2}=\dfrac{\pi^2}6$",
  sol=[r"$a_0=\frac1\pi\int_{-\pi}^\pi x^2dx=\frac{2\pi^2}3$ → 상수항 $\frac{\pi^2}3$, $\ a_n=\frac2\pi\int_0^\pi x^2\cos nx\,dx=\frac{4(-1)^n}{n^2}$",
       r"$x=\pi$: $\pi^2=\frac{\pi^2}3+4\sum\frac{(-1)^n\cos n\pi}{n^2}=\frac{\pi^2}{3}+4\sum\frac1{n^2}$ → $\sum\frac1{n^2}=\frac{\pi^2}6$"],
  check=_c)


def _c():
    assert integrate(2 - x, (x, 0, 2))/2 == 1
    assert EQ(integrate((2 - x)*cos(nn*pi*x/2), (x, 0, 2))/2, 2*(1 - (-1)**nn)/(nn**2*pi**2))
    assert EQ(integrate((2 - x)*sin(nn*pi*x/2), (x, 0, 2))/2, 2/(nn*pi))
P(id="F2-09", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 예제 1 유형 (숫자 바꿈) · 새 문제",
  q=r"$f(x)=\begin{cases}0,&-2<x<0\\2-x,&0\le x<2\end{cases}$ 의 푸리에 급수를 구하시오. ($p=2$)",
  hint=r"$a_0=\frac12\int_0^2(2-x)dx$, $a_n=\frac12\int_0^2(2-x)\cos\frac{n\pi x}{2}dx$, $b_n=\frac12\int_0^2(2-x)\sin\frac{n\pi x}2dx$ 를 부분적분으로 구해요.",
  ans=r"$f(x)\sim\dfrac12+\sum_{n=1}^\infty\left[\dfrac{2(1-(-1)^n)}{n^2\pi^2}\cos\dfrac{n\pi x}2+\dfrac{2}{n\pi}\sin\dfrac{n\pi x}2\right]$",
  sol=[r"$a_0=\frac12\int_0^2(2-x)dx=1$ → 상수항 $\frac12$",
       r"$a_n=\frac12\int_0^2(2-x)\cos\frac{n\pi x}2dx=\frac{2(1-(-1)^n)}{n^2\pi^2}$",
       r"$b_n=\frac12\int_0^2(2-x)\sin\frac{n\pi x}2dx=\frac{2}{n\pi}$"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate((pi - x)*sin(nn*x), (x, 0, pi)), 2/nn)
P(id="F2-10", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 예제 유형 · 새 문제",
  q=r"$f(x)=\pi-x\ (0<x<\pi)$ 를 푸리에 사인 급수로 전개하시오.",
  hint=r"기함수로 확장, $p=\pi$: $b_n=\frac2\pi\int_0^\pi(\pi-x)\sin nx\,dx$.",
  ans=r"$\pi-x\sim2\sum_{n=1}^\infty\dfrac{\sin nx}{n}$",
  sol=[r"$b_n=\frac2\pi\left[-\frac{(\pi-x)\cos nx}{n}\right]_0^\pi-\frac{2}{n\pi}\int_0^\pi\cos nx\,dx=\frac2\pi\cdot\frac\pi n=\frac2n$",
       r"$\pi-x\sim\sum_{n=1}^\infty\frac2n\sin nx$"],
  check=_c)


def _c():
    assert EQ(2*integrate(x**2*sin(nn*pi*x), (x, 0, 1)), 2*(-1)**(nn + 1)/(nn*pi) + 4*((-1)**nn - 1)/(nn**3*pi**3))
P(id="F2-11", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 예제 유형 · 새 문제",
  q=r"$f(x)=x^2\ (0<x<1)$ 을 푸리에 사인 급수로 전개할 때 계수 $b_n$ 을 구하시오.",
  hint=r"$p=1$: $b_n=2\int_0^1x^2\sin n\pi x\,dx$ 를 부분적분 두 번으로 구해요.",
  ans=r"$b_n=\dfrac{2(-1)^{n+1}}{n\pi}+\dfrac{4\left((-1)^n-1\right)}{n^3\pi^3}$",
  sol=[r"$\int_0^1x^2\sin n\pi x\,dx=\left[-\frac{x^2\cos n\pi x}{n\pi}\right]_0^1+\frac{2}{n\pi}\int_0^1x\cos n\pi x\,dx$",
       r"$=\frac{(-1)^{n+1}}{n\pi}+\frac{2}{n\pi}\cdot\frac{(-1)^n-1}{n^2\pi^2}$",
       r"$b_n=2\times(\text{위 값})=\frac{2(-1)^{n+1}}{n\pi}+\frac{4((-1)^n-1)}{n^3\pi^3}$"],
  check=_c)


def _c():
    assert EQ(integrate(cos(A*x), (x, -2, 2)), 2*sin(2*A)/A)
    v = 2/mp.pi*mp.quadosc(lambda a: mp.sin(2*a)*mp.cos(2*a)/a, [0, mp.inf], period=mp.pi)
    assert abs(v - mp.mpf(1)/2) < 1e-9
P(id="F2-12", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 예제 1 유형 (숫자 바꿈) · 새 문제",
  q=r"$f(x)=\begin{cases}1,&|x|<2\\0,&|x|>2\end{cases}$ 를 푸리에 적분으로 나타내고, 그 적분이 $x=2$ 에서 수렴하는 값을 구하시오.",
  hint=r"우함수라 $B(\alpha)=0$, $A(\alpha)=\int_{-2}^2\cos\alpha x\,dx$. 불연속점에서는 좌·우극한의 평균이에요.",
  ans=r"$f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{\sin2\alpha\cos\alpha x}{\alpha}\,d\alpha$, $\ x=2$ 에서 $\dfrac12$",
  sol=[r"$A(\alpha)=\int_{-2}^2\cos\alpha x\,dx=\frac{2\sin2\alpha}{\alpha}$, $\ B(\alpha)=0$",
       r"$f(x)=\frac1\pi\int_0^\infty\frac{2\sin2\alpha}{\alpha}\cos\alpha x\,d\alpha$",
       r"$x=2$ 는 불연속점 → $\frac{f(2^-)+f(2^+)}{2}=\frac{1+0}{2}=\frac12$"],
  check=_c)


def _c():
    assert EQ(integrate(exp(-x)*sin(A*x), (x, 0, oo), conds='none'), A/(1 + A**2))
    v = mp.quadosc(lambda a: a*mp.sin(a)/(1 + a*a), [0, mp.inf], omega=1)
    assert abs(v - mp.pi/2*mp.e**-1) < 1e-9
P(id="F2-13", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 예제 유형 · 새 문제",
  q=r"$f(x)=e^{-x}\ (x>0)$ 의 푸리에 사인 적분 표현을 구하고, 이를 이용해 $\displaystyle\int_0^\infty\frac{\alpha\sin\alpha}{1+\alpha^2}\,d\alpha$ 를 구하시오.",
  hint=r"사인 적분: $f(x)=\frac2\pi\int_0^\infty B(\alpha)\sin\alpha x\,d\alpha$, $B(\alpha)=\int_0^\infty e^{-x}\sin\alpha x\,dx$. 그다음 $x=1$ 을 넣어요.",
  ans=r"$e^{-x}=\dfrac2\pi\displaystyle\int_0^\infty\frac{\alpha\sin\alpha x}{1+\alpha^2}d\alpha\ (x>0)$, $\ \displaystyle\int_0^\infty\frac{\alpha\sin\alpha}{1+\alpha^2}d\alpha=\frac{\pi}{2e}$",
  sol=[r"$B(\alpha)=\int_0^\infty e^{-x}\sin\alpha x\,dx=\frac{\alpha}{1+\alpha^2}$",
       r"$e^{-x}=\frac2\pi\int_0^\infty\frac{\alpha\sin\alpha x}{1+\alpha^2}d\alpha$, $\ x=1$: $e^{-1}=\frac2\pi\int_0^\infty\frac{\alpha\sin\alpha}{1+\alpha^2}d\alpha$ → $\frac{\pi}{2e}$"],
  check=_c)


def _c():
    assert EQ(2*integrate(exp(-x)*cos(A*x), (x, 0, oo), conds='none'), 2/(1 + A**2))
    assert EQ(integrate(2/(1 + x**2), (x, -oo, oo))/(2*pi), 1)
P(id="F2-14", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 예제 유형 · 새 문제",
  q=r"$f(x)=e^{-|x|}$ 의 푸리에 변환 $F(\alpha)=\int_{-\infty}^\infty f(x)e^{i\alpha x}dx$ 를 구하고, 역변환 식 $f(x)=\frac1{2\pi}\int_{-\infty}^\infty F(\alpha)e^{-i\alpha x}d\alpha$ 에 $x=0$ 을 넣어 $\displaystyle\int_{-\infty}^\infty\frac{d\alpha}{1+\alpha^2}$ 를 구하시오.",
  hint=r"우함수라 $F(\alpha)=2\int_0^\infty e^{-x}\cos\alpha x\,dx$. $f(0)=1$ 이에요.",
  ans=r"$F(\alpha)=\dfrac{2}{1+\alpha^2}$, $\ \displaystyle\int_{-\infty}^\infty\frac{d\alpha}{1+\alpha^2}=\pi$",
  sol=[r"$F(\alpha)=2\int_0^\infty e^{-x}\cos\alpha x\,dx=\frac{2}{1+\alpha^2}$",
       r"$x=0$: $1=\frac{1}{2\pi}\int_{-\infty}^\infty\frac{2}{1+\alpha^2}d\alpha$ → $\int_{-\infty}^\infty\frac{d\alpha}{1+\alpha^2}=\pi$"],
  check=_c)


def _c():
    assert EQ(integrate(cos(A*x), (x, 0, 1)), sin(A)/A)
    x0 = mp.mpf('0.4')
    v = mp.quadosc(lambda a: mp.sin(a)*mp.cos(a*x0)/a, [0, mp.inf], period=2*mp.pi/(1 - x0))
    assert abs(v - mp.pi/2) < 1e-8
P(id="F2-15", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 예제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&0<x<1\\0,&x>1\end{cases}$ 의 푸리에 코사인 변환 $\mathcal F_c\{f\}$ 를 구하고, 역변환을 이용해 $0<x<1$ 일 때 $\displaystyle\int_0^\infty\frac{\sin\alpha\cos\alpha x}{\alpha}\,d\alpha$ 를 구하시오.",
  hint=r"$\mathcal F_c\{f\}=\int_0^1\cos\alpha x\,dx$, 역변환 $f(x)=\frac2\pi\int_0^\infty\mathcal F_c\{f\}\cos\alpha x\,d\alpha$.",
  ans=r"$\mathcal F_c\{f\}=\dfrac{\sin\alpha}{\alpha}$, $\ $ 적분값 $\dfrac\pi2$",
  sol=[r"$\mathcal F_c\{f\}=\int_0^1\cos\alpha x\,dx=\frac{\sin\alpha}\alpha$",
       r"$0<x<1$ 에서 $f(x)=1=\frac2\pi\int_0^\infty\frac{\sin\alpha}{\alpha}\cos\alpha x\,d\alpha$ → 적분값 $\frac\pi2$"],
  check=_c)


def _c():
    for w in (R(3, 2) + 3*sqrt(3)/2*I, -3, R(3, 2) - 3*sqrt(3)/2*I):
        assert EQ(expand(w**3), -27)
P(id="F2-16", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 예제 유형 · 새 문제",
  q=r"$-27$ 의 세제곱근을 모두 직교형식으로 구하시오.",
  hint=r"$-27=27(\cos\pi+i\sin\pi)$, 세제곱근은 $3\left[\cos\frac{\pi+2k\pi}3+i\sin\frac{\pi+2k\pi}3\right]\ (k=0,1,2)$.",
  ans=r"$\dfrac32+\dfrac{3\sqrt3}2i,\ \ -3,\ \ \dfrac32-\dfrac{3\sqrt3}2i$",
  sol=[r"$k=0$: $3\left(\cos\frac\pi3+i\sin\frac\pi3\right)=\frac32+\frac{3\sqrt3}2i$",
       r"$k=1$: $3(\cos\pi+i\sin\pi)=-3$, $\ k=2$: $3\left(\cos\frac{5\pi}3+i\sin\frac{5\pi}3\right)=\frac32-\frac{3\sqrt3}2i$"],
  check=_c)


def _c():
    u, v = xr**2, yr**2
    e1, e2 = diff(u, xr) - diff(v, yr), diff(u, yr) + diff(v, xr)
    assert e2 == 0 and EQ(e1 - 2*(xr - yr), 0)
P(id="F2-17", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 예제 유형 · 새 문제",
  q=r"$f(z)=x^2+iy^2$ 이 미분가능한 점의 집합과 해석적인 점의 집합을 구하고, 미분가능한 점에서 $f'(z)$ 를 구하시오.",
  hint=r"$u=x^2,\ v=y^2$ 로 C-R 방정식을 세워요. 해석적이려면 한 점의 근방 전체에서 미분가능해야 해요.",
  ans=r"미분가능: 직선 $y=x$ 위, $\ f'(z)=2x$. 해석적인 점은 없음 (nowhere analytic)",
  sol=[r"$u_x=2x,\ v_y=2y$ → $u_x=v_y\iff y=x$, $\ u_y=0=-v_x$ 는 항상 성립",
       r"편도함수가 연속이라 직선 $y=x$ 위에서 미분가능, $f'(z)=u_x+iv_x=2x$",
       r"직선은 열린 집합을 포함하지 않으므로 어떤 점에서도 해석적이지 않아요."],
  check=_c)


def _c():
    u, v = xr**2 - yr**2 + 3*xr, 2*xr*yr + 3*yr
    assert EQ(diff(u, xr, 2) + diff(u, yr, 2), 0)
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
    zz = xr + I*yr
    assert EQ(expand(zz**2 + 3*zz) - (u + I*v), 0)
P(id="F2-18", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 예제 유형 · 새 문제",
  q=r"$u(x,y)=x^2-y^2+3x$ 의 조화켤레함수 $v$ 를 구하고, $f(0)=0$ 인 해석함수 $f(z)=u+iv$ 를 $z$ 의 식으로 나타내시오.",
  hint=r"$v_y=u_x=2x+3$ 을 $y$ 로 적분하고 $v_x=-u_y=2y$ 와 비교해요.",
  ans=r"$v=2xy+3y$, $\ f(z)=z^2+3z$",
  sol=[r"$v=\int(2x+3)\,dy=2xy+3y+h(x)$, $\ v_x=2y+h'(x)=-u_y=2y$ → $h$ 는 상수",
       r"$f(0)=0$ → $h=0$, $\ f=x^2-y^2+3x+i(2xy+3y)=z^2+3z$"],
  check=_c)


def _c():
    assert EQ(exp(I*log(I)), exp(-pi/2))
    for kk in (-1, 0, 1):
        assert EQ(exp(I*(I*(pi/2 + 2*kk*pi))), exp(-pi/2 - 2*kk*pi))
P(id="F2-19", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 예제 유형 · 새 문제",
  q=r"복소 거듭제곱 $i^i$ 의 모든 값과 주값을 구하시오.",
  hint=r"$z^\alpha=e^{\alpha\ln z}$, $\ \ln i=i\left(\frac\pi2+2n\pi\right)$.",
  ans=r"모든 값 $e^{-\pi/2-2n\pi}\ (n\in\mathbb Z)$, 주값 $e^{-\pi/2}$",
  sol=[r"$\ln i=\ln1+i\left(\frac\pi2+2n\pi\right)=i\left(\frac\pi2+2n\pi\right)$",
       r"$i^i=e^{i\ln i}=e^{-\pi/2-2n\pi}$ (모두 양의 실수), 주값($n=0$, $\operatorname{Ln}i$) $e^{-\pi/2}$"],
  check=_c)


def _c():
    for kk in (-1, 0, 2):
        assert EQ(sinh(I*(pi/2 + 2*kk*pi)), I)
    X, Y = symbols('X Y', real=True)
    w = expand(sinh(X + I*Y), complex=True)
    assert EQ(re(w) - sinh(X)*cos(Y), 0) and EQ(im(w) - cosh(X)*sin(Y), 0)
P(id="F2-20", ch=17, sec="17.7", type="17-trans",
  src=r"Zill 17.7 예제 유형 · 새 문제",
  q=r"$\sinh z=i$ 를 만족하는 복소수 $z$ 를 모두 구하시오.",
  hint=r"$z=x+iy$ 이면 $\sinh z=\sinh x\cos y+i\cosh x\sin y$ 예요. 실수부·허수부를 비교해요.",
  ans=r"$z=i\left(\dfrac\pi2+2n\pi\right)\ (n\in\mathbb Z)$",
  sol=[r"$\sinh x\cos y=0$, $\ \cosh x\sin y=1$",
       r"$\cos y=0$ 이면 $\sin y=\pm1$ 이고 $\cosh x\ge1$ 이므로 $\sin y=1,\ \cosh x=1$ → $x=0$, $y=\frac\pi2+2n\pi$",
       r"$\sinh x=0$ 이면 $x=0$, $\sin y=1$ 로 같은 해 → $z=i\left(\frac\pi2+2n\pi\right)$"],
  check=_c)


def _c():
    tt = symbols('tt', real=True)
    assert EQ(integrate(exp(-I*tt)*I*exp(I*tt), (tt, 0, 2*pi)), 2*pi*I)
    assert NEAR(contour(lambda w: mp.conj(w), 0, 1), complex(2*pi*I))
P(id="F2-21", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 예제 유형 · 새 문제",
  q=r"양의 방향 단위원 $C:\ |z|=1$ 에 대하여 $\displaystyle\oint_C\bar z\,dz$ 를 구하시오.",
  hint=r"$\bar z$ 는 해석적이 아니라 $z(t)=e^{it}\ (0\le t\le2\pi)$ 로 매개화해요.",
  ans=r"$2\pi i$",
  sol=[r"$z=e^{it}$, $\ \bar z=e^{-it}$, $\ dz=ie^{it}dt$",
       r"$\oint\bar z\,dz=\int_0^{2\pi}e^{-it}\cdot ie^{it}dt=2\pi i$ (닫힌 경로인데 $0$ 이 아님 — $\bar z$ 는 해석적이 아니에요)"],
  check=_c)


def _c():
    assert EQ(sin(pi + 2*I), -I*sinh(2))
    assert NEAR(seg(lambda w: mp.cos(w), 0, mp.pi + 2j), complex(N(-I*sinh(2), 30)))
P(id="F2-22", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 예제 유형 · 새 문제",
  q=r"$0$ 에서 $\pi+2i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\displaystyle\int_C\cos z\,dz$ 를 구하시오.",
  hint=r"$\cos z$ 는 전해석함수, 역도함수 $\sin z$. $\sin(\pi+w)=-\sin w$, $\sin(iy)=i\sinh y$.",
  ans=r"$-i\sinh2$",
  sol=[r"$\int_C\cos z\,dz=\sin(\pi+2i)-\sin0=-\sin(2i)$",
       r"$\sin(2i)=i\sinh2$ → $-i\sinh2$"],
  check=_c)


def _c():
    assert EQ(log(I) - log(-I), pi*I)
    tt = symbols('tt', real=True)
    assert EQ(integrate(I, (tt, -pi/2, pi/2)), pi*I)    # z = e^{it}: dz/z = i dt
P(id="F2-23", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 예제 유형 · 새 문제",
  q=r"$C$ 는 단위원의 오른쪽 반 ($-i$ 에서 $1$ 을 지나 $i$ 까지)이다. $\displaystyle\int_C\frac{dz}{z}$ 를 구하시오.",
  hint=r"$C$ 를 포함하는 오른쪽 반평면에서 $\operatorname{Ln}z$ 가 $\frac1z$ 의 역도함수예요.",
  ans=r"$\pi i$",
  sol=[r"$\operatorname{Re}z>0$ 인 영역(단순연결)에서 $\frac1z$ 의 역도함수는 $\operatorname{Ln}z$",
       r"$\int_C\frac{dz}z=\operatorname{Ln}i-\operatorname{Ln}(-i)=\frac{\pi i}2-\left(-\frac{\pi i}2\right)=\pi i$"],
  check=_c)


def _c():
    assert EQ(apart((2*z + 1)/(z*(z - 1)), z) - (3/(z - 1) - 1/z), 0)
    assert NEAR(contour(lambda w: (2*w + 1)/(w*(w - 1)), 0, 3), complex(4*pi*I))
P(id="F2-24", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 예제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=3$ 에 대하여 $\displaystyle\oint\frac{2z+1}{z(z-1)}\,dz$ 를 구하시오.",
  hint=r"특이점 $0,\ 1$ 이 모두 원 안에 있어요. 부분분수 $\frac{2z+1}{z(z-1)}=\frac{a}{z}+\frac{b}{z-1}$ 로 나눠요.",
  ans=r"$4\pi i$",
  sol=[r"$\frac{2z+1}{z(z-1)}=-\frac1z+\frac3{z-1}$",
       r"$\oint=-2\pi i+3\cdot2\pi i=4\pi i$"],
  check=_c)


def _c():
    z0 = mp.mpf(5)
    assert abs(mp.nsum(lambda kk: 3**kk/z0**(kk + 2), [0, mp.inf]) - 1/(z0*(z0 - 3))) < 1e-12
P(id="F2-25", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z(z-3)}$ 을 $|z|>3$ 에서 로랑 급수로 전개하시오.",
  hint=r"$|z|>3$ 이면 $\left|\frac3z\right|<1$. $\frac{1}{z-3}=\frac1z\cdot\frac{1}{1-3/z}$ 로 바꿔요.",
  ans=r"$\sum_{k=0}^\infty\dfrac{3^k}{z^{k+2}}$",
  sol=[r"$\frac1{z-3}=\frac1z\sum_{k=0}^\infty\left(\frac3z\right)^k$ $\ (|z|>3)$",
       r"$f(z)=\frac1z\cdot\frac1z\sum\frac{3^k}{z^k}=\sum_{k=0}^\infty\frac{3^k}{z^{k+2}}$"],
  check=_c)


def _c():
    w = symbols('w')
    ser = series(exp(2*(1 + w)), w, 0, 6).removeO()
    assert all(EQ(ser.coeff(w, kk), E**2*2**kk/factorial(kk)) for kk in range(6))
P(id="F2-26", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 예제 유형 · 새 문제",
  q=r"$f(z)=e^{2z}$ 을 $z_0=1$ 중심의 테일러 급수로 전개하고 수렴 반지름을 쓰시오.",
  hint=r"$e^{2z}=e^2e^{2(z-1)}$ 로 쓰고 $e^w=\sum\frac{w^k}{k!}$ 에 $w=2(z-1)$.",
  ans=r"$e^{2z}=e^2\sum_{k=0}^\infty\dfrac{2^k}{k!}(z-1)^k$, 수렴 반지름 $\infty$",
  sol=[r"$e^{2z}=e^{2}e^{2(z-1)}=e^2\sum_{k=0}^\infty\frac{2^k(z-1)^k}{k!}$",
       r"$e^{2z}$ 는 전해석함수라 수렴 반지름은 $\infty$"],
  check=_c)


def _c():
    f = z/((z - 1)*(z + 3))
    assert residue(f, z, 1) == R(1, 4)
    assert NEAR(contour(lambda w: w/((w - 1)*(w + 3)), 0, 2), complex(pi*I/2))
P(id="F2-27", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 예제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{z}{(z-1)(z+3)}\,dz$ 를 유수 정리로 구하시오.",
  hint=r"원 안의 극점은 $z=1$ 뿐이에요($|-3|>2$).",
  ans=r"$\dfrac{\pi i}{2}$",
  sol=[r"원 안의 극점 $z=1$ (1차), $\ \operatorname{Res}(f,1)=\frac{1}{1+3}=\frac14$",
       r"$\oint=2\pi i\cdot\frac14=\frac{\pi i}2$"],
  check=_c)


def _c():
    f = 1/(z**2*(z - 1))
    assert residue(f, z, 0) == -1 and residue(f, z, 1) == 1
    assert NEAR(contour(lambda w: 1/(w*w*(w - 1)), 0, 0.5), complex(-2*pi*I))
P(id="F2-28", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z^2(z-1)}$ 에 대하여 $\operatorname{Res}(f,0)$, $\operatorname{Res}(f,1)$ 을 구하고, 양의 방향 원 $|z|=\frac12$ 위의 적분 $\displaystyle\oint f(z)\,dz$ 를 구하시오.",
  hint=r"$z=0$ 은 2차 극점: $\operatorname{Res}=\lim_{z\to0}\frac{d}{dz}\left[z^2f(z)\right]$. 원 $|z|=\frac12$ 안에는 $z=0$ 만 있어요.",
  ans=r"$\operatorname{Res}(f,0)=-1$, $\ \operatorname{Res}(f,1)=1$, $\ \oint_{|z|=1/2}f\,dz=-2\pi i$",
  sol=[r"$\operatorname{Res}(f,0)=\frac{d}{dz}\frac1{z-1}\Big|_{z=0}=-\frac1{(z-1)^2}\Big|_0=-1$",
       r"$\operatorname{Res}(f,1)=\frac1{1^2}=1$",
       r"$|z|=\frac12$ 안에는 $z=0$ 만 → $2\pi i\cdot(-1)=-2\pi i$"],
  check=_c)


def _c():
    assert abs(mp.quad(lambda th: 1/(2 + mp.cos(th)), [0, 2*mp.pi]) - 2*mp.pi/mp.sqrt(3)) < 1e-12
    g = 2/(I*(z**2 + 4*z + 1))
    assert EQ(2*pi*I*residue(g, z, -2 + sqrt(3)), 2*pi/sqrt(3))
P(id="F2-29", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 예제 유형 · 새 문제",
  q=r"복소적분을 이용해 $\displaystyle\int_0^{2\pi}\frac{d\theta}{2+\cos\theta}$ 를 구하시오.",
  hint=r"$z=e^{i\theta}$: $\cos\theta=\frac{z+z^{-1}}2$, $d\theta=\frac{dz}{iz}$ 로 단위원 위의 적분으로 바꿔요.",
  ans=r"$\dfrac{2\pi}{\sqrt3}=\dfrac{2\sqrt3\,\pi}{3}$",
  sol=[r"$\int_0^{2\pi}\frac{d\theta}{2+\cos\theta}=\oint_{|z|=1}\frac{2\,dz}{i(z^2+4z+1)}$",
       r"$z^2+4z+1=0$ → $z=-2\pm\sqrt3$, 단위원 안은 $z_1=-2+\sqrt3$",
       r"$\operatorname{Res}=\frac{2}{i(2z_1+4)}=\frac{2}{2\sqrt3\,i}$ → $2\pi i\cdot\frac1{\sqrt3\,i}=\frac{2\pi}{\sqrt3}$"],
  check=_c)


def _c():
    assert EQ(integrate(1/(x**2 + 1)**2, (x, -oo, oo)), pi/2)
    assert EQ(2*pi*I*residue(1/(z**2 + 1)**2, z, I), pi/2)
P(id="F2-30", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 예제 유형 · 새 문제",
  q=r"유수 정리를 이용해 $\displaystyle\int_{-\infty}^{\infty}\frac{dx}{(x^2+1)^2}$ 을 구하시오.",
  hint=r"상반평면의 극점 $z=i$ 는 2차 극점이에요. $\operatorname{Res}=\frac{d}{dz}\left[\frac{1}{(z+i)^2}\right]_{z=i}$.",
  ans=r"$\dfrac\pi2$",
  sol=[r"$\frac{1}{(z^2+1)^2}=\frac{1}{(z-i)^2(z+i)^2}$, 상반평면 극점 $z=i$ (2차)",
       r"$\operatorname{Res}=-\frac{2}{(z+i)^3}\Big|_{z=i}=-\frac{2}{(2i)^3}=\frac{1}{4i}$",
       r"$\int_{-\infty}^\infty\frac{dx}{(x^2+1)^2}=2\pi i\cdot\frac1{4i}=\frac\pi2$"],
  check=_c)
