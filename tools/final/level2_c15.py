"""기말 2단계 · 표준 추가분 — Ch.15 푸리에 적분과 푸리에 변환: F2-49 ~ F2-63"""
from lib import *  # noqa: F401,F403


def _osc(f, w):
    """∫_0^∞ f(α) dα (진동 적분, 각진동수 w)"""
    return mp.quadosc(f, [0, mp.inf], omega=w)


# ───────── 15.3 푸리에 적분 ─────────
def _c():
    assert EQ(integrate(x*cos(A*x), (x, 0, 1)), (A*sin(A) + cos(A) - 1)/A**2)
    assert EQ(integrate(x*sin(A*x), (x, 0, 1)), (sin(A) - A*cos(A))/A**2)
P(id="F2-49", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 예제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}x,&0<x<1\\0,&x<0\ \text{또는}\ x>1\end{cases}$ 의 푸리에 적분 표현을 구하시오.",
  hint=r"대칭이 없어요. $A(\alpha)=\int_0^1x\cos\alpha x\,dx$, $B(\alpha)=\int_0^1x\sin\alpha x\,dx$ 를 부분적분으로 구해요.",
  ans=r"$f(x)=\dfrac1\pi\displaystyle\int_0^\infty\left[\frac{\alpha\sin\alpha+\cos\alpha-1}{\alpha^2}\cos\alpha x+\frac{\sin\alpha-\alpha\cos\alpha}{\alpha^2}\sin\alpha x\right]d\alpha$",
  sol=[r"$A(\alpha)=\left[\frac{x\sin\alpha x}{\alpha}+\frac{\cos\alpha x}{\alpha^2}\right]_0^1=\frac{\alpha\sin\alpha+\cos\alpha-1}{\alpha^2}$",
       r"$B(\alpha)=\left[-\frac{x\cos\alpha x}{\alpha}+\frac{\sin\alpha x}{\alpha^2}\right]_0^1=\frac{\sin\alpha-\alpha\cos\alpha}{\alpha^2}$",
       r"$f(x)=\frac1\pi\int_0^\infty[A(\alpha)\cos\alpha x+B(\alpha)\sin\alpha x]\,d\alpha$"],
  check=_c)


def _c():
    assert EQ(integrate(x*exp(-3*x)*cos(A*x), (x, 0, oo), conds='none'), (9 - A**2)/(9 + A**2)**2)
P(id="F2-50", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 숫자 바꾼 문제",
  q=r"$f(x)=xe^{-3x}\ (x>0)$ 의 푸리에 코사인 적분 표현을 구하시오.",
  hint=r"$\int_0^\infty xe^{-(3-i\alpha)x}\,dx=\frac{1}{(3-i\alpha)^2}$ 의 실수부를 취하면 편해요.",
  ans=r"$xe^{-3x}=\dfrac2\pi\displaystyle\int_0^\infty\frac{9-\alpha^2}{(9+\alpha^2)^2}\cos\alpha x\,d\alpha$",
  sol=[r"$A(\alpha)=\int_0^\infty xe^{-3x}\cos\alpha x\,dx=\operatorname{Re}\frac{1}{(3-i\alpha)^2}=\operatorname{Re}\frac{(3+i\alpha)^2}{(9+\alpha^2)^2}=\frac{9-\alpha^2}{(9+\alpha^2)^2}$",
       r"$f(x)=\frac2\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha$"],
  check=_c)


def _c():
    assert EQ(integrate(cos(A*x), (x, 1, 2)), (sin(2*A) - sin(A))/A)
P(id="F2-51", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 예제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&1<x<2\\0,&0<x<1\ \text{또는}\ x>2\end{cases}$ 의 푸리에 코사인 적분 표현을 구하시오.",
  hint=r"$A(\alpha)=\int_0^\infty f(x)\cos\alpha x\,dx=\int_1^2\cos\alpha x\,dx$.",
  ans=r"$f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{\sin2\alpha-\sin\alpha}{\alpha}\cos\alpha x\,d\alpha$",
  sol=[r"$A(\alpha)=\left[\frac{\sin\alpha x}{\alpha}\right]_1^2=\frac{\sin2\alpha-\sin\alpha}{\alpha}$",
       r"$f(x)=\frac2\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha$ ($x=1,\ 2$ 에서는 $\frac12$ 로 수렴)"],
  check=_c)


