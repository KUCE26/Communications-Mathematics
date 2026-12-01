"""기말 4단계 · 심화 추가분 — Ch.12 직교함수와 푸리에 급수: F4-31 ~ F4-48"""
from lib import *  # noqa: F401,F403

c = symbols('c', real=True)


# ───────── 12.1 직교함수 ─────────
def _c():
    assert integrate(cos(2*t), (t, 0, pi)) == 0 and integrate(cos(t)*cos(2*t), (t, 0, pi)) == 0
    assert integrate(cos(2*t)**2, (t, 0, pi)) == pi/2 and integrate(1, (t, 0, pi)) == pi
P(id="F4-31", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 가중함수 · 새 문제",
  q=r"$T_0=1$, $T_1=x$, $T_2=2x^2-1$ 이 구간 $[-1,1]$ 에서 가중함수 $w(x)=\dfrac{1}{\sqrt{1-x^2}}$ 에 대해 서로 직교함을 치환 $x=\cos\theta$ 로 보이고, 가중 노름 $\|T_0\|$, $\|T_2\|$ 를 구하시오.",
  hint=r"$x=\cos\theta$ 이면 $\frac{dx}{\sqrt{1-x^2}}=-d\theta$, $T_1=\cos\theta$, $T_2=\cos2\theta$ 가 돼요. 구간은 $\theta:\pi\to0$.",
  ans=r"가중 내적이 모두 $0$, $\ \|T_0\|=\sqrt\pi$, $\ \|T_2\|=\sqrt{\dfrac\pi2}$",
  sol=[r"$\int_{-1}^1\frac{T_mT_n}{\sqrt{1-x^2}}\,dx=\int_0^\pi\cos m\theta\cos n\theta\,d\theta$ ($T_n(\cos\theta)=\cos n\theta$)",
       r"$m\ne n$ 이면 $0$: $\int_0^\pi\cos2\theta\,d\theta=0$, $\int_0^\pi\cos\theta\cos2\theta\,d\theta=0$, $\int_0^\pi\cos\theta\,d\theta=0$",
       r"$\|T_0\|^2=\int_0^\pi d\theta=\pi$, $\ \|T_2\|^2=\int_0^\pi\cos^22\theta\,d\theta=\frac\pi2$"],
  check=_c)


def _c():
    E = integrate((x - c*sin(x))**2, (x, -pi, pi))
    assert solve(diff(E, c), c) == [2]
    assert EQ(E.subs(c, 2), 2*pi**3/3 - 4*pi)
    assert 1/pi*integrate(x*sin(x), (x, -pi, pi)) == 2
P(id="F4-32", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 개념 (최소제곱 근사) · 새 문제",
  q=r"구간 $[-\pi,\pi]$ 에서 제곱오차 $E(c)=\displaystyle\int_{-\pi}^{\pi}(x-c\sin x)^2\,dx$ 를 최소로 하는 상수 $c$ 와 그때의 최솟값을 구하고, $c$ 가 $f(x)=x$ 의 푸리에 계수 $b_1$ 과 같음을 확인하시오.",
  hint=r"$E(c)$ 를 전개하면 $c$ 의 이차식이에요. $\int_{-\pi}^\pi x\sin x\,dx=2\pi$, $\int_{-\pi}^{\pi}\sin^2x\,dx=\pi$.",
  ans=r"$c=2\ (=b_1)$, 최솟값 $\dfrac{2\pi^3}{3}-4\pi$",
  sol=[r"$E(c)=\int x^2\,dx-2c\int x\sin x\,dx+c^2\int\sin^2x\,dx=\frac{2\pi^3}{3}-4\pi c+\pi c^2$",
       r"$E'(c)=-4\pi+2\pi c=0$ → $c=2$, $\ E(2)=\frac{2\pi^3}{3}-4\pi$",
       r"$b_1=\frac1\pi\int_{-\pi}^\pi x\sin x\,dx=2$: 푸리에 계수는 제곱오차를 최소로 하는 계수예요."],
  check=_c)


def _c():
    cn = lambda j: integrate(sqrt(2/pi)*sin(j*x), (x, 0, pi))
    for j in (1, 2, 3):
        assert EQ(cn(j), sqrt(2/pi)*(1 - (-1)**j)/j)
    assert abs(mp.nsum(lambda kk: 1/(2*kk - 1)**2, [1, mp.inf]) - mp.pi**2/8) < 1e-12
