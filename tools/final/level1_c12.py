"""기말 1단계 · 기본 추가분 — Ch.12 직교함수와 푸리에 급수: F1-31 ~ F1-48"""
from lib import *  # noqa: F401,F403


# ───────── 12.1 직교함수 ─────────
def _c():
    assert integrate(sin(x)*cos(x), (x, -pi, pi)) == 0
    assert integrate(sin(x)**2, (x, -pi, pi)) == pi
P(id="F1-31", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 기본 공식 · 새 문제",
  q=r"구간 $[-\pi,\pi]$ 에서 $f_1(x)=\sin x$ 와 $f_2(x)=\cos x$ 가 직교함을 보이고, 노름 $\|\sin x\|$ 를 구하시오.",
  hint=r"$\sin x\cos x=\frac12\sin2x$ 는 기함수예요. $\|f\|^2=\int_{-\pi}^{\pi}f(x)^2\,dx$.",
  ans=r"$(f_1,f_2)=0$, $\ \|\sin x\|=\sqrt\pi$",
  sol=[r"$(f_1,f_2)=\int_{-\pi}^{\pi}\sin x\cos x\,dx=\frac12\int_{-\pi}^{\pi}\sin2x\,dx=0$ → 직교",
       r"$\|\sin x\|^2=\int_{-\pi}^{\pi}\sin^2x\,dx=\int_{-\pi}^{\pi}\frac{1-\cos2x}{2}\,dx=\pi$ → $\|\sin x\|=\sqrt\pi$"],
  check=_c)


def _c():
    assert integrate(x, (x, -1, 1)) == 0
    assert sqrt(integrate(1, (x, -1, 1))) == sqrt(2)
    assert EQ(sqrt(integrate(x**2, (x, -1, 1))), sqrt(6)/3)
P(id="F1-32", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 기본 공식 · 새 문제",
  q=r"구간 $[-1,1]$ 에서 $f_1(x)=1$ 과 $f_2(x)=x$ 가 직교함을 보이고, 두 함수의 노름을 각각 구하시오.",
  hint=r"$(f_1,f_2)=\int_{-1}^{1}x\,dx$. 노름은 $\sqrt{\int_{-1}^1f^2\,dx}$ 예요.",
  ans=r"$(f_1,f_2)=0$, $\ \|1\|=\sqrt2$, $\ \|x\|=\dfrac{\sqrt6}{3}$",
  sol=[r"$(f_1,f_2)=\int_{-1}^{1}x\,dx=0$ (기함수) → 직교",
       r"$\|1\|^2=\int_{-1}^11\,dx=2$ → $\|1\|=\sqrt2$",
       r"$\|x\|^2=\int_{-1}^1x^2\,dx=\frac23$ → $\|x\|=\sqrt{\frac23}=\frac{\sqrt6}{3}$"],
  check=_c)


def _c():
    assert integrate(x*x**2, (x, 0, 1)) == R(1, 4)
P(id="F1-33", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 기본 공식 · 새 문제",
  q=r"구간 $[0,1]$ 에서 $f_1(x)=x$ 와 $f_2(x)=x^2$ 의 내적 $(f_1,f_2)$ 를 구하고, 두 함수가 이 구간에서 직교하는지 판별하시오.",
  hint=r"직교는 구간에 따라 달라져요. $(f_1,f_2)=\int_0^1x\cdot x^2\,dx$ 가 $0$ 인지 봐요.",
  ans=r"$(f_1,f_2)=\dfrac14\ne0$ → 직교하지 않아요.",
  sol=[r"$(f_1,f_2)=\int_0^1x^3\,dx=\frac14$",
       r"내적이 $0$ 이 아니므로 $[0,1]$ 에서는 직교하지 않아요. (대칭 구간 $[-2,2]$ 에서는 기함수라 $0$ 이었던 것과 비교)"],
  check=_c)


def _c():
    assert EQ(integrate(sin(nn*pi*x/2)**2, (x, 0, 2)), 1)
    assert integrate(sin(pi*x/2)*sin(pi*x), (x, 0, 2)) == 0
P(id="F1-34", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 기본 공식 · 새 문제",
  q=r"직교집합 $\left\{\sin\dfrac{n\pi x}{2}\right\}_{n=1}^\infty$ (구간 $[0,2]$) 의 노름 $\left\|\sin\dfrac{n\pi x}{2}\right\|$ 를 구하시오.",
  hint=r"$\sin^2\theta=\frac{1-\cos2\theta}{2}$ 로 바꿔 $0$ 부터 $2$ 까지 적분해요.",
  ans=r"$\left\|\sin\dfrac{n\pi x}{2}\right\|=1$",
  sol=[r"$\left\|\sin\frac{n\pi x}2\right\|^2=\int_0^2\frac{1-\cos n\pi x}{2}\,dx=1-\left[\frac{\sin n\pi x}{2n\pi}\right]_0^2=1$",
       r"노름이 $1$ 이라 이 집합은 그대로 정규직교집합이에요."],
  check=_c)


