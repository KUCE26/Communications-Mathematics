"""기말 1단계 · 기본 추가분 — Ch.15 푸리에 적분과 푸리에 변환: F1-49 ~ F1-63"""
from lib import *  # noqa: F401,F403


# ───────── 15.3 푸리에 적분 ─────────
def _c():
    assert EQ(integrate(cos(A*x), (x, -3, 3)), 2*sin(3*A)/A)
    assert integrate(sin(A*x), (x, -3, 3)) == 0
P(id="F1-49", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 기본 공식 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&|x|<3\\0,&|x|>3\end{cases}$ 의 푸리에 적분 표현을 구하시오.",
  hint=r"우함수라 $B(\alpha)=0$. $A(\alpha)=\int_{-\infty}^\infty f(x)\cos\alpha x\,dx=\int_{-3}^{3}\cos\alpha x\,dx$ 예요.",
  ans=r"$f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{\sin3\alpha\cos\alpha x}{\alpha}\,d\alpha$",
  sol=[r"$A(\alpha)=\int_{-3}^3\cos\alpha x\,dx=\frac{2\sin3\alpha}{\alpha}$, $\ B(\alpha)=\int_{-3}^3\sin\alpha x\,dx=0$",
       r"$f(x)=\frac1\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha=\frac2\pi\int_0^\infty\frac{\sin3\alpha\cos\alpha x}{\alpha}\,d\alpha$"],
  check=_c)


def _c():
    assert EQ(integrate(exp(-2*x)*cos(A*x), (x, 0, oo), conds='none'), 2/(4 + A**2))
    assert EQ(integrate(exp(-2*x)*sin(A*x), (x, 0, oo), conds='none'), A/(4 + A**2))
P(id="F1-50", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 기본 공식 · 새 문제",
  q=r"$f(x)=\begin{cases}0,&x<0\\e^{-2x},&x>0\end{cases}$ 의 푸리에 적분 계수 $A(\alpha)$, $B(\alpha)$ 를 구하시오.",
  hint=r"$A(\alpha)=\int_0^\infty e^{-2x}\cos\alpha x\,dx=\frac{a}{a^2+\alpha^2}$, $\ B(\alpha)=\int_0^\infty e^{-2x}\sin\alpha x\,dx=\frac{\alpha}{a^2+\alpha^2}$ ($a=2$).",
  ans=r"$A(\alpha)=\dfrac{2}{4+\alpha^2}$, $\ B(\alpha)=\dfrac{\alpha}{4+\alpha^2}$",
  sol=[r"$x<0$ 에서 $f=0$ 이라 적분은 $0$ 부터예요.",
       r"$A(\alpha)=\int_0^\infty e^{-2x}\cos\alpha x\,dx=\frac{2}{4+\alpha^2}$",
       r"$B(\alpha)=\int_0^\infty e^{-2x}\sin\alpha x\,dx=\frac{\alpha}{4+\alpha^2}$ → $f(x)=\frac1\pi\int_0^\infty\frac{2\cos\alpha x+\alpha\sin\alpha x}{4+\alpha^2}\,d\alpha$"],
  check=_c)


def _c():
    assert EQ(integrate(exp(-2*x)*sin(A*x), (x, 0, oo), conds='none'), A/(4 + A**2))
    x0 = mp.mpf(1)
    v = 2/mp.pi*mp.quadosc(lambda a: a*mp.sin(a*x0)/(4 + a*a), [0, mp.inf], omega=x0)
    assert abs(v - mp.e**(-2*x0)) < 1e-8
