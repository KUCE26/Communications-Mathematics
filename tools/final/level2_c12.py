"""기말 2단계 · 표준 추가분 — Ch.12 직교함수와 푸리에 급수: F2-31 ~ F2-48"""
from lib import *  # noqa: F401,F403


# ───────── 12.1 직교함수 ─────────
def _c():
    assert integrate(cos(x)*sin(x)**2, (x, 0, pi)) == 0
    assert EQ(sqrt(integrate(cos(x)**2, (x, 0, pi))), sqrt(pi/2))
    assert EQ(integrate(sin(x)**4, (x, 0, pi)), 3*pi/8)
P(id="F2-31", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 예제 유형 · 새 문제",
  q=r"구간 $[0,\pi]$ 에서 $f_1(x)=\cos x$ 와 $f_2(x)=\sin^2x$ 가 직교함을 보이고, $\|f_1\|$ 과 $\|f_2\|$ 를 구하시오.",
  hint=r"$\cos x\sin^2x$ 는 $u=\sin x$ 치환. $\sin^4x=\left(\frac{1-\cos2x}{2}\right)^2$ 으로 차수를 낮춰요.",
  ans=r"$(f_1,f_2)=0$, $\ \|f_1\|=\sqrt{\dfrac\pi2}$, $\ \|f_2\|=\sqrt{\dfrac{3\pi}8}$",
  sol=[r"$(f_1,f_2)=\int_0^\pi\sin^2x\cos x\,dx=\left[\frac{\sin^3x}{3}\right]_0^\pi=0$",
       r"$\|f_1\|^2=\int_0^\pi\cos^2x\,dx=\frac\pi2$",
       r"$\|f_2\|^2=\int_0^\pi\sin^4x\,dx=\int_0^\pi\left(\frac38-\frac{\cos2x}{2}+\frac{\cos4x}{8}\right)dx=\frac{3\pi}{8}$"],
  check=_c)


def _c():
    assert integrate(cos(nn*pi*x/3), (x, 0, 3)) == 0
    assert integrate(cos(pi*x/3)*cos(2*pi*x/3), (x, 0, 3)) == 0 and integrate(cos(2*pi*x/3)*cos(5*pi*x/3), (x, 0, 3)) == 0
    assert integrate(1, (x, 0, 3)) == 3 and EQ(integrate(cos(nn*pi*x/3)**2, (x, 0, 3)), R(3, 2))
P(id="F2-32", ch=12, sec="12.1", type="12-ortho",
  src=r"숙제 12.1 #11 유형 · 새 문제",
  q=r"집합 $\left\{1,\ \cos\dfrac{n\pi x}{3}\right\}\ (n=1,2,3,\dots)$ 이 구간 $[0,3]$ 에서 직교집합임을 보이고, 각 함수의 노름을 구하시오.",
  hint=r"$\cos a\cos b=\frac12[\cos(a-b)+\cos(a+b)]$ 로 바꿔 적분해요. $m\ne n$ 이면 $\sin(m\pm n)\pi=0$.",
  ans=r"서로 다른 두 함수의 내적은 모두 $0$, $\ \|1\|=\sqrt3$, $\ \left\|\cos\dfrac{n\pi x}{3}\right\|=\sqrt{\dfrac32}$",
  sol=[r"$\left(1,\cos\frac{n\pi x}3\right)=\int_0^3\cos\frac{n\pi x}{3}\,dx=\frac{3}{n\pi}\sin n\pi=0$",
       r"$m\ne n$: $\int_0^3\cos\frac{m\pi x}3\cos\frac{n\pi x}{3}\,dx=\frac12\left[\frac{3\sin(m-n)\pi}{(m-n)\pi}+\frac{3\sin(m+n)\pi}{(m+n)\pi}\right]=0$",
       r"$\|1\|^2=\int_0^3dx=3$, $\ \left\|\cos\frac{n\pi x}{3}\right\|^2=\int_0^3\frac{1+\cos\frac{2n\pi x}3}{2}\,dx=\frac32$"],
  check=_c)


def _c():
    P1, P3 = x, (5*x**3 - 3*x)/2
    c1 = integrate(x**3*P1, (x, -1, 1))/integrate(P1**2, (x, -1, 1))
    c3 = integrate(x**3*P3, (x, -1, 1))/integrate(P3**2, (x, -1, 1))
    assert c1 == R(3, 5) and c3 == R(2, 5) and expand(c1*P1 + c3*P3) == x**3
    assert integrate(P1*P3, (x, -1, 1)) == 0