def _c():
    assert simplify(integrate(exp(x)*(x*exp(-x) - exp(-x)), (x, 0, 2))) == 0
P(id="F1-35", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 연습문제 유형 · 새 문제",
  q=r"구간 $[0,2]$ 에서 $f_1(x)=e^x$ 와 $f_2(x)=xe^{-x}-e^{-x}$ 가 직교함을 보이시오.",
  hint=r"곱하면 지수함수가 약분돼요: $e^x(xe^{-x}-e^{-x})=x-1$.",
  ans=r"$(f_1,f_2)=\displaystyle\int_0^2(x-1)\,dx=0$",
  sol=[r"$f_1f_2=e^x\cdot e^{-x}(x-1)=x-1$",
       r"$(f_1,f_2)=\int_0^2(x-1)\,dx=\left[\frac{x^2}{2}-x\right]_0^2=2-2=0$ → 직교"],
  check=_c)


def _c():
    c = lambda m: integrate(x*sin(m*x), (x, 0, pi))/integrate(sin(m*x)**2, (x, 0, pi))
    assert c(1) == 2 and c(2) == -1
P(id="F1-36", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 기본 공식 · 새 문제",
  q=r"$\{\sin nx\}_{n=1}^\infty$ 은 구간 $[0,\pi]$ 에서 직교집합이다. $f(x)=x$ 를 $f(x)=\sum c_n\sin nx$ 로 전개할 때 일반화된 푸리에 계수 $c_1,\ c_2$ 를 구하시오.",
  hint=r"$c_n=\dfrac{(f,\phi_n)}{\|\phi_n\|^2}=\dfrac{\int_0^\pi x\sin nx\,dx}{\int_0^\pi\sin^2nx\,dx}$, 분모는 $\frac\pi2$ 예요.",
  ans=r"$c_1=2$, $\ c_2=-1$",
  sol=[r"$\|\sin nx\|^2=\frac\pi2$",
       r"$\int_0^\pi x\sin x\,dx=\left[-x\cos x+\sin x\right]_0^\pi=\pi$ → $c_1=\frac{\pi}{\pi/2}=2$",
       r"$\int_0^\pi x\sin2x\,dx=\left[-\frac{x\cos2x}{2}+\frac{\sin2x}{4}\right]_0^\pi=-\frac\pi2$ → $c_2=-1$"],
  check=_c)


# ───────── 12.2 푸리에 급수 ─────────
def _c():
    assert 2/pi*integrate(x, (x, 0, pi)) == pi
    assert EQ(2/pi*integrate(x*cos(nn*x), (x, 0, pi)), 2*((-1)**nn - 1)/(pi*nn**2))