P(id="F1-51", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 기본 공식 · 새 문제",
  q=r"$f(x)=e^{-2x}\ (x>0)$ 의 푸리에 사인 적분 표현을 구하시오.",
  hint=r"사인 적분: $f(x)=\frac2\pi\int_0^\infty B(\alpha)\sin\alpha x\,d\alpha$, $\ B(\alpha)=\int_0^\infty f(x)\sin\alpha x\,dx$.",
  ans=r"$e^{-2x}=\dfrac2\pi\displaystyle\int_0^\infty\frac{\alpha\sin\alpha x}{4+\alpha^2}\,d\alpha\ \ (x>0)$",
  sol=[r"$B(\alpha)=\int_0^\infty e^{-2x}\sin\alpha x\,dx=\frac{\alpha}{4+\alpha^2}$",
       r"$f(x)=\frac2\pi\int_0^\infty\frac{\alpha\sin\alpha x}{4+\alpha^2}\,d\alpha$ (기함수 확장이라 $x=0$ 에서는 $0$ 으로 수렴)"],
  check=_c)


def _c():
    assert EQ(integrate(exp(-3*x)*cos(A*x), (x, 0, oo), conds='none'), 3/(9 + A**2))
P(id="F1-52", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 기본 공식 · 새 문제",
  q=r"$f(x)=e^{-3x}\ (x>0)$ 의 푸리에 코사인 적분 표현을 구하시오.",
  hint=r"코사인 적분: $f(x)=\frac2\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha$, $\ A(\alpha)=\int_0^\infty f(x)\cos\alpha x\,dx$.",
  ans=r"$e^{-3x}=\dfrac6\pi\displaystyle\int_0^\infty\frac{\cos\alpha x}{9+\alpha^2}\,d\alpha\ \ (x>0)$",
  sol=[r"$A(\alpha)=\int_0^\infty e^{-3x}\cos\alpha x\,dx=\frac{3}{9+\alpha^2}$",
       r"$f(x)=\frac2\pi\int_0^\infty\frac{3\cos\alpha x}{9+\alpha^2}\,d\alpha=\frac6\pi\int_0^\infty\frac{\cos\alpha x}{9+\alpha^2}\,d\alpha$"],
  check=_c)


def _c():
    assert EQ(integrate(x*sin(A*x), (x, 0, 1)), (sin(A) - A*cos(A))/A**2)
P(id="F1-53", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 기본 공식 · 새 문제",
  q=r"$f(x)=\begin{cases}x,&0<x<1\\0,&x>1\end{cases}$ 의 푸리에 사인 적분 표현을 구하시오.",
  hint=r"$B(\alpha)=\int_0^1x\sin\alpha x\,dx$ 를 부분적분해요.",
  ans=r"$f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{\sin\alpha-\alpha\cos\alpha}{\alpha^2}\sin\alpha x\,d\alpha$",
  sol=[r"$B(\alpha)=\left[-\frac{x\cos\alpha x}{\alpha}\right]_0^1+\frac1\alpha\int_0^1\cos\alpha x\,dx=-\frac{\cos\alpha}{\alpha}+\frac{\sin\alpha}{\alpha^2}=\frac{\sin\alpha-\alpha\cos\alpha}{\alpha^2}$",
       r"$f(x)=\frac2\pi\int_0^\infty B(\alpha)\sin\alpha x\,d\alpha$"],
  check=_c)


def _c():
    v3 = 2/mp.pi*mp.quadosc(lambda a: mp.sin(6*a)/(2*a), [0, mp.inf], omega=6)          # x = 3
    v0 = 2/mp.pi*mp.quadosc(lambda a: mp.sin(3*a)/a, [0, mp.inf], omega=3)              # x = 0
    v5 = 2/mp.pi*(mp.quadosc(lambda a: mp.sin(8*a)/(2*a), [0, mp.inf], omega=8)
                  - mp.quadosc(lambda a: mp.sin(2*a)/(2*a), [0, mp.inf], omega=2))      # x = 5
    assert abs(v3 - 0.5) < 1e-8 and abs(v0 - 1) < 1e-8 and abs(v5) < 1e-8