P(id="F2-33", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 예제 유형 · 새 문제",
  q=r"$P_1(x)=x$ 와 $P_3(x)=\tfrac12(5x^3-3x)$ 는 구간 $[-1,1]$ 에서 직교한다. $x^3=c_1P_1(x)+c_3P_3(x)$ 의 계수 $c_1,\ c_3$ 를 일반화된 푸리에 계수 공식으로 구하시오.",
  hint=r"$c_n=\dfrac{(f,P_n)}{\|P_n\|^2}$. $\|P_1\|^2=\frac23$, $\|P_3\|^2=\frac27$ 이에요.",
  ans=r"$c_1=\dfrac35$, $\ c_3=\dfrac25$",
  sol=[r"$(x^3,P_1)=\int_{-1}^1x^4\,dx=\frac25$ → $c_1=\frac{2/5}{2/3}=\frac35$",
       r"$(x^3,P_3)=\frac12\int_{-1}^1(5x^6-3x^4)\,dx=\frac12\left(\frac{10}7-\frac65\right)=\frac4{35}$ → $c_3=\frac{4/35}{2/7}=\frac25$",
       r"확인: $\frac35x+\frac25\cdot\frac{5x^3-3x}{2}=x^3$"],
  check=_c)


def _c():
    c = symbols('c')
    assert solve(integrate(x*(x + c*x**3), (x, -1, 1)), c) == [-R(5, 3)]
P(id="F2-34", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 예제 유형 · 새 문제",
  q=r"구간 $[-1,1]$ 에서 $f_1(x)=x$ 와 $f_2(x)=x+cx^3$ 이 직교하도록 상수 $c$ 를 정하시오.",
  hint=r"$(f_1,f_2)=\int_{-1}^1(x^2+cx^4)\,dx=0$ 을 $c$ 에 대해 풀어요.",
  ans=r"$c=-\dfrac53$",
  sol=[r"$\int_{-1}^1(x^2+cx^4)\,dx=\frac23+\frac{2c}{5}$",
       r"$\frac23+\frac{2c}5=0$ → $c=-\frac53$ ($f_2=x-\frac53x^3$ 은 $P_3$ 의 상수배)"],
  check=_c)


def _c():
    assert sqrt(integrate(1, (x, -2, 2))) == 2
    assert EQ(integrate(cos(nn*pi*x/2)**2, (x, -2, 2)), 2) and EQ(integrate(sin(nn*pi*x/2)**2, (x, -2, 2)), 2)
P(id="F2-35", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 예제 유형 · 새 문제",
  q=r"직교집합 $\left\{1,\ \cos\dfrac{n\pi x}{2},\ \sin\dfrac{n\pi x}{2}\right\}_{n\ge1}$ (구간 $[-2,2]$) 의 각 함수의 노름을 구하고, 정규직교집합으로 바꾸시오.",
  hint=r"각 함수를 자기 노름으로 나누면 돼요. $\int_{-p}^{p}\cos^2\frac{n\pi x}{p}\,dx=p$.",
  ans=r"$\|1\|=2$, $\ \left\|\cos\frac{n\pi x}2\right\|=\left\|\sin\frac{n\pi x}2\right\|=\sqrt2$ → $\left\{\dfrac12,\ \dfrac{1}{\sqrt2}\cos\dfrac{n\pi x}{2},\ \dfrac{1}{\sqrt2}\sin\dfrac{n\pi x}{2}\right\}$",
  sol=[r"$\|1\|^2=\int_{-2}^2dx=4$ → $\|1\|=2$",
       r"$\left\|\cos\frac{n\pi x}{2}\right\|^2=\int_{-2}^2\frac{1+\cos n\pi x}{2}\,dx=2$, 사인도 같아요 → 노름 $\sqrt2$",
       r"각 함수를 노름으로 나눠 $\frac12,\ \frac{1}{\sqrt2}\cos\frac{n\pi x}2,\ \frac1{\sqrt2}\sin\frac{n\pi x}{2}$"],
  check=_c)


# ───────── 12.2 푸리에 급수 ─────────
def _c():
    assert integrate(x, (x, 0, 1)) == R(1, 2)
    assert EQ(integrate(x*cos(nn*pi*x), (x, 0, 1)), ((-1)**nn - 1)/(nn**2*pi**2))
    assert EQ(integrate(x*sin(nn*pi*x), (x, 0, 1)), (-1)**(nn + 1)/(nn*pi))
