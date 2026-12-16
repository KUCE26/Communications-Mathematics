"""기말 4단계 · 심화 추가분 — Ch.12 직교함수와 푸리에 급수: F4-31 ~ F4-48"""
from lib import *  # noqa: F401,F403

c = symbols('c', real=True)


# ───────── 12.1 직교함수 ─────────
def _c():
    g = 2*sin(x) - 3*sin(2*x) + sin(3*x)
    assert integrate(g**2, (x, 0, pi)) == 7*pi
    a_, b_ = symbols('a_ b_', real=True)
    assert EQ(integrate((a_*sin(x) + b_*sin(2*x))**2, (x, 0, pi)), (a_**2 + b_**2)*pi/2)
P(id="F4-31", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 연습문제 유형 · 숫자 바꾼 문제",
  q=r"$\{\phi_n(x)\}$ 가 구간 $[a,b]$ 에서 직교집합일 때, $m\ne n$ 이고 $a_1,\ a_2$ 가 실수이면 $\|a_1\phi_m+a_2\phi_n\|^2=a_1^2\|\phi_m\|^2+a_2^2\|\phi_n\|^2$ 임을 보이고, 이를 이용해 구간 $[0,\pi]$ 에서 $\|2\sin x-3\sin2x+\sin3x\|$ 를 구하시오.",
  hint=r"$\|f\|^2=(f,f)$ 를 전개하면 교차항 $2a_1a_2(\phi_m,\phi_n)$ 이 직교성으로 사라져요. $\|\sin nx\|^2=\frac\pi2$.",
  ans=r"$\|2\sin x-3\sin2x+\sin3x\|=\sqrt{7\pi}$",
  sol=[r"$\|a_1\phi_m+a_2\phi_n\|^2=\int_a^b(a_1^2\phi_m^2+2a_1a_2\phi_m\phi_n+a_2^2\phi_n^2)\,dx=a_1^2\|\phi_m\|^2+2a_1a_2(\phi_m,\phi_n)+a_2^2\|\phi_n\|^2$, 가운데 항은 $0$",
       r"$\{\sin nx\}$ 는 $[0,\pi]$ 에서 직교집합이고 $\|\sin nx\|^2=\frac\pi2$. 같은 계산을 세 항에 적용하면 교차항이 모두 $0$",
       r"$\|2\sin x-3\sin2x+\sin3x\|^2=(4+9+1)\cdot\frac\pi2=7\pi$ → $\sqrt{7\pi}$"],
  check=_c)


def _c():
    ph = [sympify(1), x, x**2 - R(1, 3)]
    for i in range(3):
        for j in range(i + 1, 3):
            assert integrate(ph[i]*ph[j], (x, -1, 1)) == 0
    cs = [2*integrate(x*p_, (x, 0, 1))/integrate(p_**2, (x, -1, 1)) if k != 1 else sympify(0) for k, p_ in enumerate(ph)]
    assert cs == [R(1, 2), 0, R(15, 16)]
    assert integrate(ph[2]**2, (x, -1, 1)) == R(8, 45)
P(id="F4-32", ch=12, sec="12.1", type="12-ortho",
  src=r"수업 12.1 직교급수 전개 · 12장 복습문제 3 유형 · 새 문제",
  q=r"$\left\{1,\ x,\ x^2-\tfrac13\right\}$ 은 구간 $[-1,1]$ 에서 직교집합이다. $f(x)=|x|$ 를 $c_0\cdot1+c_1x+c_2\left(x^2-\tfrac13\right)$ 꼴로 나타낼 때의 계수 $c_0,\ c_1,\ c_2$ 를 직교급수 전개의 계수 공식으로 구하시오.",
  hint=r"$c_n=\dfrac{(f,\phi_n)}{\|\phi_n\|^2}$. $|x|$ 는 우함수라 $(|x|,x)=0$ 이고, 나머지는 $2\int_0^1$ 로 계산해요. $\left\|x^2-\frac13\right\|^2=\frac{8}{45}$.",
  ans=r"$c_0=\dfrac12$, $\ c_1=0$, $\ c_2=\dfrac{15}{16}$",
  sol=[r"$c_0=\frac{(|x|,1)}{\|1\|^2}=\frac{2\int_0^1x\,dx}{2}=\frac12$, $\ c_1=\frac{(|x|,x)}{\|x\|^2}=0$ (우함수 × 기함수)",
       r"$\left(|x|,x^2-\frac13\right)=2\int_0^1\left(x^3-\frac x3\right)dx=2\left(\frac14-\frac16\right)=\frac16$",
       r"$\left\|x^2-\frac13\right\|^2=\int_{-1}^1\left(x^4-\frac23x^2+\frac19\right)dx=\frac25-\frac49+\frac29=\frac{8}{45}$ → $c_2=\frac{1/6}{8/45}=\frac{15}{16}$"],
  check=_c)