def _c():
    assert EQ(2*integrate(exp(-3*x)*cos(A*x), (x, 0, oo), conds='none'), 6/(9 + A**2))
    assert abs(_osc(lambda a: mp.cos(a)/(9 + a*a), 1) - mp.pi/(6*mp.e**3)) < 1e-10
P(id="F2-52", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 예제 유형 · 새 문제",
  q=r"$f(x)=e^{-3|x|}$ 의 푸리에 적분 표현을 구하고, 이를 이용해 $\displaystyle\int_0^\infty\frac{\cos\alpha}{9+\alpha^2}\,d\alpha$ 를 구하시오.",
  hint=r"우함수: $A(\alpha)=2\int_0^\infty e^{-3x}\cos\alpha x\,dx$. 표현식에 $x=1$ 을 넣어요.",
  ans=r"$e^{-3|x|}=\dfrac6\pi\displaystyle\int_0^\infty\frac{\cos\alpha x}{9+\alpha^2}\,d\alpha$, $\ \displaystyle\int_0^\infty\frac{\cos\alpha}{9+\alpha^2}\,d\alpha=\dfrac{\pi}{6e^3}$",
  sol=[r"$A(\alpha)=2\cdot\frac{3}{9+\alpha^2}=\frac{6}{9+\alpha^2}$, $B(\alpha)=0$",
       r"$e^{-3|x|}=\frac1\pi\int_0^\infty\frac{6\cos\alpha x}{9+\alpha^2}\,d\alpha$",
       r"$x=1$: $e^{-3}=\frac6\pi\int_0^\infty\frac{\cos\alpha}{9+\alpha^2}\,d\alpha$ → $\frac{\pi}{6e^3}$"],
  check=_c)


def _c():
    v = (_osc(lambda a: mp.sin(3*a)/a, 3) + _osc(lambda a: mp.sin(a)/a, 1))/2
    assert abs(v - mp.pi/2) < 1e-9
P(id="F2-53", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 예제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&|x|<2\\0,&|x|>2\end{cases}$ 의 푸리에 적분 표현 $f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{\sin2\alpha\cos\alpha x}{\alpha}\,d\alpha$ 를 이용해 $\displaystyle\int_0^\infty\frac{\sin2\alpha\cos\alpha}{\alpha}\,d\alpha$ 를 구하시오.",
  hint=r"$x=1$ 은 $f$ 가 연속인 점이고 $f(1)=1$ 이에요.",
  ans=r"$\dfrac\pi2$",
  sol=[r"$x=1$: $1=\frac2\pi\int_0^\infty\frac{\sin2\alpha\cos\alpha}{\alpha}\,d\alpha$",
       r"$\int_0^\infty\frac{\sin2\alpha\cos\alpha}{\alpha}\,d\alpha=\frac\pi2$"],
  check=_c)


def _c():
    assert EQ(integrate(sin(A*x), (x, 0, 2)), (1 - cos(2*A))/A)
    v = (3*_osc(lambda a: mp.sin(a)/a, 1) - _osc(lambda a: mp.sin(3*a)/a, 3))/2
    assert abs(v - mp.pi/2) < 1e-9
P(id="F2-54", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 예제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&0<x<2\\0,&x>2\end{cases}$ 의 푸리에 사인 적분 표현을 구하고, $x=1$ 을 대입해 $\displaystyle\int_0^\infty\frac{(1-\cos2\alpha)\sin\alpha}{\alpha}\,d\alpha$ 를 구하시오.",
  hint=r"$B(\alpha)=\int_0^2\sin\alpha x\,dx$. $x=1$ 은 연속인 점이에요.",
  ans=r"$f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{1-\cos2\alpha}{\alpha}\sin\alpha x\,d\alpha$, 적분값 $\dfrac\pi2$",
  sol=[r"$B(\alpha)=\left[-\frac{\cos\alpha x}{\alpha}\right]_0^2=\frac{1-\cos2\alpha}{\alpha}$",
       r"$x=1$: $f(1)=1=\frac2\pi\int_0^\infty\frac{(1-\cos2\alpha)\sin\alpha}{\alpha}\,d\alpha$ → $\frac\pi2$"],
  check=_c)