P(id="F2-36", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 예제 1 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}0,&-1<x<0\\x,&0\le x<1\end{cases}$ 의 푸리에 급수를 구하시오. ($p=1$)",
  hint=r"$a_0=\int_{-1}^1f\,dx$, $a_n=\int_0^1x\cos n\pi x\,dx$, $b_n=\int_0^1x\sin n\pi x\,dx$ 를 각각 부분적분해요.",
  ans=r"$f(x)\sim\dfrac14+\sum_{n=1}^\infty\left[\dfrac{(-1)^n-1}{n^2\pi^2}\cos n\pi x+\dfrac{(-1)^{n+1}}{n\pi}\sin n\pi x\right]$",
  sol=[r"$a_0=\int_0^1x\,dx=\frac12$ → 상수항 $\frac14$",
       r"$a_n=\left[\frac{x\sin n\pi x}{n\pi}\right]_0^1+\left[\frac{\cos n\pi x}{n^2\pi^2}\right]_0^1=\frac{(-1)^n-1}{n^2\pi^2}$",
       r"$b_n=\left[-\frac{x\cos n\pi x}{n\pi}\right]_0^1+\left[\frac{\sin n\pi x}{n^2\pi^2}\right]_0^1=\frac{(-1)^{n+1}}{n\pi}$"],
  check=_c)


def _c():
    assert 2*integrate(x**2, (x, 0, 1)) == R(2, 3)
    assert EQ(2*integrate(x**2*cos(nn*pi*x), (x, 0, 1)), 4*(-1)**nn/(nn**2*pi**2))
    assert abs(mp.nsum(lambda kk: (-1)**(kk + 1)/kk**2, [1, mp.inf]) - mp.pi**2/12) < 1e-12