def _c():
    fs = [sympify(1), cos(x), sin(x)]
    full = [integrate(fs[i]*fs[j], (x, -pi, pi)) for i, j in ((0, 1), (0, 2), (1, 2))]
    half = [integrate(fs[i]*fs[j], (x, 0, pi)) for i, j in ((0, 1), (0, 2), (1, 2))]
    assert full == [0, 0, 0] and half == [0, 2, 0]
P(id="F4-33", ch=12, sec="12.1", type="12-ortho",
  src=r"수업 12.1 예제 1 유형 · 새 문제",
  q=r"$f_1(x)=1$, $f_2(x)=\cos x$, $f_3(x)=\sin x$ 에 대하여 (a) 구간 $[-\pi,\pi]$ 에서 $\{f_1,f_2,f_3\}$ 가 직교집합임을 보이고, (b) 구간 $[0,\pi]$ 에서는 직교집합이 아님을 직교하지 않는 쌍과 그 내적을 구해 보이시오.",
  hint=r"세 쌍 $(f_1,f_2)$, $(f_1,f_3)$, $(f_2,f_3)$ 의 내적을 구간마다 계산해요. 직교집합은 모든 쌍이 직교해야 해요.",
  ans=r"(a) 세 내적 모두 $0$ $\quad$ (b) $(f_1,f_3)=\displaystyle\int_0^\pi\sin x\,dx=2\ne0$ 이라 직교집합이 아님",
  sol=[r"(a) $\int_{-\pi}^\pi\cos x\,dx=0$, $\int_{-\pi}^{\pi}\sin x\,dx=0$, $\int_{-\pi}^{\pi}\sin x\cos x\,dx=0$ → 직교집합",
       r"(b) $[0,\pi]$: $\int_0^\pi\cos x\,dx=0$, $\int_0^\pi\sin x\cos x\,dx=0$ 이지만 $\int_0^\pi\sin x\,dx=2$",
       r"한 쌍이라도 내적이 $0$ 이 아니면 직교집합이 아니에요. 직교성은 구간과 함께 정해져요."],
  check=_c)


def _c():
    k0 = symbols('k0', positive=True)
    val = integrate(sin(k0*x)*cos(k0*x), (x, 0, pi/2))
    assert EQ(simplify(val - sin(k0*pi/2)**2/(2*k0)), 0)
    assert val.subs(k0, 2) == 0 and val.subs(k0, 4) == 0 and val.subs(k0, 1) != 0 and val.subs(k0, 3) != 0
P(id="F4-34", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 연습문제 유형 · 새 문제",
  q=r"구간 $\left[0,\dfrac\pi2\right]$ 에서 $\sin kx$ 와 $\cos kx$ 가 직교하도록 하는 양수 $k$ 를 모두 구하시오.",
  hint=r"$\sin kx\cos kx=\frac12\sin2kx$ 를 적분하면 $\frac{\sin^2(k\pi/2)}{2k}$ 가 돼요.",
  ans=r"$k=2,\ 4,\ 6,\dots$ (양의 짝수)",
  sol=[r"$\int_0^{\pi/2}\sin kx\cos kx\,dx=\left[\frac{\sin^2kx}{2k}\right]_0^{\pi/2}=\frac{\sin^2\frac{k\pi}{2}}{2k}$",
       r"$0$ 이 되려면 $\sin\frac{k\pi}2=0$ → $\frac{k\pi}{2}=m\pi$ → $k=2m$ ($m=1,2,\dots$)"],
  check=_c)


# ───────── 12.2 푸리에 급수 ─────────
def _c():
    assert integrate(x**2, (x, 0, 2)) == R(8, 3)
    assert EQ(integrate(x**2*cos(nn*pi*x), (x, 0, 2)), 4/(nn**2*pi**2))
    assert EQ(integrate(x**2*sin(nn*pi*x), (x, 0, 2)), -4/(nn*pi))
    assert abs(mp.zeta(2) - mp.pi**2/6) < 1e-12