def _c():
    v = _osc(lambda a: mp.cos(a)/(1 + a*a), 1) + _osc(lambda a: a*mp.sin(a)/(1 + a*a), 1)
    assert abs(v - mp.pi/mp.e) < 1e-8
P(id="F2-55", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 예제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}0,&x<0\\e^{-x},&x>0\end{cases}$ 의 푸리에 적분 표현 $f(x)=\dfrac1\pi\displaystyle\int_0^\infty\frac{\cos\alpha x+\alpha\sin\alpha x}{1+\alpha^2}\,d\alpha$ 를 이용해 $\displaystyle\int_0^\infty\frac{\cos\alpha+\alpha\sin\alpha}{1+\alpha^2}\,d\alpha$ 를 구하시오.",
  hint=r"$x=1$ 을 대입해요. $f(1)=e^{-1}$.",
  ans=r"$\dfrac\pi e$",
  sol=[r"$x=1$ (연속): $e^{-1}=\frac1\pi\int_0^\infty\frac{\cos\alpha+\alpha\sin\alpha}{1+\alpha^2}\,d\alpha$",
       r"적분값 $=\pi e^{-1}=\frac\pi e$"],
  check=_c)


def _c():
    assert EQ(2*integrate((1 - x)*cos(A*x), (x, 0, 1)), 2*(1 - cos(A))/A**2)
    assert abs(mp.quad(lambda a: (1 - mp.cos(a))/a**2, mp.linspace(0, 200, 201)) + 1/mp.mpf(200) - mp.pi/2) < 1e-4
P(id="F2-56", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 예제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1-|x|,&|x|<1\\0,&|x|>1\end{cases}$ 의 푸리에 적분 표현을 구하고, $x=0$ 을 대입해 $\displaystyle\int_0^\infty\frac{1-\cos\alpha}{\alpha^2}\,d\alpha$ 를 구하시오.",
  hint=r"우함수: $A(\alpha)=2\int_0^1(1-x)\cos\alpha x\,dx$. $f(0)=1$.",
  ans=r"$f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{1-\cos\alpha}{\alpha^2}\cos\alpha x\,d\alpha$, 적분값 $\dfrac\pi2$",
  sol=[r"$A(\alpha)=2\left[\frac{(1-x)\sin\alpha x}{\alpha}\right]_0^1+\frac2\alpha\int_0^1\sin\alpha x\,dx=\frac{2(1-\cos\alpha)}{\alpha^2}$",
       r"$f(x)=\frac1\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha=\frac2\pi\int_0^\infty\frac{1-\cos\alpha}{\alpha^2}\cos\alpha x\,d\alpha$",
       r"$x=0$: $1=\frac2\pi\int_0^\infty\frac{1-\cos\alpha}{\alpha^2}\,d\alpha$ → $\frac\pi2$"],
  check=_c)


# ───────── 15.4 푸리에 변환 ─────────
def _c():
    assert EQ(integrate(x*exp(-x)*sin(A*x), (x, 0, oo), conds='none'), 2*A/(1 + A**2)**2)
P(id="F2-57", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 예제 유형 · 새 문제",
  q=r"$f(x)=xe^{-x}\ (x>0)$ 의 푸리에 사인 변환 $\mathcal F_s\{f(x)\}$ 를 구하시오.",
  hint=r"$\int_0^\infty xe^{-(1-i\alpha)x}\,dx=\frac{1}{(1-i\alpha)^2}$ 의 허수부를 취해요.",
  ans=r"$\mathcal F_s\{xe^{-x}\}=\dfrac{2\alpha}{(1+\alpha^2)^2}$",
  sol=[r"$\int_0^\infty xe^{-x}e^{i\alpha x}\,dx=\frac{1}{(1-i\alpha)^2}=\frac{(1+i\alpha)^2}{(1+\alpha^2)^2}=\frac{1-\alpha^2+2i\alpha}{(1+\alpha^2)^2}$",
       r"허수부: $\mathcal F_s\{xe^{-x}\}=\frac{2\alpha}{(1+\alpha^2)^2}$"],
  check=_c)