P(id="F2-37", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 예제 유형 · 새 문제",
  q=r"$f(x)=x^2\ (-1<x<1)$ 의 푸리에 급수를 구하고, $x=0$ 을 대입해 $\displaystyle\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n^2}$ 의 값을 구하시오.",
  hint=r"우함수, $p=1$: $a_0=2\int_0^1x^2\,dx$, $a_n=2\int_0^1x^2\cos n\pi x\,dx$ (부분적분 두 번).",
  ans=r"$x^2\sim\dfrac13+\dfrac{4}{\pi^2}\sum_{n=1}^\infty\dfrac{(-1)^n}{n^2}\cos n\pi x$, $\ \sum_{n=1}^\infty\dfrac{(-1)^{n+1}}{n^2}=\dfrac{\pi^2}{12}$",
  sol=[r"$a_0=\frac23$ → 상수항 $\frac13$, $\ b_n=0$",
       r"$a_n=2\left[\frac{2x\cos n\pi x}{n^2\pi^2}\right]_0^1=\frac{4(-1)^n}{n^2\pi^2}$ (나머지 경계항은 $\sin n\pi=0$)",
       r"$x=0$ (연속): $0=\frac13+\frac4{\pi^2}\sum\frac{(-1)^n}{n^2}$ → $\sum\frac{(-1)^{n+1}}{n^2}=\frac{\pi^2}{12}$"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate(pi**2 - x**2, (x, 0, pi)), 4*pi**2/3)
    assert EQ(2/pi*integrate((pi**2 - x**2)*cos(nn*x), (x, 0, pi)), 4*(-1)**(nn + 1)/nn**2)
P(id="F2-38", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 예제 유형 · 새 문제",
  q=r"$f(x)=\pi^2-x^2\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하시오.",
  hint=r"우함수라 $b_n=0$. $a_n=\frac2\pi\int_0^\pi(\pi^2-x^2)\cos nx\,dx$ 에서 $\pi^2\cos nx$ 부분은 적분하면 $0$ 이에요.",
  ans=r"$\pi^2-x^2\sim\dfrac{2\pi^2}{3}+4\sum_{n=1}^\infty\dfrac{(-1)^{n+1}}{n^2}\cos nx$",
  sol=[r"$a_0=\frac2\pi\left(\pi^3-\frac{\pi^3}{3}\right)=\frac{4\pi^2}{3}$ → 상수항 $\frac{2\pi^2}{3}$",
       r"$a_n=-\frac2\pi\int_0^\pi x^2\cos nx\,dx=-\frac2\pi\cdot\frac{2\pi(-1)^n}{n^2}=\frac{4(-1)^{n+1}}{n^2}$"],
  check=_c)


def _c():
    fl, fr = -x, sympify(1)
    assert (limit(fl, x, 0, '-') + 1)/2 == R(1, 2)
    assert (1 + limit(fl, x, -2, '+'))/2 == R(3, 2)
P(id="F2-39", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 수렴 정리 · 새 문제",
  q=r"$f(x)=\begin{cases}-x,&-2<x<0\\1,&0\le x<2\end{cases}$ 의 푸리에 급수(주기 $4$)가 $x=0$, $x=1$, $x=2$ 에서 수렴하는 값을 각각 구하시오.",
  hint=r"연속인 점은 함숫값, 불연속점은 좌·우극한의 평균. $x=2$ 에서는 $f(2-)$ 와 $f(-2+)$ 를 써요.",
  ans=r"$x=0$: $\dfrac12$,  $x=1$: $1$,  $x=2$: $\dfrac32$",
  sol=[r"$x=0$: $f(0-)=0$, $f(0+)=1$ → $\frac12$",
       r"$x=1$: 연속 → $f(1)=1$",
       r"$x=2$: $f(2-)=1$, 주기 확장으로 $f(2+)=f(-2+)=2$ → $\frac{1+2}{2}=\frac32$"],
  check=_c)


def _c():
    f = cos(x)**2
    assert 1/pi*integrate(f, (x, -pi, pi)) == 1
    assert 1/pi*integrate(f*cos(2*x), (x, -pi, pi)) == R(1, 2)
    assert 1/pi*integrate(f*cos(x), (x, -pi, pi)) == 0 and 1/pi*integrate(f*cos(4*x), (x, -pi, pi)) == 0
P(id="F2-40", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 예제 유형 · 새 문제",
  q=r"$f(x)=\cos^2x\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하시오.",
  hint=r"적분하지 않아도 돼요. 반각공식 $\cos^2x=\frac{1+\cos2x}{2}$ 가 곧 푸리에 급수예요.",
  ans=r"$\cos^2x=\dfrac12+\dfrac12\cos2x$ $\ (a_0=1,\ a_2=\tfrac12$, 나머지 계수 $0)$",
  sol=[r"$\cos^2x=\frac12+\frac12\cos2x$ 는 이미 유한한 삼각급수",
       r"푸리에 급수는 유일하므로 $\frac{a_0}{2}=\frac12$, $a_2=\frac12$, 그 밖의 $a_n=b_n=0$"],
  check=_c)


def _c():
    f = x**2 + x
    assert EQ(1/pi*integrate(f, (x, -pi, pi)), 2*pi**2/3)
    assert EQ(1/pi*integrate(f*cos(nn*x), (x, -pi, pi)), 4*(-1)**nn/nn**2)
    assert EQ(1/pi*integrate(f*sin(nn*x), (x, -pi, pi)), 2*(-1)**(nn + 1)/nn)
P(id="F2-41", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 예제 유형 · 새 문제",
  q=r"$f(x)=x^2+x\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하시오.",
  hint=r"우함수 부분 $x^2$ 은 코사인 항만, 기함수 부분 $x$ 는 사인 항만 만들어요. 따로 구해 더해요.",
  ans=r"$x^2+x\sim\dfrac{\pi^2}{3}+\sum_{n=1}^\infty\left[\dfrac{4(-1)^n}{n^2}\cos nx+\dfrac{2(-1)^{n+1}}{n}\sin nx\right]$",
  sol=[r"$x^2$: $a_0=\frac2\pi\int_0^\pi x^2\,dx=\frac{2\pi^2}{3}$, $\ a_n=\frac2\pi\int_0^\pi x^2\cos nx\,dx=\frac{4(-1)^n}{n^2}$",
       r"$x$: $b_n=\frac2\pi\int_0^\pi x\sin nx\,dx=\frac{2(-1)^{n+1}}{n}$",
       r"선형성으로 두 급수를 더해요."],
  check=_c)


def _c():
    assert abs(mp.nsum(lambda kk: (-1)**kk/(2*kk + 1), [0, mp.inf]) - mp.pi/4) < 1e-12
P(id="F2-42", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 예제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}-1,&-\pi<x<0\\1,&0<x<\pi\end{cases}$ 의 푸리에 급수 $\dfrac4\pi\displaystyle\sum_{k=0}^\infty\frac{\sin(2k+1)x}{2k+1}$ 에 $x=\dfrac\pi2$ 를 대입해 $\displaystyle\sum_{k=0}^\infty\frac{(-1)^k}{2k+1}$ 의 값을 구하시오.",
  hint=r"$x=\frac\pi2$ 는 연속인 점이라 급수의 합이 $f\left(\frac\pi2\right)=1$ 이에요. $\sin\frac{(2k+1)\pi}{2}=(-1)^k$.",
  ans=r"$\dfrac\pi4$",
  sol=[r"$x=\frac\pi2$ 에서 $f$ 는 연속 → $1=\frac4\pi\sum_{k=0}^\infty\frac{\sin\frac{(2k+1)\pi}2}{2k+1}=\frac4\pi\sum_{k=0}^\infty\frac{(-1)^k}{2k+1}$",
       r"$\sum_{k=0}^\infty\frac{(-1)^k}{2k+1}=1-\frac13+\frac15-\cdots=\frac\pi4$"],
  check=_c)