P(id="F4-35", ch=12, sec="12.3", type="12-fs",
  src=r"Zill 12.3 연습문제 유형 · 숫자 바꾼 문제",
  q=r"$f(x)=x^2\ (0<x<2)$ 를 주기 $2$ 인 푸리에 급수로 전개하고, 이 급수가 $x=0$ 에서 수렴하는 값을 이용해 $\displaystyle\sum_{n=1}^\infty\frac{1}{n^2}$ 을 구하시오.",
  hint=r"주기 $2p=2$ 이므로 $p=1$. 한 주기 $(0,2)$ 에서 적분해요: $a_n=\int_0^{2}x^2\cos n\pi x\,dx$, $b_n=\int_0^{2}x^2\sin n\pi x\,dx$. $x=0$ 은 주기 확장의 불연속점이에요.",
  ans=r"$f(x)\sim\dfrac{4}{3}+\displaystyle\sum_{n=1}^\infty\left(\frac{4}{n^2\pi^2}\cos n\pi x-\frac{4}{n\pi}\sin n\pi x\right)$, $\ \displaystyle\sum_{n=1}^\infty\frac1{n^2}=\frac{\pi^2}{6}$",
  sol=[r"$a_0=\int_0^{2}x^2\,dx=\frac{8}{3}$ → 상수항 $\frac{4}{3}$",
       r"$a_n=\left[\frac{2x\cos n\pi x}{n^2\pi^2}\right]_0^{2}=\frac{4}{n^2\pi^2}$, $\ b_n=\left[-\frac{x^2\cos n\pi x}{n\pi}\right]_0^{2}=-\frac{4}{n\pi}$ (나머지 경계항은 $0$)",
       r"$x=0$: $f(0+)=0$, $f(0-)=f(2-)=4$ → 급수는 $2$ 로 수렴",
       r"$2=\frac{4}{3}+\frac{4}{\pi^2}\sum\frac{1}{n^2}$ → $\sum\frac1{n^2}=\frac{\pi^2}{6}$"],
  check=_c)


def _c():
    f = sin(x)**3 + cos(x)**4
    a = lambda j: 1/pi*integrate(f*cos(j*x), (x, -pi, pi))
    b = lambda j: 1/pi*integrate(f*sin(j*x), (x, -pi, pi))
    assert [a(j) for j in range(6)] == [R(3, 4), 0, R(1, 2), 0, R(1, 8), 0]
    assert [b(j) for j in range(1, 6)] == [R(3, 4), 0, -R(1, 4), 0, 0]
P(id="F4-36", ch=12, sec="12.2", type="12-fs",
  src=r"수업 12.2 정의 · 새 문제",
  q=r"$f(x)=\sin^3x+\cos^4x\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하시오. (계수 적분을 하지 않고 삼각함수 공식으로 구할 것)",
  hint=r"$\sin^3x=\frac{3\sin x-\sin3x}{4}$, $\ \cos^4x=\left(\frac{1+\cos2x}{2}\right)^2$ 을 일차 코사인들의 합으로 바꿔요. 유한한 삼각급수는 그 자체가 푸리에 급수예요.",
  ans=r"$f(x)=\dfrac38+\dfrac12\cos2x+\dfrac18\cos4x+\dfrac34\sin x-\dfrac14\sin3x$ $\ \left(a_0=\tfrac34,\ a_2=\tfrac12,\ a_4=\tfrac18,\ b_1=\tfrac34,\ b_3=-\tfrac14\right)$",
  sol=[r"$\sin^3x=\frac34\sin x-\frac14\sin3x$ (3배각 공식)",
       r"$\cos^4x=\frac14\left(1+2\cos2x+\cos^22x\right)=\frac14+\frac12\cos2x+\frac18(1+\cos4x)=\frac38+\frac12\cos2x+\frac18\cos4x$",
       r"직교성 때문에 푸리에 계수는 하나로 정해지므로 위 식의 계수가 곧 푸리에 계수예요. 나머지 $a_n,\ b_n$ 은 $0$"],
  check=_c)


def _c():
    assert 2/pi*integrate(1, (x, 0, pi/2)) == 1
    for j in (1, 2, 3, 5):
        assert EQ(2/pi*integrate(cos(j*x), (x, 0, pi/2)), 2*sin(j*pi/2)/(j*pi))
    s = mp.nsum(lambda k: 1/(8*k + 1) + 1/(8*k + 3) - 1/(8*k + 5) - 1/(8*k + 7), [0, mp.inf])
    assert abs(s - mp.sqrt(2)*mp.pi/4) < 1e-10
P(id="F4-37", ch=12, sec="12.2", type="12-fs",
  src=r"수업 12.2 예제 2 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&|x|<\frac\pi2\\0,&\frac\pi2<|x|<\pi\end{cases}$ 의 푸리에 급수를 구하고, $x=\dfrac\pi4$ 를 대입해 $1+\dfrac13-\dfrac15-\dfrac17+\dfrac19+\dfrac1{11}-\cdots$ (부호가 $+,+,-,-$ 로 반복)의 값을 구하시오.",
  hint=r"우함수: $a_n=\frac2\pi\int_0^{\pi/2}\cos nx\,dx=\frac{2}{n\pi}\sin\frac{n\pi}{2}$. 홀수 $n$ 에서 $\sin\frac{n\pi}2\cos\frac{n\pi}{4}$ 의 부호를 차례로 써 봐요.",
  ans=r"$f(x)\sim\dfrac12+\dfrac2\pi\displaystyle\sum_{n=1}^\infty\frac{\sin\frac{n\pi}{2}}{n}\cos nx$, 합 $\dfrac{\sqrt2\,\pi}{4}$",
  sol=[r"$a_0=\frac2\pi\cdot\frac\pi2=1$ → 상수항 $\frac12$, $\ a_n=\frac{2}{n\pi}\sin\frac{n\pi}{2}$ (짝수 $n$ 은 $0$), $b_n=0$",
       r"$x=\frac\pi4$ (연속, $f=1$): $1=\frac12+\frac2\pi\sum_{n\ \text{홀수}}\frac{\sin\frac{n\pi}2\cos\frac{n\pi}{4}}{n}$",
       r"$n=1,3,5,7,\dots$ 에서 $\sin\frac{n\pi}{2}\cos\frac{n\pi}{4}=\frac{\sqrt2}{2}\times(+,+,-,-,\dots)$ → $\frac12=\frac2\pi\cdot\frac{\sqrt2}{2}S$",
       r"$S=1+\frac13-\frac15-\frac17+\cdots=\frac{\pi}{2\sqrt2}=\frac{\sqrt2\pi}{4}$"],
  check=_c)