P(id="F1-54", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 수렴 정리 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&|x|<3\\0,&|x|>3\end{cases}$ 의 푸리에 적분 $\dfrac2\pi\displaystyle\int_0^\infty\frac{\sin3\alpha\cos\alpha x}{\alpha}\,d\alpha$ 가 $x=0$, $x=3$, $x=5$ 에서 수렴하는 값을 각각 쓰시오.",
  hint=r"연속인 점에서는 $f(x)$, 불연속점에서는 좌·우극한의 평균 $\frac{f(x+)+f(x-)}{2}$ 로 수렴해요.",
  ans=r"$x=0$: $1$,  $x=3$: $\dfrac12$,  $x=5$: $0$",
  sol=[r"$x=0$ 과 $x=5$ 는 연속인 점 → 각각 $f(0)=1$, $f(5)=0$",
       r"$x=3$ 은 불연속점 → $\frac{f(3-)+f(3+)}{2}=\frac{1+0}{2}=\frac12$"],
  check=_c)


def _c():
    assert EQ(integrate(cos(A*x), (x, 0, 1)), sin(A)/A)
    assert EQ(integrate(sin(A*x), (x, 0, 1)), (1 - cos(A))/A)
P(id="F1-55", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 기본 공식 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&0<x<1\\0,&x<0\ \text{또는}\ x>1\end{cases}$ 의 푸리에 적분 표현을 구하시오.",
  hint=r"대칭이 없으니 $A(\alpha)=\int_0^1\cos\alpha x\,dx$, $B(\alpha)=\int_0^1\sin\alpha x\,dx$ 를 둘 다 구해요.",
  ans=r"$f(x)=\dfrac1\pi\displaystyle\int_0^\infty\frac{\sin\alpha\cos\alpha x+(1-\cos\alpha)\sin\alpha x}{\alpha}\,d\alpha$",
  sol=[r"$A(\alpha)=\int_0^1\cos\alpha x\,dx=\frac{\sin\alpha}{\alpha}$, $\ B(\alpha)=\int_0^1\sin\alpha x\,dx=\frac{1-\cos\alpha}{\alpha}$",
       r"$f(x)=\frac1\pi\int_0^\infty\left[A(\alpha)\cos\alpha x+B(\alpha)\sin\alpha x\right]d\alpha$ 에 대입"],
  check=_c)


def _c():
    v = mp.quadosc(lambda a: mp.cos(2*a)/(1 + a*a), [0, mp.inf], omega=2)
    assert abs(v - mp.pi/2*mp.e**(-2)) < 1e-9
P(id="F1-56", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 기본 공식 · 새 문제",
  q=r"$e^{-|x|}=\dfrac2\pi\displaystyle\int_0^\infty\frac{\cos\alpha x}{1+\alpha^2}\,d\alpha$ 임을 이용해 $\displaystyle\int_0^\infty\frac{\cos2\alpha}{1+\alpha^2}\,d\alpha$ 를 구하시오.",
  hint=r"주어진 식에 $x=2$ 를 넣고 양변에 $\frac\pi2$ 를 곱해요.",
  ans=r"$\dfrac{\pi}{2e^2}$",
  sol=[r"$x=2$: $e^{-2}=\frac2\pi\int_0^\infty\frac{\cos2\alpha}{1+\alpha^2}\,d\alpha$",
       r"$\int_0^\infty\frac{\cos2\alpha}{1+\alpha^2}\,d\alpha=\frac\pi2e^{-2}=\frac{\pi}{2e^2}$"],
  check=_c)


# ───────── 15.4 푸리에 변환 ─────────
def _c():
    assert EQ(integrate(exp(-2*x)*cos(A*x), (x, 0, oo), conds='none'), 2/(4 + A**2))
P(id="F1-57", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 기본 공식 · 새 문제",
  q=r"$f(x)=e^{-2x}\ (x>0)$ 의 푸리에 코사인 변환 $\mathcal F_c\{f(x)\}$ 를 구하시오.",
  hint=r"$\mathcal F_c\{f\}=\int_0^\infty f(x)\cos\alpha x\,dx$, $\ \int_0^\infty e^{-ax}\cos\alpha x\,dx=\frac{a}{a^2+\alpha^2}$.",
  ans=r"$\mathcal F_c\{e^{-2x}\}=\dfrac{2}{\alpha^2+4}$",
  sol=[r"$\mathcal F_c\{e^{-2x}\}=\int_0^\infty e^{-2x}\cos\alpha x\,dx$",
       r"공식에 $a=2$: $\frac{2}{4+\alpha^2}$"],
  check=_c)