def _c():
    assert EQ(2*I*integrate(x*exp(-x)*sin(A*x), (x, 0, oo), conds='none'), 4*I*A/(1 + A**2)**2)
P(id="F2-58", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 예제 유형 · 새 문제",
  q=r"교재 정의 $\mathcal F\{f(x)\}=\int_{-\infty}^\infty f(x)e^{i\alpha x}\,dx$ 로 $f(x)=xe^{-|x|}$ 의 푸리에 변환을 구하시오.",
  hint=r"$f$ 는 기함수라 $\cos\alpha x$ 부분은 $0$, $\ \mathcal F\{f\}=2i\int_0^\infty xe^{-x}\sin\alpha x\,dx$ 예요.",
  ans=r"$\mathcal F\{xe^{-|x|}\}=\dfrac{4i\alpha}{(1+\alpha^2)^2}$",
  sol=[r"기함수 × $\cos\alpha x$ 의 적분은 $0$ → $\mathcal F\{f\}=i\int_{-\infty}^\infty f(x)\sin\alpha x\,dx=2i\int_0^\infty xe^{-x}\sin\alpha x\,dx$",
       r"$\int_0^\infty xe^{-x}\sin\alpha x\,dx=\frac{2\alpha}{(1+\alpha^2)^2}$ → $\frac{4i\alpha}{(1+\alpha^2)^2}$ (기함수의 변환은 순허수)"],
  check=_c)


def _c():
    xx = symbols('xx', positive=True)
    assert EQ(2/pi*integrate(exp(-t)*cos(t*xx), (t, 0, oo), conds='none'), 2/(pi*(1 + xx**2)))
P(id="F2-59", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"적분방정식 $\displaystyle\int_0^\infty f(x)\cos\alpha x\,dx=e^{-\alpha}\ (\alpha>0)$ 을 만족하는 $f(x)$ 를 구하시오.",
  hint=r"좌변은 $\mathcal F_c\{f\}$ 예요. 코사인 역변환 $f(x)=\frac2\pi\int_0^\infty F(\alpha)\cos\alpha x\,d\alpha$ 를 써요.",
  ans=r"$f(x)=\dfrac{2}{\pi(1+x^2)}$",
  sol=[r"$F(\alpha)=\mathcal F_c\{f\}=e^{-\alpha}$",
       r"$f(x)=\frac2\pi\int_0^\infty e^{-\alpha}\cos\alpha x\,d\alpha=\frac2\pi\cdot\frac{1}{1+x^2}$"],
  check=_c)


def _c():
    xx = symbols('xx', positive=True)
    assert EQ(2/pi*integrate(2*sin(t*xx), (t, 0, 3)), 4*(1 - cos(3*xx))/(pi*xx))
P(id="F2-60", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.3 연습문제 유형 · 숫자 바꾼 문제",
  q=r"적분방정식 $\displaystyle\int_0^\infty f(x)\sin\alpha x\,dx=\begin{cases}2,&0<\alpha<3\\0,&\alpha>3\end{cases}$ 을 만족하는 $f(x)$ 를 구하시오.",
  hint=r"좌변은 $\mathcal F_s\{f\}$. 사인 역변환 $f(x)=\frac2\pi\int_0^\infty F(\alpha)\sin\alpha x\,d\alpha$ 에서 $F=2$ 인 구간만 적분해요.",
  ans=r"$f(x)=\dfrac{4(1-\cos3x)}{\pi x}$",
  sol=[r"$f(x)=\frac2\pi\int_0^3 2\sin\alpha x\,d\alpha=\frac4\pi\left[-\frac{\cos\alpha x}{x}\right]_0^3$",
       r"$=\frac{4(1-\cos3x)}{\pi x}$"],
  check=_c)