def _c():
    f = x**4 - 2*pi**2*x**2
    assert EQ(2/pi*integrate(f, (x, 0, pi)), -14*pi**4/15)
    assert EQ(2/pi*integrate(f*cos(nn*x), (x, 0, pi)), 48*(-1)**(nn + 1)/nn**4)
    assert abs(mp.zeta(4) - mp.pi**4/90) < 1e-12
P(id="F4-38", ch=12, sec="12.2", type="12-fs",
  src=r"수업 12.2 예제 2 · 12장 복습문제 6 유형 · 새 문제",
  q=r"$f(x)=x^4-2\pi^2x^2\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하고, $x=\pi$ 를 대입해 $\displaystyle\sum_{n=1}^\infty\frac1{n^4}$ 을 구하시오.",
  hint=r"우함수. $\int_0^\pi x^4\cos nx\,dx=(-1)^n\left(\frac{4\pi^3}{n^2}-\frac{24\pi}{n^4}\right)$, $\int_0^\pi x^2\cos nx\,dx=\frac{2\pi(-1)^n}{n^2}$ — $\frac{1}{n^2}$ 항이 서로 지워져요.",
  ans=r"$f(x)\sim-\dfrac{7\pi^4}{15}+48\displaystyle\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n^4}\cos nx$, $\ \displaystyle\sum_{n=1}^\infty\frac{1}{n^4}=\frac{\pi^4}{90}$",
  sol=[r"$a_0=\frac2\pi\left(\frac{\pi^5}{5}-\frac{2\pi^5}{3}\right)=-\frac{14\pi^4}{15}$ → 상수항 $-\frac{7\pi^4}{15}$, $\ b_n=0$",
       r"$a_n=\frac2\pi(-1)^n\left[\frac{4\pi^3}{n^2}-\frac{24\pi}{n^4}-\frac{4\pi^3}{n^2}\right]=\frac{48(-1)^{n+1}}{n^4}$",
       r"$x=\pi$ (주기 확장이 연속, $f(\pi)=-\pi^4$): $-\pi^4=-\frac{7\pi^4}{15}-48\sum\frac{1}{n^4}$",
       r"$\sum\frac{1}{n^4}=\frac{1}{48}\cdot\frac{8\pi^4}{15}=\frac{\pi^4}{90}$"],
  check=_c)


def _c():
    for j in (1, 2, 3):
        assert EQ(2/pi*integrate(sin(x/2)*sin(j*x), (x, 0, pi)), R((-1)**(j + 1)*8*j, 4*j**2 - 1)/pi)
    s = mp.nsum(lambda kk: (-1)**kk*(2*kk + 1)/((4*kk + 1)*(4*kk + 3)), [0, mp.inf])
    assert abs(s - mp.pi*mp.sqrt(2)/16) < 1e-10
P(id="F4-39", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 유형 · 새 문제",
  q=r"$f(x)=\sin\dfrac x2\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하고, $x=\dfrac\pi2$ 를 대입해 $\displaystyle\sum_{k=0}^\infty\frac{(-1)^k(2k+1)}{(4k+1)(4k+3)}$ 의 값을 구하시오.",
  hint=r"기함수. $\sin\frac x2\sin nx=\frac12\left[\cos\left(n-\frac12\right)x-\cos\left(n+\frac12\right)x\right]$, $\ \sin\left(n\mp\frac12\right)\pi=\mp(-1)^n$. $4n^2-1=(2n-1)(2n+1)$.",
  ans=r"$\sin\dfrac x2\sim\dfrac8\pi\displaystyle\sum_{n=1}^\infty\frac{(-1)^{n+1}n}{4n^2-1}\sin nx$, 합 $\dfrac{\sqrt2\,\pi}{16}$",
  sol=[r"$b_n=\frac1\pi\left[\frac{(-1)^{n+1}}{n-\frac12}+\frac{(-1)^{n+1}}{n+\frac12}\right]=\frac{8(-1)^{n+1}n}{\pi(4n^2-1)}$",
       r"$x=\frac\pi2$ (연속): $\sin\frac{n\pi}{2}$ 는 홀수 $n=2k+1$ 에서 $(-1)^k$ → $\frac{\sqrt2}{2}=\frac8\pi\sum_{k=0}^\infty\frac{(-1)^k(2k+1)}{4(2k+1)^2-1}$",
       r"$4(2k+1)^2-1=(4k+1)(4k+3)$ → 합 $=\frac{\sqrt2}{2}\cdot\frac\pi8=\frac{\sqrt2\pi}{16}$"],
  check=_c)