# ───────── 12.3 푸리에 코사인·사인 급수 ─────────
def _c():
    assert 2/pi*integrate(pi - x, (x, 0, pi)) == pi
    assert EQ(2/pi*integrate((pi - x)*cos(nn*x), (x, 0, pi)), 2*(1 - (-1)**nn)/(pi*nn**2))
P(id="F2-43", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 예제 유형 · 새 문제",
  q=r"$f(x)=\pi-x\ (0<x<\pi)$ 를 푸리에 코사인 급수로 전개하시오.",
  hint=r"$a_0=\frac2\pi\int_0^\pi(\pi-x)\,dx$, $\ a_n=\frac2\pi\int_0^\pi(\pi-x)\cos nx\,dx$.",
  ans=r"$\pi-x\sim\dfrac\pi2+\dfrac2\pi\sum_{n=1}^\infty\dfrac{1-(-1)^n}{n^2}\cos nx=\dfrac\pi2+\dfrac4\pi\sum_{k=1}^\infty\dfrac{\cos(2k-1)x}{(2k-1)^2}$",
  sol=[r"$a_0=\frac2\pi\cdot\frac{\pi^2}{2}=\pi$ → 상수항 $\frac\pi2$",
       r"$a_n=\frac2\pi\left[\frac{(\pi-x)\sin nx}{n}\right]_0^\pi+\frac{2}{n\pi}\int_0^\pi\sin nx\,dx=\frac{2(1-(-1)^n)}{\pi n^2}$",
       r"홀수 $n$ 만 남아 $\frac{4}{\pi n^2}$"],
  check=_c)


def _c():
    assert 2*integrate(1, (x, 0, R(1, 2))) == 1
    assert EQ(2*integrate(cos(nn*pi*x), (x, 0, R(1, 2))), 2*sin(nn*pi/2)/(nn*pi))
P(id="F2-44", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 예제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&0<x<\frac12\\0,&\frac12<x<1\end{cases}$ 을 푸리에 코사인 급수로 전개하시오.",
  hint=r"$L=1$: $a_n=2\int_0^1f(x)\cos n\pi x\,dx=2\int_0^{1/2}\cos n\pi x\,dx$.",
  ans=r"$f(x)\sim\dfrac12+\dfrac2\pi\sum_{n=1}^\infty\dfrac{\sin\frac{n\pi}{2}}{n}\cos n\pi x$",
  sol=[r"$a_0=2\int_0^{1/2}dx=1$ → 상수항 $\frac12$",
       r"$a_n=2\left[\frac{\sin n\pi x}{n\pi}\right]_0^{1/2}=\frac{2}{n\pi}\sin\frac{n\pi}2$ (짝수 $n$ 은 $0$, 홀수 $n$ 은 $\pm\frac{2}{n\pi}$)"],
  check=_c)


def _c():
    assert EQ(2*integrate(sin(nn*pi*x), (x, 0, R(1, 2))), 2*(1 - cos(nn*pi/2))/(nn*pi))
P(id="F2-45", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 예제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&0<x<\frac12\\0,&\frac12<x<1\end{cases}$ 을 푸리에 사인 급수로 전개하시오.",
  hint=r"$b_n=2\int_0^{1/2}\sin n\pi x\,dx$.",
  ans=r"$f(x)\sim\dfrac2\pi\sum_{n=1}^\infty\dfrac{1-\cos\frac{n\pi}{2}}{n}\sin n\pi x$",
  sol=[r"$b_n=2\left[-\frac{\cos n\pi x}{n\pi}\right]_0^{1/2}=\frac{2}{n\pi}\left(1-\cos\frac{n\pi}{2}\right)$",
       r"$n=1,2,3,4$ 에서 $1-\cos\frac{n\pi}2=1,\ 2,\ 1,\ 0$ 이 반복돼요."],
  check=_c)