def _c():
    assert EQ(integrate(sin(A*x), (x, 0, 1)), (1 - cos(A))/A)
P(id="F1-58", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 기본 공식 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&0<x<1\\0,&x>1\end{cases}$ 의 푸리에 사인 변환 $\mathcal F_s\{f(x)\}$ 를 구하시오.",
  hint=r"$f=0$ 인 구간은 빼고 $\int_0^1\sin\alpha x\,dx$ 만 계산해요.",
  ans=r"$\mathcal F_s\{f\}=\dfrac{1-\cos\alpha}{\alpha}$",
  sol=[r"$\mathcal F_s\{f\}=\int_0^1\sin\alpha x\,dx=\left[-\frac{\cos\alpha x}{\alpha}\right]_0^1=\frac{1-\cos\alpha}{\alpha}$"],
  check=_c)


def _c():
    assert EQ(integrate(cos(A*x), (x, -1, 1)), 2*sin(A)/A)
    assert integrate(sin(A*x), (x, -1, 1)) == 0
P(id="F1-59", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 기본 공식 · 새 문제",
  q=r"교재 정의 $\mathcal F\{f(x)\}=\int_{-\infty}^\infty f(x)e^{i\alpha x}\,dx$ 로 $f(x)=\begin{cases}1,&|x|<1\\0,&|x|>1\end{cases}$ 의 푸리에 변환을 구하시오.",
  hint=r"$\int_{-1}^{1}e^{i\alpha x}\,dx$ 를 그대로 적분하거나, $e^{i\alpha x}=\cos\alpha x+i\sin\alpha x$ 로 나눠 우함수 부분만 남겨요.",
  ans=r"$\mathcal F\{f\}=\dfrac{2\sin\alpha}{\alpha}$",
  sol=[r"$\mathcal F\{f\}=\int_{-1}^1e^{i\alpha x}\,dx=\left[\frac{e^{i\alpha x}}{i\alpha}\right]_{-1}^{1}=\frac{e^{i\alpha}-e^{-i\alpha}}{i\alpha}$",
       r"$e^{i\alpha}-e^{-i\alpha}=2i\sin\alpha$ → $\frac{2\sin\alpha}{\alpha}$"],
  check=_c)


def _c():
    re_part = integrate(exp(-x)*cos(A*x), (x, 0, oo), conds='none')
    im_part = integrate(exp(-x)*sin(A*x), (x, 0, oo), conds='none')
    assert EQ(re_part + I*im_part, 1/(1 - I*A))
    assert EQ(1/(1 - I*A), (1 + I*A)/(1 + A**2))
P(id="F1-60", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 기본 공식 · 새 문제",
  q=r"교재 정의 $\mathcal F\{f(x)\}=\int_{-\infty}^\infty f(x)e^{i\alpha x}\,dx$ 로 $f(x)=\begin{cases}0,&x<0\\e^{-x},&x>0\end{cases}$ 의 푸리에 변환을 구하시오.",
  hint=r"$\int_0^\infty e^{-x}e^{i\alpha x}\,dx=\int_0^\infty e^{-(1-i\alpha)x}\,dx$ 를 지수함수 적분으로 계산해요.",
  ans=r"$\mathcal F\{f\}=\dfrac{1}{1-i\alpha}=\dfrac{1+i\alpha}{1+\alpha^2}$",
  sol=[r"$\mathcal F\{f\}=\int_0^\infty e^{-(1-i\alpha)x}\,dx=\left[-\frac{e^{-(1-i\alpha)x}}{1-i\alpha}\right]_0^\infty=\frac{1}{1-i\alpha}$ ($|e^{-(1-i\alpha)x}|=e^{-x}\to0$)",
       r"분모의 켤레를 곱하면 $\frac{1+i\alpha}{1+\alpha^2}$"],
  check=_c)