# ───────── 12.3 푸리에 코사인·사인 급수 (응용 포함) ─────────
def _c():
    b = lambda j: 2/pi*integrate(sin(x)**2*sin(j*x), (x, 0, pi))
    assert b(2) == 0 and b(4) == 0
    for j in (1, 3, 5, 7):
        assert b(j) == -R(8, j*(j**2 - 4))/pi
    s = mp.nsum(lambda k: (-1)**k/((2*k - 1)*(2*k + 1)*(2*k + 3)), [0, mp.inf])
    assert abs(s + mp.pi/8) < 1e-10
P(id="F4-40", ch=12, sec="12.3", type="12-half",
  src=r"수업 12.3 반구간 전개 · 새 문제",
  q=r"$f(x)=\sin^2x\ (0<x<\pi)$ 를 푸리에 사인 급수로 전개하고, $x=\dfrac\pi2$ 를 대입해 $\displaystyle\sum_{k=0}^\infty\frac{(-1)^k}{(2k-1)(2k+1)(2k+3)}$ 의 값을 구하시오.",
  hint=r"$\sin^2x=\frac{1-\cos2x}{2}$, $\ \cos2x\sin nx=\frac12[\sin(n+2)x+\sin(n-2)x]$. 짝수 $n$ 은 $0$, 홀수 $n$ 에서 $b_n=-\frac{8}{\pi n(n^2-4)}$.",
  ans=r"$\sin^2x\sim-\dfrac8\pi\displaystyle\sum_{n\ \text{홀수}}\frac{\sin nx}{n(n^2-4)}=\dfrac8\pi\left(\dfrac{\sin x}{3}-\dfrac{\sin3x}{15}-\dfrac{\sin5x}{105}-\cdots\right)$, 합 $-\dfrac\pi8$",
  sol=[r"홀수 $n$: $\int_0^\pi\sin^2x\sin nx\,dx=\frac1n-\frac14\left(\frac{2}{n+2}+\frac{2}{n-2}\right)=\frac1n-\frac{n}{n^2-4}=-\frac{4}{n(n^2-4)}$ (짝수 $n$ 은 $0$)",
       r"$b_n=\frac2\pi\cdot\left(-\frac{4}{n(n^2-4)}\right)=-\frac{8}{\pi n(n^2-4)}$",
       r"$x=\frac\pi2$ (연속, $f=1$), $n=2k+1$, $\sin\frac{n\pi}{2}=(-1)^k$, $n^2-4=(2k-1)(2k+3)$: $1=-\frac8\pi\sum_{k=0}^\infty\frac{(-1)^k}{(2k-1)(2k+1)(2k+3)}$",
       r"합 $=-\frac\pi8$"],
  check=_c)


def _c():
    assert 1/pi*integrate(x, (x, 0, 2*pi)) == 2*pi
    assert 1/pi*integrate(x*cos(nn*x), (x, 0, 2*pi)) == 0
    assert EQ(1/pi*integrate(x*sin(nn*x), (x, 0, 2*pi)), -2/nn)