def _c():
    F = symbols('F')
    assert solve(4*F - (-A**2*F + A), F) == [A/(A**2 + 4)]
    assert EQ(integrate(exp(-2*x)*sin(A*x), (x, 0, oo), conds='none'), A/(A**2 + 4))
P(id="F2-61", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연산 성질 · 새 문제",
  q=r"성질 $\mathcal F_s\{f''(x)\}=-\alpha^2F(\alpha)+\alpha f(0)$ ($F=\mathcal F_s\{f\}$) 를 이용해 $f(x)=e^{-2x}$ 의 푸리에 사인 변환을 구하시오.",
  hint=r"$f''=4f$ 이므로 좌변은 $4F(\alpha)$ 예요. $f(0)=1$.",
  ans=r"$\mathcal F_s\{e^{-2x}\}=\dfrac{\alpha}{\alpha^2+4}$",
  sol=[r"$f''(x)=4e^{-2x}=4f(x)$ → $\mathcal F_s\{f''\}=4F(\alpha)$",
       r"$4F=-\alpha^2F+\alpha\cdot1$ → $(\alpha^2+4)F=\alpha$ → $F(\alpha)=\frac{\alpha}{\alpha^2+4}$"],
  check=_c)


def _c():
    re_part, im_part = integrate(cos(A*x), (x, 0, 2)), integrate(sin(A*x), (x, 0, 2))
    for a0 in (R(7, 10), R(13, 5)):
        assert EQ((re_part + I*im_part).subs(A, a0), ((exp(2*I*A) - 1)/(I*A)).subs(A, a0))
    assert EQ(re_part, sin(2*A)/A) and EQ(im_part, (1 - cos(2*A))/A)
P(id="F2-62", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 예제 유형 · 새 문제",
  q=r"교재 정의 $\mathcal F\{f(x)\}=\int_{-\infty}^\infty f(x)e^{i\alpha x}\,dx$ 로 $f(x)=\begin{cases}1,&0<x<2\\0,&\text{그 밖}\end{cases}$ 의 푸리에 변환을 구하고, 실수부와 허수부로 나누어 쓰시오.",
  hint=r"$\int_0^2e^{i\alpha x}\,dx$ 를 그대로 적분한 뒤 $e^{2i\alpha}=\cos2\alpha+i\sin2\alpha$ 를 넣어요.",
  ans=r"$\mathcal F\{f\}=\dfrac{e^{2i\alpha}-1}{i\alpha}=\dfrac{\sin2\alpha}{\alpha}+i\,\dfrac{1-\cos2\alpha}{\alpha}$",
  sol=[r"$\int_0^2e^{i\alpha x}\,dx=\left[\frac{e^{i\alpha x}}{i\alpha}\right]_0^2=\frac{e^{2i\alpha}-1}{i\alpha}$",
       r"$\frac{\cos2\alpha-1+i\sin2\alpha}{i\alpha}=\frac{\sin2\alpha}{\alpha}+i\frac{1-\cos2\alpha}{\alpha}$ (우함수가 아니라 허수부가 남아요)"],
  check=_c)


def _c():
    assert EQ(integrate((1 - x)*cos(A*x), (x, 0, 1)), (1 - cos(A))/A**2)
P(id="F2-63", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 예제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1-x,&0<x<1\\0,&x>1\end{cases}$ 의 푸리에 코사인 변환 $\mathcal F_c\{f(x)\}$ 를 구하시오.",
  hint=r"$\int_0^1(1-x)\cos\alpha x\,dx$ 를 부분적분해요 ($u=1-x$).",
  ans=r"$\mathcal F_c\{f\}=\dfrac{1-\cos\alpha}{\alpha^2}$",
  sol=[r"$\int_0^1(1-x)\cos\alpha x\,dx=\left[\frac{(1-x)\sin\alpha x}{\alpha}\right]_0^1+\frac1\alpha\int_0^1\sin\alpha x\,dx$",
       r"$=0+\frac{1-\cos\alpha}{\alpha^2}$"],
  check=_c)