P(id="F1-37", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 기본 공식 · 새 문제",
  q=r"$f(x)=|x|\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하시오.",
  hint=r"우함수라 $b_n=0$ 이에요. $a_0=\frac2\pi\int_0^\pi x\,dx$, $a_n=\frac2\pi\int_0^\pi x\cos nx\,dx$.",
  ans=r"$|x|\sim\dfrac\pi2+\dfrac2\pi\sum_{n=1}^\infty\dfrac{(-1)^n-1}{n^2}\cos nx$",
  sol=[r"우함수 → $b_n=0$, $\ a_0=\frac2\pi\int_0^\pi x\,dx=\pi$ → 상수항 $\frac\pi2$",
       r"$a_n=\frac2\pi\left(\left[\frac{x\sin nx}{n}\right]_0^\pi+\left[\frac{\cos nx}{n^2}\right]_0^\pi\right)=\frac{2((-1)^n-1)}{\pi n^2}$ (짝수 $n$ 은 $0$, 홀수 $n$ 은 $-\frac{4}{\pi n^2}$)"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate(sin(nn*x), (x, 0, pi)), 2*(1 - (-1)**nn)/(nn*pi))
P(id="F1-38", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 기본 공식 · 새 문제",
  q=r"$f(x)=\begin{cases}-1,&-\pi<x<0\\1,&0<x<\pi\end{cases}$ 의 푸리에 급수를 구하시오.",
  hint=r"기함수라 $a_0=a_n=0$, $\ b_n=\frac2\pi\int_0^\pi\sin nx\,dx$ 예요.",
  ans=r"$f(x)\sim\dfrac2\pi\sum_{n=1}^\infty\dfrac{1-(-1)^n}{n}\sin nx=\dfrac4\pi\left(\sin x+\dfrac{\sin3x}{3}+\dfrac{\sin5x}{5}+\cdots\right)$",
  sol=[r"기함수 → $a_0=a_n=0$",
       r"$b_n=\frac2\pi\int_0^\pi\sin nx\,dx=\frac2\pi\cdot\frac{1-\cos n\pi}{n}=\frac{2(1-(-1)^n)}{n\pi}$",
       r"짝수 $n$ 은 $0$, 홀수 $n$ 은 $\frac{4}{n\pi}$"],
  check=_c)


def _c():
    assert 1/pi*integrate(x, (x, 0, pi)) == pi/2
    assert EQ(1/pi*integrate(x*sin(nn*x), (x, 0, pi)), (-1)**(nn + 1)/nn)
P(id="F1-39", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 기본 공식 · 새 문제",
  q=r"$f(x)=\begin{cases}0,&-\pi<x<0\\x,&0\le x<\pi\end{cases}$ 의 푸리에 계수 $a_0$ 과 $b_n$ 을 구하시오.",
  hint=r"대칭이 없으니 정의대로: $a_0=\frac1\pi\int_{-\pi}^{\pi}f\,dx$, $b_n=\frac1\pi\int_{-\pi}^{\pi}f\sin nx\,dx$. $f=0$ 인 구간은 빼요.",
  ans=r"$a_0=\dfrac\pi2$, $\ b_n=\dfrac{(-1)^{n+1}}{n}$",
  sol=[r"$a_0=\frac1\pi\int_0^\pi x\,dx=\frac\pi2$",
       r"$b_n=\frac1\pi\int_0^\pi x\sin nx\,dx=\frac1\pi\left[-\frac{x\cos nx}{n}+\frac{\sin nx}{n^2}\right]_0^\pi=-\frac{\cos n\pi}{n}=\frac{(-1)^{n+1}}{n}$"],
  check=_c)


def _c():
    assert (-2 + limit(x**2, x, 0, '+'))/2 == -1
    assert (limit(x**2, x, pi, '-') + (-2))/2 == (pi**2 - 2)/2
P(id="F1-40", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 수렴 정리 · 새 문제",
  q=r"$f(x)=\begin{cases}-2,&-\pi<x<0\\x^2,&0\le x<\pi\end{cases}$ 의 푸리에 급수가 (a) $x=0$, (b) $x=\pi$ 에서 수렴하는 값을 각각 구하시오.",
  hint=r"불연속점에서는 $\frac{f(x+)+f(x-)}{2}$ 로 수렴해요. 끝점 $x=\pi$ 에서는 주기 확장한 함수의 $f(\pi-)$ 와 $f(-\pi+)$ 의 평균이에요.",
  ans=r"(a) $-1$  (b) $\dfrac{\pi^2-2}{2}$",
  sol=[r"(a) $f(0-)=-2$, $f(0+)=0$ → $\frac{-2+0}{2}=-1$",
       r"(b) $f(\pi-)=\pi^2$, 주기 확장에서 $f(\pi+)=f(-\pi+)=-2$ → $\frac{\pi^2-2}{2}$"],
  check=_c)


def _c():
    f = 3 + 2*cos(x) - 5*sin(4*x)
    assert 1/pi*integrate(f, (x, -pi, pi)) == 6
    assert 1/pi*integrate(f*cos(x), (x, -pi, pi)) == 2
    assert 1/pi*integrate(f*sin(4*x), (x, -pi, pi)) == -5
    assert 1/pi*integrate(f*cos(2*x), (x, -pi, pi)) == 0 and 1/pi*integrate(f*sin(x), (x, -pi, pi)) == 0
P(id="F1-41", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 기본 공식 · 새 문제",
  q=r"$f(x)=3+2\cos x-5\sin4x\ (-\pi<x<\pi)$ 의 푸리에 계수 $a_0,\ a_1,\ b_4$ 를 구하고, 나머지 계수의 값을 쓰시오.",
  hint=r"이미 삼각급수 꼴이에요. 직교성 때문에 계수를 그대로 읽으면 돼요. 상수항은 $\frac{a_0}{2}$ 라는 점만 조심해요.",
  ans=r"$a_0=6$, $\ a_1=2$, $\ b_4=-5$, 나머지는 모두 $0$",
  sol=[r"$f(x)=\frac{a_0}{2}+\sum(a_n\cos nx+b_n\sin nx)$ 와 비교하면 $\frac{a_0}2=3$ → $a_0=6$",
       r"$\cos x$ 의 계수 $a_1=2$, $\ \sin4x$ 의 계수 $b_4=-5$, 그 밖의 $a_n,\ b_n$ 은 직교성에 의해 $0$"],
  check=_c)


def _c():
    assert EQ(integrate(x*sin(nn*pi*x/3), (x, 0, 3))*R(2, 3), 6*(-1)**(nn + 1)/(nn*pi))
P(id="F1-42", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 기본 공식 · 새 문제",
  q=r"$f(x)=x\ (-3<x<3)$ 의 푸리에 급수를 구하시오. ($p=3$)",
  hint=r"기함수라 $b_n=\frac2p\int_0^pf(x)\sin\frac{n\pi x}{p}\,dx$ 만 구해요. $p=3$ 이에요.",
  ans=r"$x\sim\dfrac6\pi\sum_{n=1}^\infty\dfrac{(-1)^{n+1}}{n}\sin\dfrac{n\pi x}{3}$",
  sol=[r"기함수 → $a_0=a_n=0$",
       r"$b_n=\frac23\int_0^3x\sin\frac{n\pi x}{3}\,dx=\frac23\left(\left[-\frac{3x}{n\pi}\cos\frac{n\pi x}{3}\right]_0^3+\left[\frac{9}{n^2\pi^2}\sin\frac{n\pi x}{3}\right]_0^3\right)=\frac23\cdot\left(-\frac{9\cos n\pi}{n\pi}\right)=\frac{6(-1)^{n+1}}{n\pi}$"],
  check=_c)


# ───────── 12.3 푸리에 코사인·사인 급수 ─────────
def _c():
    f1, f2, f3 = x**3 - 2*x, x*sin(x), exp(x)
    assert simplify(f1.subs(x, -x) + f1) == 0
    assert simplify(f2.subs(x, -x) - f2) == 0
    assert simplify(f3.subs(x, -x) - f3) != 0 and simplify(f3.subs(x, -x) + f3) != 0
P(id="F1-43", ch=12, sec="12.3", type="12-fs",
  src=r"Zill 12.3 기본 공식 · 새 문제",
  q=r"다음 함수가 우함수인지, 기함수인지, 둘 다 아닌지 판별하고, 구간 $(-\pi,\pi)$ 의 푸리에 급수에서 $0$ 이 되는 계수를 쓰시오.<br>(a) $x^3-2x$  (b) $x\sin x$  (c) $e^x$",
  hint=r"$f(-x)$ 를 계산해 $f(x)$ 또는 $-f(x)$ 와 비교해요. 우함수는 $b_n=0$, 기함수는 $a_0=a_n=0$.",
  ans=r"(a) 기함수 → $a_0=a_n=0$  (b) 우함수 → $b_n=0$  (c) 둘 다 아님 → 자동으로 $0$ 인 계수 없음",
  sol=[r"(a) $(-x)^3-2(-x)=-(x^3-2x)$ → 기함수",
       r"(b) $(-x)\sin(-x)=x\sin x$ → 우함수 (기함수 × 기함수)",
       r"(c) $e^{-x}$ 는 $e^x$ 도 $-e^x$ 도 아님 → 둘 다 아님"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate(sin(nn*x), (x, 0, pi)), 2*(1 - (-1)**nn)/(nn*pi))
P(id="F1-44", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 기본 공식 · 새 문제",
  q=r"$f(x)=1\ (0<x<\pi)$ 을 푸리에 사인 급수로 전개하시오.",
  hint=r"기함수로 확장해요: $b_n=\frac2\pi\int_0^\pi1\cdot\sin nx\,dx$.",
  ans=r"$1\sim\dfrac2\pi\sum_{n=1}^\infty\dfrac{1-(-1)^n}{n}\sin nx=\dfrac4\pi\sum_{k=1}^\infty\dfrac{\sin(2k-1)x}{2k-1}$",
  sol=[r"$b_n=\frac2\pi\int_0^\pi\sin nx\,dx=\frac2\pi\left[-\frac{\cos nx}{n}\right]_0^\pi=\frac{2(1-(-1)^n)}{n\pi}$",
       r"홀수 $n=2k-1$ 만 남아 $\frac4\pi\sum\frac{\sin(2k-1)x}{2k-1}$"],
  check=_c)


def _c():
    assert EQ(2*integrate(x*sin(nn*pi*x), (x, 0, 1)), 2*(-1)**(nn + 1)/(nn*pi))
P(id="F1-45", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 기본 공식 · 새 문제",
  q=r"$f(x)=x\ (0<x<1)$ 을 푸리에 사인 급수로 전개하시오.",
  hint=r"$L=1$: $b_n=\frac2L\int_0^Lf(x)\sin\frac{n\pi x}{L}\,dx=2\int_0^1x\sin n\pi x\,dx$.",
  ans=r"$x\sim\dfrac2\pi\sum_{n=1}^\infty\dfrac{(-1)^{n+1}}{n}\sin n\pi x$",
  sol=[r"$b_n=2\left[-\frac{x\cos n\pi x}{n\pi}\right]_0^1+\frac{2}{n\pi}\int_0^1\cos n\pi x\,dx=-\frac{2\cos n\pi}{n\pi}+0$",
       r"$b_n=\frac{2(-1)^{n+1}}{n\pi}$"],
  check=_c)


def _c():
    assert 2*integrate(1, (x, 0, 1)) == 2
    assert 2*integrate(cos(nn*pi*x), (x, 0, 1)) == 0
P(id="F1-46", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 기본 공식 · 새 문제",
  q=r"$f(x)=1\ (0<x<1)$ 을 푸리에 코사인 급수로 전개하시오.",
  hint=r"우함수로 확장하면 상수함수 $1$ 그대로예요. $a_0=2\int_0^11\,dx$, $a_n=2\int_0^1\cos n\pi x\,dx$ 를 확인해요.",
  ans=r"$a_0=2,\ a_n=0$ → 코사인 급수는 상수항 하나, $f(x)=1$",
  sol=[r"$a_0=2\int_0^1dx=2$ → 상수항 $\frac{a_0}{2}=1$",
       r"$a_n=2\int_0^1\cos n\pi x\,dx=\frac{2\sin n\pi}{n\pi}=0$",
       r"같은 함수라도 사인 급수(기함수 확장)는 항이 무한히 많고, 코사인 급수(우함수 확장)는 $1$ 한 항이에요."],
  check=_c)


def _c():
    assert 2*integrate(1 - x, (x, 0, 1)) == 1
    assert EQ(2*integrate((1 - x)*cos(nn*pi*x), (x, 0, 1)), 2*(1 - (-1)**nn)/(nn**2*pi**2))
P(id="F1-47", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 기본 공식 · 새 문제",
  q=r"$f(x)=1-x\ (0<x<1)$ 을 푸리에 코사인 급수로 전개하시오.",
  hint=r"$a_0=2\int_0^1(1-x)\,dx$, $\ a_n=2\int_0^1(1-x)\cos n\pi x\,dx$ 를 부분적분해요.",
  ans=r"$1-x\sim\dfrac12+\dfrac{2}{\pi^2}\sum_{n=1}^\infty\dfrac{1-(-1)^n}{n^2}\cos n\pi x$",
  sol=[r"$a_0=2\int_0^1(1-x)\,dx=1$ → 상수항 $\frac12$",
       r"$a_n=2\left[\frac{(1-x)\sin n\pi x}{n\pi}\right]_0^1+\frac{2}{n\pi}\int_0^1\sin n\pi x\,dx=\frac{2(1-\cos n\pi)}{n^2\pi^2}=\frac{2(1-(-1)^n)}{n^2\pi^2}$"],
  check=_c)


def _c():
    assert 2/pi*integrate(sin(x), (x, 0, pi)) == 4/pi
    assert 2/pi*integrate(sin(x)*cos(x), (x, 0, pi)) == 0
P(id="F1-48", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 기본 공식 · 새 문제",
  q=r"$f(x)=\sin x\ (0<x<\pi)$ 를 푸리에 코사인 급수로 전개할 때 계수 $a_0$ 과 $a_1$ 을 구하시오.",
  hint=r"$a_n=\frac2\pi\int_0^\pi\sin x\cos nx\,dx$. $n=1$ 은 $\sin x\cos x=\frac12\sin2x$ 로 따로 계산해요.",
  ans=r"$a_0=\dfrac4\pi$, $\ a_1=0$",
  sol=[r"$a_0=\frac2\pi\int_0^\pi\sin x\,dx=\frac2\pi\cdot2=\frac4\pi$",
       r"$a_1=\frac2\pi\int_0^\pi\sin x\cos x\,dx=\frac1\pi\int_0^\pi\sin2x\,dx=0$"],
  check=_c)