def _c():
    assert 2/pi*integrate(x, (x, 0, pi)) == pi
    assert 2/pi*integrate(x*cos(2*nn*x), (x, 0, pi)) == 0
    assert EQ(2/pi*integrate(x*sin(2*nn*x), (x, 0, pi)), -1/nn)
P(id="F2-46", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 반구간 전개 · 새 문제",
  q=r"$f(x)=x\ (0<x<\pi)$ 를 주기 $\pi$ 인 푸리에 급수(코사인·사인을 모두 쓰는 반구간 전개)로 나타내시오.",
  hint=r"주기 $2p=\pi$ → $p=\frac\pi2$. 구간 $(0,\pi)$ 에서 $a_n=\frac2\pi\int_0^\pi x\cos2nx\,dx$, $b_n=\frac2\pi\int_0^\pi x\sin2nx\,dx$.",
  ans=r"$x\sim\dfrac\pi2-\sum_{n=1}^\infty\dfrac{\sin2nx}{n}$",
  sol=[r"$a_0=\frac2\pi\int_0^\pi x\,dx=\pi$ → 상수항 $\frac\pi2$",
       r"$a_n=\frac2\pi\left[\frac{x\sin2nx}{2n}+\frac{\cos2nx}{4n^2}\right]_0^\pi=0$",
       r"$b_n=\frac2\pi\left[-\frac{x\cos2nx}{2n}+\frac{\sin2nx}{4n^2}\right]_0^\pi=\frac2\pi\cdot\left(-\frac{\pi}{2n}\right)=-\frac1n$"],
  check=_c)


def _c():
    a = lambda m: 2/pi*integrate(sin(x)*cos(m*x), (x, 0, pi))
    assert a(0) == 4/pi and a(1) == 0 and a(2) == -4/(3*pi) and a(3) == 0 and a(4) == -4/(15*pi)
P(id="F2-47", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 예제 유형 · 새 문제",
  q=r"$f(x)=\sin x\ (0<x<\pi)$ 를 푸리에 코사인 급수로 전개하시오.",
  hint=r"$\sin x\cos nx=\frac12[\sin(1+n)x+\sin(1-n)x]$. $n=1$ 은 따로 계산해요.",
  ans=r"$\sin x\sim\dfrac2\pi-\dfrac4\pi\sum_{k=1}^\infty\dfrac{\cos2kx}{4k^2-1}$",
  sol=[r"$a_0=\frac4\pi$ → 상수항 $\frac2\pi$, $\ a_1=\frac1\pi\int_0^\pi\sin2x\,dx=0$",
       r"$n\ge2$: $a_n=\frac1\pi\left[-\frac{\cos(1+n)x}{1+n}-\frac{\cos(1-n)x}{1-n}\right]_0^\pi=\frac{2(1+(-1)^n)}{\pi(1-n^2)}$",
       r"홀수 $n$ 은 $0$, 짝수 $n=2k$ 는 $-\frac{4}{\pi(4k^2-1)}$"],
  check=_c)


def _c():
    assert abs(mp.nsum(lambda kk: 1/(2*kk - 1)**2, [1, mp.inf]) - mp.pi**2/8) < 1e-12
    assert EQ(integrate(x*cos(nn*pi*x/2), (x, 0, 2)), 4*((-1)**nn - 1)/(nn**2*pi**2))
P(id="F2-48", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 예제 유형 · 새 문제",
  q=r"$f(x)=x\ (0<x<2)$ 의 코사인 급수 $x\sim1-\dfrac{8}{\pi^2}\displaystyle\sum_{k=1}^\infty\frac{1}{(2k-1)^2}\cos\frac{(2k-1)\pi x}{2}$ 에 $x=0$ 을 대입해 $\displaystyle\sum_{k=1}^\infty\frac{1}{(2k-1)^2}$ 을 구하시오.",
  hint=r"우함수 확장 $|x|$ 는 $x=0$ 에서 연속이라 급수의 합이 $0$ 이에요.",
  ans=r"$\dfrac{\pi^2}{8}$",
  sol=[r"우함수 확장은 $x=0$ 에서 연속 → $0=1-\frac{8}{\pi^2}\sum_{k=1}^\infty\frac{1}{(2k-1)^2}$",
       r"$\sum_{k=1}^\infty\frac{1}{(2k-1)^2}=\frac{\pi^2}{8}$"],
  check=_c)