def _c():
    assert EQ(integrate(exp(-3*x)*cos(A*x), (x, 0, oo), conds='none'), 3/(9 + A**2))
    assert EQ(integrate(exp(-4*x)*sin(A*x), (x, 0, oo), conds='none'), A/(A**2 + 16))
P(id="F1-61", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 기본 공식 · 새 문제",
  q=r"$x>0$ 에서 정의된 함수에 대하여 (a) $\mathcal F_c\{f(x)\}=\dfrac{3}{\alpha^2+9}$ 인 $f(x)$ 와 (b) $\mathcal F_s\{g(x)\}=\dfrac{\alpha}{\alpha^2+16}$ 인 $g(x)$ 를 구하시오.",
  hint=r"$\mathcal F_c\{e^{-ax}\}=\frac{a}{a^2+\alpha^2}$, $\ \mathcal F_s\{e^{-ax}\}=\frac{\alpha}{a^2+\alpha^2}$ 와 모양을 맞춰 $a$ 를 읽어요.",
  ans=r"(a) $f(x)=e^{-3x}$  (b) $g(x)=e^{-4x}$",
  sol=[r"(a) $\frac{3}{\alpha^2+9}=\frac{a}{a^2+\alpha^2}$ 에서 $a=3$ → $f(x)=e^{-3x}$",
       r"(b) $\frac{\alpha}{\alpha^2+16}=\frac{\alpha}{a^2+\alpha^2}$ 에서 $a=4$ → $g(x)=e^{-4x}$"],
  check=_c)


def _c():
    got = integrate((2*exp(-x) - 3*exp(-2*x))*cos(A*x), (x, 0, oo), conds='none')
    assert EQ(got, 2/(1 + A**2) - 6/(4 + A**2))
P(id="F1-62", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 기본 공식 · 새 문제",
  q=r"푸리에 코사인 변환의 선형성을 이용해 $\mathcal F_c\{2e^{-x}-3e^{-2x}\}$ 를 구하시오. ($x>0$)",
  hint=r"$\mathcal F_c\{c_1f+c_2g\}=c_1\mathcal F_c\{f\}+c_2\mathcal F_c\{g\}$, $\ \mathcal F_c\{e^{-ax}\}=\frac{a}{a^2+\alpha^2}$.",
  ans=r"$\dfrac{2}{1+\alpha^2}-\dfrac{6}{4+\alpha^2}$",
  sol=[r"$\mathcal F_c\{e^{-x}\}=\frac{1}{1+\alpha^2}$, $\ \mathcal F_c\{e^{-2x}\}=\frac{2}{4+\alpha^2}$",
       r"$2\cdot\frac{1}{1+\alpha^2}-3\cdot\frac{2}{4+\alpha^2}=\frac{2}{1+\alpha^2}-\frac{6}{4+\alpha^2}$"],
  check=_c)


def _c():
    assert EQ(integrate(x*cos(A*x), (x, 0, 1)), (A*sin(A) + cos(A) - 1)/A**2)
P(id="F1-63", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 기본 공식 · 새 문제",
  q=r"$f(x)=\begin{cases}x,&0<x<1\\0,&x>1\end{cases}$ 의 푸리에 코사인 변환 $\mathcal F_c\{f(x)\}$ 를 구하시오.",
  hint=r"$\int_0^1x\cos\alpha x\,dx$ 를 부분적분해요 ($u=x$, $dv=\cos\alpha x\,dx$).",
  ans=r"$\mathcal F_c\{f\}=\dfrac{\alpha\sin\alpha+\cos\alpha-1}{\alpha^2}$",
  sol=[r"$\int_0^1x\cos\alpha x\,dx=\left[\frac{x\sin\alpha x}{\alpha}\right]_0^1-\frac1\alpha\int_0^1\sin\alpha x\,dx$",
       r"$=\frac{\sin\alpha}{\alpha}+\left[\frac{\cos\alpha x}{\alpha^2}\right]_0^1=\frac{\alpha\sin\alpha+\cos\alpha-1}{\alpha^2}$"],
  check=_c)