P(id="F4-41", ch=12, sec="12.3", type="12-fs",
  src=r"숙제 12.3 #35 유형 · 새 문제",
  q=r"주기 $2\pi$ 인 함수 $f(x)=x\ (0<x<2\pi)$ 의 푸리에 급수를 구하시오. (계수 적분은 한 주기 $(0,2\pi)$ 에서 해도 된다.) 또 이 급수가 $x=0$ 에서 수렴하는 값을 쓰시오.",
  hint=r"주기함수의 한 주기 적분은 시작점과 무관해요: $a_n=\frac1\pi\int_0^{2\pi}x\cos nx\,dx$, $b_n=\frac1\pi\int_0^{2\pi}x\sin nx\,dx$.",
  ans=r"$f(x)\sim\pi-2\displaystyle\sum_{n=1}^\infty\frac{\sin nx}{n}$, $\ x=0$ 에서 $\pi$",
  sol=[r"$a_0=\frac1\pi\int_0^{2\pi}x\,dx=2\pi$ → 상수항 $\pi$, $\ a_n=\frac1\pi\left[\frac{x\sin nx}{n}+\frac{\cos nx}{n^2}\right]_0^{2\pi}=0$",
       r"$b_n=\frac1\pi\left[-\frac{x\cos nx}{n}+\frac{\sin nx}{n^2}\right]_0^{2\pi}=-\frac2n$",
       r"$x=0$ 은 불연속점: $\frac{f(0+)+f(0-)}{2}=\frac{0+2\pi}{2}=\pi$ (급수에서도 사인 항이 모두 $0$)"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate(cosh(x), (x, 0, pi)), 2*sinh(pi)/pi)
    for j in (1, 2, 3):
        assert EQ(2/pi*integrate(cosh(x)*cos(j*x), (x, 0, pi)), 2*(-1)**j*sinh(pi)/(pi*(1 + j**2)))
    s = mp.nsum(lambda kk: (-1)**kk/(kk**2 + 1), [1, mp.inf])
    assert abs(s - (mp.pi/mp.sinh(mp.pi) - 1)/2) < 1e-10
P(id="F4-42", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 유형 · 새 문제",
  q=r"$f(x)=\cosh x\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하고, $x=0$ 을 대입해 $\displaystyle\sum_{n=1}^\infty\frac{(-1)^n}{n^2+1}$ 의 값을 구하시오.",
  hint=r"우함수. $\int_0^\pi\cosh x\cos nx\,dx=\left[\frac{\sinh x\cos nx+n\cosh x\sin nx}{1+n^2}\right]_0^\pi=\frac{(-1)^n\sinh\pi}{1+n^2}$.",
  ans=r"$\cosh x\sim\dfrac{\sinh\pi}{\pi}\left[1+2\displaystyle\sum_{n=1}^\infty\frac{(-1)^n}{n^2+1}\cos nx\right]$, $\ \sum_{n=1}^\infty\dfrac{(-1)^n}{n^2+1}=\dfrac12\left(\dfrac{\pi}{\sinh\pi}-1\right)$",
  sol=[r"$a_0=\frac{2\sinh\pi}{\pi}$ → 상수항 $\frac{\sinh\pi}{\pi}$, $\ a_n=\frac{2(-1)^n\sinh\pi}{\pi(1+n^2)}$",
       r"$x=0$ (연속): $1=\frac{\sinh\pi}{\pi}\left[1+2\sum\frac{(-1)^n}{n^2+1}\right]$",
       r"$\sum_{n=1}^\infty\frac{(-1)^n}{n^2+1}=\frac12\left(\frac{\pi}{\sinh\pi}-1\right)$"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate((pi**2 - x**2)*sin(nn*x), (x, 0, pi)), 2*pi/nn + 4*(1 - (-1)**nn)/(pi*nn**3))
    assert (limit(pi**2 - x**2, x, 0, '+') + limit(-(pi**2 - x**2), x, 0, '-'))/2 == 0
    assert limit(pi**2 - x**2, x, pi, '-') == 0
P(id="F4-43", ch=12, sec="12.3", type="12-half",
  src=r"수업 12.3 반구간 전개 · 새 문제",
  q=r"$f(x)=\pi^2-x^2\ (0<x<\pi)$ 를 푸리에 사인 급수로 전개할 때 계수 $b_n$ 을 구하고, 이 급수가 $x=0$ 과 $x=\pi$ 에서 수렴하는 값을 각각 이유와 함께 쓰시오.",
  hint=r"$\int_0^\pi\pi^2\sin nx\,dx$ 와 $\int_0^\pi x^2\sin nx\,dx$ 를 따로 구하면 $(-1)^n$ 이 붙은 $\frac1n$ 항이 지워져요. 수렴값은 기함수 확장의 그래프로 판단해요.",
  ans=r"$b_n=\dfrac{2\pi}{n}+\dfrac{4\left(1-(-1)^n\right)}{\pi n^3}$; $\ x=0$ 에서 $0$, $x=\pi$ 에서 $0$",
  sol=[r"$\int_0^\pi\pi^2\sin nx\,dx=\frac{\pi^2(1-(-1)^n)}{n}$, $\ \int_0^\pi x^2\sin nx\,dx=\frac{\pi^2(-1)^{n+1}}{n}+\frac{2((-1)^n-1)}{n^3}$",
       r"빼면 $\frac{\pi^2}{n}+\frac{2(1-(-1)^n)}{n^3}$ → $b_n=\frac{2\pi}{n}+\frac{4(1-(-1)^n)}{\pi n^3}$",
       r"$x=0$: 기함수 확장에서 $f(0+)=\pi^2$, $f(0-)=-\pi^2$ → 평균 $0$ (불연속)",
       r"$x=\pi$: $f(\pi-)=0$ 이고 기함수 확장의 $f(-\pi+)=0$ 이라 연속 → $0$"],
  check=_c)


def _c():
    assert limit(x**2, x, 1) == 1                       # 우함수 확장: x=1 에서 연속
    assert (limit(x**2, x, 1, '-') + limit(-(-x)**2, x, -1, '+'))/2 == 0   # 기함수 확장: 1 과 -1 의 평균
    assert (limit(x**2, x, 1, '-') + limit(x**2, x, 0, '+'))/2 == R(1, 2)  # 주기 1: f(1-) 과 f(0+) 의 평균
P(id="F4-44", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 반구간 전개 개념 · 새 문제",
  q=r"$f(x)=x^2\ (0<x<1)$ 을 (a) 코사인 급수, (b) 사인 급수, (c) 주기 $1$ 인 푸리에 급수로 각각 전개했을 때, 세 급수가 $x=1$ 에서 수렴하는 값을 구하시오.",
  hint=r"세 급수는 각각 우함수 확장(주기 2), 기함수 확장(주기 2), 그대로 반복(주기 1)한 함수를 나타내요. $x=1$ 에서 좌·우극한을 그려 봐요.",
  ans=r"(a) $1$ $\quad$ (b) $0$ $\quad$ (c) $\dfrac12$",
  sol=[r"(a) 우함수 확장: $x=1$ 양쪽 모두 $1$ 로 연속 → $1$",
       r"(b) 기함수 확장: $f(1-)=1$, $f(1+)=f(-1+)=-1$ → 평균 $0$",
       r"(c) 주기 $1$: $f(1-)=1$, $f(1+)=f(0+)=0$ → 평균 $\frac12$"],
  check=_c)


def _c():
    assert integrate(x, (x, 0, 1)) + integrate(1, (x, 1, 2)) == R(3, 2)
    a = integrate(x*cos(nn*pi*x/2), (x, 0, 1)) + integrate(cos(nn*pi*x/2), (x, 1, 2))
    for j in (1, 2, 3, 4):
        assert EQ(a.subs(nn, j), 4*(cos(j*pi/2) - 1)/(j**2*pi**2))
P(id="F4-45", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}x,&0<x<1\\1,&1\le x<2\end{cases}$ 를 푸리에 코사인 급수로 전개하시오.",
  hint=r"$L=2$: $a_n=\int_0^1x\cos\frac{n\pi x}{2}dx+\int_1^2\cos\frac{n\pi x}{2}dx$. 두 적분의 $\sin\frac{n\pi}2$ 항이 서로 지워져요.",
  ans=r"$f(x)\sim\dfrac34+\dfrac{4}{\pi^2}\displaystyle\sum_{n=1}^\infty\frac{\cos\frac{n\pi}{2}-1}{n^2}\cos\frac{n\pi x}{2}$",
  sol=[r"$a_0=\int_0^1x\,dx+\int_1^2dx=\frac32$ → 상수항 $\frac34$",
       r"$\int_0^1x\cos\frac{n\pi x}2dx=\frac{2}{n\pi}\sin\frac{n\pi}2+\frac{4}{n^2\pi^2}\left(\cos\frac{n\pi}{2}-1\right)$",
       r"$\int_1^2\cos\frac{n\pi x}{2}dx=-\frac{2}{n\pi}\sin\frac{n\pi}{2}$ → $a_n=\frac{4}{n^2\pi^2}\left(\cos\frac{n\pi}{2}-1\right)$"],
  check=_c)


def _c():
    b = integrate(x*sin(nn*pi*x/2), (x, 0, 1)) + integrate(sin(nn*pi*x/2), (x, 1, 2))
    for j in (1, 2, 3, 4):
        assert EQ(b.subs(nn, j), 4*sin(j*pi/2)/(j**2*pi**2) + R(2*(-1)**(j + 1), j)/pi)
P(id="F4-46", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}x,&0<x<1\\1,&1\le x<2\end{cases}$ 를 푸리에 사인 급수로 전개할 때 계수 $b_n$ 을 구하시오.",
  hint=r"$b_n=\int_0^1x\sin\frac{n\pi x}{2}dx+\int_1^2\sin\frac{n\pi x}{2}dx$. 이번에는 $\cos\frac{n\pi}{2}$ 항이 지워져요.",
  ans=r"$b_n=\dfrac{4}{n^2\pi^2}\sin\dfrac{n\pi}{2}+\dfrac{2(-1)^{n+1}}{n\pi}$",
  sol=[r"$\int_0^1x\sin\frac{n\pi x}{2}dx=-\frac{2}{n\pi}\cos\frac{n\pi}{2}+\frac{4}{n^2\pi^2}\sin\frac{n\pi}{2}$",
       r"$\int_1^2\sin\frac{n\pi x}{2}dx=-\frac{2}{n\pi}\left(\cos n\pi-\cos\frac{n\pi}{2}\right)$",
       r"합: $b_n=\frac{4}{n^2\pi^2}\sin\frac{n\pi}{2}-\frac{2(-1)^n}{n\pi}$ ($\frac1n$ 항은 기함수 확장이 $x=\pm2$ 에서 끊기기 때문)"],
  check=_c)