P(id="F4-33", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 개념 (파세발) · 새 문제",
  q=r"$\phi_n(x)=\sqrt{\dfrac2\pi}\sin nx$ 는 $[0,\pi]$ 에서 정규직교집합이다. $f(x)=1$ 의 계수 $c_n=(f,\phi_n)$ 을 구하고, 파세발 등식 $\|f\|^2=\displaystyle\sum_{n=1}^\infty c_n^2$ 을 이용해 $\displaystyle\sum_{k=1}^\infty\frac{1}{(2k-1)^2}$ 을 구하시오.",
  hint=r"$c_n=\sqrt{\frac2\pi}\int_0^\pi\sin nx\,dx$. $\|f\|^2=\int_0^\pi1\,dx=\pi$.",
  ans=r"$c_n=\sqrt{\dfrac2\pi}\cdot\dfrac{1-(-1)^n}{n}$, $\ \sum_{k=1}^\infty\dfrac{1}{(2k-1)^2}=\dfrac{\pi^2}{8}$",
  sol=[r"$c_n=\sqrt{\frac2\pi}\cdot\frac{1-(-1)^n}{n}$ → 홀수 $n$ 에서 $\sqrt{\frac2\pi}\cdot\frac2n$, 짝수 $n$ 에서 $0$",
       r"$\sum c_n^2=\frac2\pi\sum_{k=1}^\infty\frac{4}{(2k-1)^2}=\|f\|^2=\pi$",
       r"$\sum_{k=1}^\infty\frac{1}{(2k-1)^2}=\frac{\pi^2}{8}$"],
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
    assert 1/pi*integrate(x**4, (x, -pi, pi)) == 2*pi**4/5
    assert EQ((2*pi**4/5 - (2*pi**2/3)**2/2)/16, pi**4/90)
    assert abs(mp.zeta(4) - mp.pi**4/90) < 1e-12
P(id="F4-35", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 (파세발) 유형 · 새 문제",
  q=r"$f(x)=x^2\ (-\pi<x<\pi)$ 의 푸리에 급수 $x^2\sim\dfrac{\pi^2}{3}+4\displaystyle\sum_{n=1}^\infty\frac{(-1)^n}{n^2}\cos nx$ 에 파세발 항등식 $\dfrac1\pi\displaystyle\int_{-\pi}^{\pi}f^2dx=\frac{a_0^2}{2}+\sum_{n=1}^\infty(a_n^2+b_n^2)$ 을 적용해 $\displaystyle\sum_{n=1}^\infty\frac1{n^4}$ 을 구하시오.",
  hint=r"$a_0=\frac{2\pi^2}{3}$ (상수항의 두 배), $a_n=\frac{4(-1)^n}{n^2}$, $b_n=0$.",
  ans=r"$\dfrac{\pi^4}{90}$",
  sol=[r"좌변: $\frac1\pi\int_{-\pi}^\pi x^4\,dx=\frac{2\pi^4}{5}$",
       r"우변: $\frac12\left(\frac{2\pi^2}{3}\right)^2+\sum\frac{16}{n^4}=\frac{2\pi^4}{9}+16\sum\frac{1}{n^4}$",
       r"$16\sum\frac1{n^4}=\frac{2\pi^4}{5}-\frac{2\pi^4}{9}=\frac{8\pi^4}{45}$ → $\sum\frac{1}{n^4}=\frac{\pi^4}{90}$"],
  check=_c)


def _c():
    b = lambda j: 2/pi*integrate(x*cos(x)*sin(j*x), (x, 0, pi))
    assert b(1) == -R(1, 2)
    for j in (2, 3, 4, 5):
        assert b(j) == R((-1)**j*2*j, j**2 - 1)
P(id="F4-36", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 (항별 미분) 유형 · 새 문제",
  q=r"$x\sin x=1-\dfrac12\cos x+2\displaystyle\sum_{n=2}^\infty\frac{(-1)^{n+1}}{n^2-1}\cos nx\ (-\pi\le x\le\pi)$ 를 항별로 미분해 $f(x)=x\cos x\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하시오. 또 항별 미분이 허용되는 이유를 쓰시오.",
  hint=r"$(x\sin x)'=\sin x+x\cos x$. 우변을 미분한 뒤 $\sin x$ 를 이항해요.",
  ans=r"$x\cos x\sim-\dfrac12\sin x+2\displaystyle\sum_{n=2}^\infty\frac{(-1)^nn}{n^2-1}\sin nx$",
  sol=[r"우변 미분: $\frac12\sin x+2\sum_{n=2}^\infty\frac{(-1)^nn}{n^2-1}\sin nx$",
       r"좌변: $\sin x+x\cos x$ → $x\cos x=-\frac12\sin x+2\sum_{n=2}^\infty\frac{(-1)^nn}{n^2-1}\sin nx$",
       r"$x\sin x$ 의 주기 확장은 연속($\pm\pi$ 에서 값이 $0$ 으로 같음)이고 도함수가 조각마다 매끄러워 항별 미분이 허용돼요."],
  check=_c)


def _c():
    assert abs(mp.nsum(lambda kk: (-1)**(kk + 1)/kk**2, [1, mp.inf]) - mp.pi**2/12) < 1e-12
    assert EQ(2/pi*integrate(x**2*cos(nn*x), (x, 0, pi)), 4*(-1)**nn/nn**2)
P(id="F4-37", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 (항별 적분) 유형 · 새 문제",
  q=r"$x=2\displaystyle\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n}\sin nx\ (-\pi<x<\pi)$ 를 $0$ 부터 $x$ 까지 항별로 적분하고 $\displaystyle\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n^2}=\frac{\pi^2}{12}$ 를 이용해 $x^2$ 의 푸리에 급수를 구하시오.",
  hint=r"$\int_0^x\sin nt\,dt=\frac{1-\cos nx}{n}$. 상수 부분의 합을 주어진 급수의 값으로 바꿔요.",
  ans=r"$x^2=\dfrac{\pi^2}{3}+4\displaystyle\sum_{n=1}^\infty\frac{(-1)^n}{n^2}\cos nx$",
  sol=[r"$\frac{x^2}{2}=2\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n}\cdot\frac{1-\cos nx}{n}=2\sum\frac{(-1)^{n+1}}{n^2}-2\sum\frac{(-1)^{n+1}}{n^2}\cos nx$",
       r"$\frac{x^2}{2}=\frac{\pi^2}{6}+2\sum\frac{(-1)^n}{n^2}\cos nx$",
       r"두 배 하면 $x^2=\frac{\pi^2}{3}+4\sum\frac{(-1)^n}{n^2}\cos nx$ (푸리에 급수는 불연속이 있어도 항별 적분이 돼요)"],
  check=_c)


def _c():
    f = x**3 - pi**2*x
    assert EQ(2/pi*integrate(f*sin(nn*x), (x, 0, pi)), 12*(-1)**nn/nn**3)
    assert EQ(1/pi*integrate(f**2, (x, -pi, pi)), 16*pi**6/105)
    assert abs(mp.zeta(6) - mp.pi**6/945) < 1e-12
P(id="F4-38", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 (파세발) 유형 · 새 문제",
  q=r"$f(x)=x^3-\pi^2x\ (-\pi<x<\pi)$ 의 푸리에 계수 $b_n$ 을 구하고, 파세발 항등식을 이용해 $\displaystyle\sum_{n=1}^\infty\frac1{n^6}$ 을 구하시오.",
  hint=r"기함수. $b_n=\frac2\pi\int_0^\pi(x^3-\pi^2x)\sin nx\,dx=\frac{12(-1)^n}{n^3}$. $\int_0^\pi(x^3-\pi^2x)^2dx=\frac{8\pi^7}{105}$.",
  ans=r"$b_n=\dfrac{12(-1)^n}{n^3}$, $\ \sum_{n=1}^\infty\dfrac{1}{n^6}=\dfrac{\pi^6}{945}$",
  sol=[r"부분적분(경계에서 $x^3-\pi^2x=0$): $b_n=\frac2\pi\cdot\frac{6\pi(-1)^n}{n^3}=\frac{12(-1)^n}{n^3}$",
       r"$\frac1\pi\int_{-\pi}^{\pi}f^2\,dx=\frac2\pi\cdot\pi^7\left(\frac17-\frac25+\frac13\right)=\frac{16\pi^6}{105}$",
       r"파세발: $\frac{16\pi^6}{105}=\sum\frac{144}{n^6}$ → $\sum\frac{1}{n^6}=\frac{\pi^6}{945}$"],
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
    Bn = lambda j: R(2*(-1)**(j + 1), j*(2 - j**2))
    xp = sum(Bn(j)*sin(j*t) for j in range(1, 6))
    rhs = sum(R(2*(-1)**(j + 1), j)*sin(j*t) for j in range(1, 6))
    assert EQ(simplify(diff(xp, t, 2) + 2*xp - rhs), 0)
P(id="F4-40", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 예제 (주기적 구동력) 유형 · 새 문제",
  q=r"주기 $2\pi$ 인 구동력 $f(t)=t\ (-\pi<t<\pi)$ 의 푸리에 급수 $f(t)=2\displaystyle\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n}\sin nt$ 를 이용해 $x''+2x=f(t)$ 의 특수해 $x_p(t)$ 를 급수로 구하시오.",
  hint=r"$x_p=\sum B_n\sin nt$ 로 놓고 대입해 $\sin nt$ 의 계수를 비교해요: $(2-n^2)B_n=b_n$.",
  ans=r"$x_p(t)=2\displaystyle\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n(2-n^2)}\sin nt$",
  sol=[r"$x_p=\sum B_n\sin nt$ → $x_p''+2x_p=\sum(2-n^2)B_n\sin nt$",
       r"$(2-n^2)B_n=\frac{2(-1)^{n+1}}{n}$ → $B_n=\frac{2(-1)^{n+1}}{n(2-n^2)}$",
       r"고유진동수 $\sqrt2$ 가 정수가 아니라 $2-n^2\ne0$: 순수 공진이 없어요."],
  check=_c)


def _c():
    assert 1/pi*integrate(x, (x, 0, 2*pi)) == 2*pi
    assert 1/pi*integrate(x*cos(nn*x), (x, 0, 2*pi)) == 0
    assert EQ(1/pi*integrate(x*sin(nn*x), (x, 0, 2*pi)), -2/nn)
P(id="F4-41", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 유형 · 새 문제",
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
    assert integrate(x**2*(pi - x)**2, (x, 0, pi)) == pi**5/30
    assert EQ(2/pi*integrate(x*(pi - x)*sin(nn*x), (x, 0, pi)), 4*(1 - (-1)**nn)/(pi*nn**3))
    s = mp.nsum(lambda kk: 1/(2*kk - 1)**6, [1, mp.inf])
    assert abs(s - mp.pi**6/960) < 1e-12
P(id="F4-43", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 연습문제 (파세발) 유형 · 새 문제",
  q=r"$x(\pi-x)=\dfrac8\pi\displaystyle\sum_{k=1}^\infty\frac{\sin(2k-1)x}{(2k-1)^3}\ (0<x<\pi)$ 에 사인 급수의 파세발 항등식 $\dfrac2\pi\displaystyle\int_0^\pi f(x)^2dx=\sum_{n=1}^\infty b_n^2$ 을 적용해 $\displaystyle\sum_{k=1}^\infty\frac{1}{(2k-1)^6}$ 을 구하시오.",
  hint=r"$\int_0^\pi x^2(\pi-x)^2dx=\pi^5\left(\frac13-\frac12+\frac15\right)=\frac{\pi^5}{30}$. $b_n=\frac{8}{\pi n^3}$ (홀수 $n$).",
  ans=r"$\dfrac{\pi^6}{960}$",
  sol=[r"좌변: $\frac2\pi\cdot\frac{\pi^5}{30}=\frac{\pi^4}{15}$",
       r"우변: $\sum_{k=1}^\infty\frac{64}{\pi^2(2k-1)^6}$",
       r"$\sum_{k=1}^\infty\frac{1}{(2k-1)^6}=\frac{\pi^4}{15}\cdot\frac{\pi^2}{64}=\frac{\pi^6}{960}$"],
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
    xp = -t*cos(3*t)/9
    assert EQ(simplify(diff(xp, t, 2) + 9*xp - R(2, 3)*sin(3*t)), 0)
    assert 2/pi*integrate(t*sin(3*t), (t, 0, pi)) == R(2, 3)
P(id="F4-48", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 예제 (주기적 구동력·공진) 유형 · 새 문제",
  q=r"주기 $2\pi$ 인 구동력 $f(t)=t\ (-\pi<t<\pi)$, $f(t)=2\displaystyle\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n}\sin nt$ 에 대하여 $x''+9x=f(t)$ 를 생각한다. 급수의 몇 번째 항이 순수 공진을 일으키는지 말하고, 그 항에 대한 특수해를 구하시오.",
  hint=r"$\sin nt$ 의 진동수 $n$ 이 고유진동수 $\omega=3$ 과 같을 때 공진이에요. $x''+\omega^2x=F\sin\omega t$ 의 특수해는 $-\frac{F}{2\omega}t\cos\omega t$.",
  ans=r"$n=3$ 항 $\dfrac23\sin3t$ 가 공진을 일으켜요. 그 특수해는 $x_p=-\dfrac19t\cos3t$ (진폭이 $t$ 에 비례해 커짐)",
  sol=[r"$x_p=\sum B_n\sin nt$ 로 두면 $(9-n^2)B_n=b_n$ 인데 $n=3$ 에서 $9-n^2=0$, $b_3=\frac23\ne0$ → 이 꼴로는 풀 수 없어요(공진).",
       r"$x''+9x=\frac23\sin3t$: $x_p=At\cos3t$ 를 넣으면 $-6A\sin3t=\frac23\sin3t$ → $A=-\frac19$",
       r"$x_p=-\frac19t\cos3t$: 시간이 지날수록 진폭이 끝없이 커져요."],
  check=_c)