def _c():
    sgn = lambda kk: 1 if kk % 4 in (0, 3) else -1
    N = 20000
    s = mp.fsum(sgn(kk)/mp.mpf(2*kk + 1)**2 for kk in range(N))
    assert abs(s - mp.sqrt(2)*mp.pi**2/16) < 1e-6
    val = 4/mp.pi*mp.fsum(mp.sin(j*mp.pi/2)*mp.sin(j*mp.pi/4)/mp.mpf(j)**2 for j in range(1, 40001))
    assert abs(val - mp.pi/4) < 1e-6
P(id="F4-47", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}x,&0<x<\frac\pi2\\\pi-x,&\frac\pi2\le x<\pi\end{cases}$ 의 사인 급수 $f(x)=\dfrac4\pi\displaystyle\sum_{k=0}^\infty\frac{(-1)^k}{(2k+1)^2}\sin(2k+1)x$ 에 $x=\dfrac\pi4$ 를 대입해 $1-\dfrac1{3^2}-\dfrac1{5^2}+\dfrac1{7^2}+\dfrac1{9^2}-\dfrac1{11^2}-\cdots$ (부호가 $+,-,-,+$ 로 반복)의 값을 구하시오.",
  hint=r"$\sin\frac{(2k+1)\pi}{4}=\frac{\sqrt2}{2}\times(+,+,-,-,\dots)$ 이고 여기에 $(-1)^k$ 를 곱하면 부호가 $+,-,-,+$ 로 반복돼요. $f\left(\frac\pi4\right)=\frac\pi4$.",
  ans=r"$\dfrac{\sqrt2\,\pi^2}{16}$",
  sol=[r"$x=\frac\pi4$: $\frac\pi4=\frac4\pi\cdot\frac{\sqrt2}{2}\left(1-\frac{1}{3^2}-\frac{1}{5^2}+\frac{1}{7^2}+\cdots\right)$",
       r"합 $S=\frac\pi4\cdot\frac{\pi}{4}\cdot\frac{2}{\sqrt2}=\frac{\pi^2}{8\sqrt2}=\frac{\sqrt2\pi^2}{16}$"],
  check=_c)


def _c():
    assert 2/pi*integrate(sin(x), (x, 0, pi)) == 4/pi
    for j in (1, 2, 3):
        assert 2/pi*integrate(sin(x)*cos(2*j*x), (x, 0, pi)) == -R(4, 4*j**2 - 1)/pi
        assert 2/pi*integrate(sin(x)*sin(2*j*x), (x, 0, pi)) == 0
        assert 2/pi*integrate(sin(x)*cos((2*j - 1)*x), (x, 0, pi)) == 0
P(id="F4-48", ch=12, sec="12.3", type="12-half",
  src=r"수업 12.3 반구간 전개 (i)(ii)(iii) · 새 문제",
  q=r"$f(x)=\sin x\ (0<x<\pi)$ 를 (i) 사인 급수, (ii) 코사인 급수, (iii) 주기 $\pi$ 인 푸리에 급수(그대로 반복하는 확장)로 각각 전개하고, (ii) 와 (iii) 이 같은 급수가 되는 이유를 쓰시오.",
  hint=r"(iii) 은 $p=\frac\pi2$: $a_n=\frac2\pi\int_0^\pi\sin x\cos2nx\,dx$, $b_n=\frac2\pi\int_0^\pi\sin x\sin2nx\,dx$. 세 확장의 그래프를 그려 비교해요.",
  ans=r"(i) $\sin x$ (한 항) $\quad$ (ii)·(iii) $\dfrac2\pi-\dfrac4\pi\displaystyle\sum_{n=1}^\infty\frac{\cos2nx}{4n^2-1}$ — 우함수 확장 $|\sin x|$ 가 이미 주기 $\pi$ 라서 두 확장이 같은 함수예요.",
  sol=[r"(i) 기함수 확장은 $\sin x$ 그대로 → $b_1=1$, 나머지 $0$",
       r"(ii) $a_0=\frac4\pi$, 홀수 차수 $a_{2n-1}=0$, 짝수 차수 $a_{2n}=\frac2\pi\int_0^\pi\sin x\cos2nx\,dx=-\frac{4}{\pi(4n^2-1)}$",
       r"(iii) $a_0=\frac4\pi$, $a_n=-\frac{4}{\pi(4n^2-1)}$, $b_n=\frac2\pi\int_0^\pi\sin x\sin2nx\,dx=0$",
       r"우함수 확장도, 주기 $\pi$ 로 그대로 반복한 확장도 모두 $|\sin x|$ 이므로 (ii) 와 (iii) 은 같은 급수예요."],
  check=_c)
