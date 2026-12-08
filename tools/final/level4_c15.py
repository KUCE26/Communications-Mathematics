"""기말 4단계 · 심화 추가분 — Ch.15 푸리에 적분과 푸리에 변환: F4-49 ~ F4-63"""
from lib import *  # noqa: F401,F403

kk_ = symbols('k', positive=True)


def _osc(f, w):
    """∫_0^∞ f(α) dα (진동 적분, 각진동수 w)"""
    return mp.quadosc(f, [0, mp.inf], omega=w)


def _sinc(cc):
    return _osc(lambda a: mp.sin(cc*a)/a, cc)


# ───────── 15.3 푸리에 적분 ─────────
def _c():
    x0 = mp.mpf('1.3')
    assert abs(_osc(lambda a: mp.cos(a*x0)/(a*a + 4), x0) - mp.pi/4*mp.e**(-2*x0)) < 1e-9
    assert abs(_osc(lambda a: a*mp.sin(a*x0)/(a*a + 4), x0) - mp.pi/2*mp.e**(-2*x0)) < 1e-8
P(id="F4-49", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=e^{-2x}\ (x>0)$ 의 푸리에 코사인 적분과 사인 적분 표현을 각각 이용해, $x>0$ 일 때 (a) $\displaystyle\int_0^\infty\frac{\cos\alpha x}{\alpha^2+4}\,d\alpha$ 와 (b) $\displaystyle\int_0^\infty\frac{\alpha\sin\alpha x}{\alpha^2+4}\,d\alpha$ 를 구하시오.",
  hint=r"코사인: $A(\alpha)=\frac{2}{4+\alpha^2}$, $f=\frac2\pi\int_0^\infty A\cos\alpha x\,d\alpha$. 사인: $B(\alpha)=\frac{\alpha}{4+\alpha^2}$, $f=\frac2\pi\int_0^\infty B\sin\alpha x\,d\alpha$.",
  ans=r"(a) $\dfrac\pi4e^{-2x}$ $\quad$ (b) $\dfrac\pi2e^{-2x}$",
  sol=[r"(a) $e^{-2x}=\frac2\pi\int_0^\infty\frac{2\cos\alpha x}{4+\alpha^2}\,d\alpha$ → $\int_0^\infty\frac{\cos\alpha x}{\alpha^2+4}\,d\alpha=\frac\pi4e^{-2x}$",
       r"(b) $e^{-2x}=\frac2\pi\int_0^\infty\frac{\alpha\sin\alpha x}{4+\alpha^2}\,d\alpha$ → $\frac\pi2e^{-2x}$",
       r"(b) 는 (a) 를 $x$ 로 미분해 부호를 바꾼 것과도 같아요. 같은 함수를 우함수·기함수로 확장한 두 표현이에요."],
  check=_c)


def _c():
    va = mp.quad(lambda a: (a*a + 2)/(a**4 + 4), [0, 1, mp.inf])
    assert abs(va - mp.pi/2) < 1e-12
    vb = _osc(lambda a: (a*a + 2)*mp.cos(a)/(a**4 + 4), 1)
    assert abs(vb - mp.pi/(2*mp.e)*mp.cos(1)) < 1e-9
P(id="F4-50", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$e^{-x}\cos x=\dfrac2\pi\displaystyle\int_0^\infty\frac{\alpha^2+2}{\alpha^4+4}\cos\alpha x\,d\alpha\ (x\ge0)$ 를 이용해 (a) $\displaystyle\int_0^\infty\frac{\alpha^2+2}{\alpha^4+4}\,d\alpha$ 와 (b) $\displaystyle\int_0^\infty\frac{(\alpha^2+2)\cos\alpha}{\alpha^4+4}\,d\alpha$ 를 구하시오.",
  hint=r"우함수 확장 $e^{-|x|}\cos x$ 는 모든 점에서 연속이에요. $x=0$ 과 $x=1$ 을 대입해요.",
  ans=r"(a) $\dfrac\pi2$ $\quad$ (b) $\dfrac{\pi\cos1}{2e}$",
  sol=[r"(a) $x=0$: $1=\frac2\pi\int_0^\infty\frac{\alpha^2+2}{\alpha^4+4}\,d\alpha$ → $\frac\pi2$",
       r"(b) $x=1$: $e^{-1}\cos1=\frac2\pi\int_0^\infty\frac{(\alpha^2+2)\cos\alpha}{\alpha^4+4}\,d\alpha$ → $\frac{\pi\cos1}{2e}$"],
  check=_c)


def _c():
    N = 200
    g = lambda a: (1 + mp.cos(a*mp.pi))/(1 - a*a) if abs(a - 1) > 1e-9 else mp.mpf(0)
    q = mp.quad(g, [0, 0.5] + [mp.mpf(j) + 0.5 for j in range(1, N)] + [N])
    assert abs(q - 1/mp.mpf(N)) < 1e-4          # ∫_N^∞ ≈ −1/N 이므로 전체는 0
P(id="F4-51", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\sin x\ (0\le x\le\pi)$, $0$ (그 밖) 의 푸리에 적분 표현 $f(x)=\dfrac1\pi\displaystyle\int_0^\infty\frac{\cos\alpha x+\cos\alpha(\pi-x)}{1-\alpha^2}\,d\alpha$ 에 $x=0$ 을 대입해 $\displaystyle\int_0^\infty\frac{1+\cos\alpha\pi}{1-\alpha^2}\,d\alpha$ 의 값을 구하시오. 또 피적분함수가 $\alpha=1$ 에서 문제가 없는 이유를 쓰시오.",
  hint=r"$f$ 는 $x=0$ 에서 연속이고 $f(0)=0$. $\alpha\to1$ 일 때 분자 $1+\cos\alpha\pi$ 도 $0$ 이 돼요.",
  ans=r"$0$ — $\alpha=1$ 은 제거가능(분자가 2차로 $0$, 분모가 1차로 $0$ → 극한 $0$)",
  sol=[r"$x=0$: $0=f(0)=\frac1\pi\int_0^\infty\frac{1+\cos\alpha\pi}{1-\alpha^2}\,d\alpha$ → 적분값 $0$",
       r"$\alpha=1$ 근처: $1+\cos\alpha\pi\approx\frac{\pi^2}{2}(\alpha-1)^2$, $1-\alpha^2\approx-2(\alpha-1)$ → 비는 $0$ 으로 가요. 진짜 특이점이 아니에요.",
       r"($0<\alpha<1$ 에서 양수, $\alpha>1$ 에서 음수라 서로 상쇄돼요.)"],
  check=_c)


def _c():
    v = (3*_sinc(1) - _sinc(3))/4
    assert abs(v - mp.pi/4) < 1e-9
    assert EQ(simplify(sin(x)**3 - (3*sin(x) - sin(3*x))/4), 0)
P(id="F4-52", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"펄스 함수의 푸리에 적분에서 얻는 $\displaystyle\int_0^\infty\frac{\sin c\alpha}{\alpha}\,d\alpha=\frac\pi2\ (c>0)$ 를 이용해 $\displaystyle\int_0^\infty\frac{\sin^3\alpha}{\alpha}\,d\alpha$ 를 구하시오.",
  hint=r"3배각 공식 $\sin3\alpha=3\sin\alpha-4\sin^3\alpha$ 로 $\sin^3\alpha$ 를 일차 사인들의 합으로 바꿔요.",
  ans=r"$\dfrac\pi4$",
  sol=[r"$\sin^3\alpha=\frac{3\sin\alpha-\sin3\alpha}{4}$",
       r"$\int_0^\infty\frac{\sin^3\alpha}{\alpha}\,d\alpha=\frac34\cdot\frac\pi2-\frac14\cdot\frac\pi2=\frac\pi4$"],
  check=_c)


def _c():
    va = (_sinc(4) - _sinc(2))/2
    vb = (_sinc(4) + _sinc(2))/2
    assert abs(va) < 1e-9 and abs(vb - mp.pi/2) < 1e-9
P(id="F4-53", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 예제 유형 · 새 문제",
  q=r"$\displaystyle\frac2\pi\int_0^\infty\frac{\sin a\alpha\cos\alpha x}{\alpha}\,d\alpha=\begin{cases}1,&|x|<a\\\frac12,&|x|=a\\0,&|x|>a\end{cases}$ 를 이용해 (a) $\displaystyle\int_0^\infty\frac{\sin\alpha\cos3\alpha}{\alpha}\,d\alpha$ 와 (b) $\displaystyle\int_0^\infty\frac{\sin3\alpha\cos\alpha}{\alpha}\,d\alpha$ 를 구하시오.",
  hint=r"(a) 는 $a=1$, $x=3$ (펄스 밖), (b) 는 $a=3$, $x=1$ (펄스 안) 이에요.",
  ans=r"(a) $0$ $\quad$ (b) $\dfrac\pi2$",
  sol=[r"(a) $a=1$, $x=3$: $|x|>a$ → $\frac2\pi\int=0$ → $0$",
       r"(b) $a=3$, $x=1$: $|x|<a$ → $\frac2\pi\int=1$ → $\frac\pi2$",
       r"사인과 코사인의 인수를 맞바꾸면 값이 달라져요. (곱을 합으로 바꿔 $\frac12\int\frac{\sin4\alpha\mp\sin2\alpha}{\alpha}d\alpha$ 로도 확인)"],
  check=_c)


def _c():
    assert EQ(2*integrate(x*exp(-x)*sin(A*x), (x, 0, oo), conds='none'), 4*A/(1 + A**2)**2)
    v = _osc(lambda a: a*mp.sin(a)/(1 + a*a)**2, 1)
    assert abs(v - mp.pi/(4*mp.e)) < 1e-10
P(id="F4-54", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=xe^{-|x|}$ 의 푸리에 적분 표현을 구하고, 이를 이용해 $\displaystyle\int_0^\infty\frac{\alpha\sin\alpha}{(1+\alpha^2)^2}\,d\alpha$ 를 구하시오.",
  hint=r"기함수라 $A=0$, $B(\alpha)=2\int_0^\infty xe^{-x}\sin\alpha x\,dx=\frac{4\alpha}{(1+\alpha^2)^2}$. $x=1$ 을 대입해요.",
  ans=r"$xe^{-|x|}=\dfrac4\pi\displaystyle\int_0^\infty\frac{\alpha\sin\alpha x}{(1+\alpha^2)^2}\,d\alpha$, 적분값 $\dfrac{\pi}{4e}$",
  sol=[r"$\int_0^\infty xe^{-x}\sin\alpha x\,dx=\operatorname{Im}\frac{1}{(1-i\alpha)^2}=\frac{2\alpha}{(1+\alpha^2)^2}$ → $B(\alpha)=\frac{4\alpha}{(1+\alpha^2)^2}$",
       r"$f(x)=\frac1\pi\int_0^\infty B(\alpha)\sin\alpha x\,d\alpha=\frac4\pi\int_0^\infty\frac{\alpha\sin\alpha x}{(1+\alpha^2)^2}\,d\alpha$",
       r"$x=1$: $e^{-1}=\frac4\pi\int_0^\infty\frac{\alpha\sin\alpha}{(1+\alpha^2)^2}\,d\alpha$ → $\frac{\pi}{4e}$"],
  check=_c)


def _c():
    C = integrate(exp(-x)*exp(I*A*x), (x, 0, oo), conds='none')
    assert EQ(C, 1/(1 - I*A))
    Ar = integrate(exp(-x)*cos(A*x), (x, 0, oo), conds='none'); Br = integrate(exp(-x)*sin(A*x), (x, 0, oo), conds='none')
    assert EQ(C, Ar + I*Br) and EQ(Ar, 1/(1 + A**2)) and EQ(Br, A/(1 + A**2))
    x0 = mp.mpf('0.6')
    val = 1/mp.pi*(mp.quadosc(lambda a_: mp.cos(a_*x0)/(1 + a_*a_), [0, mp.inf], omega=x0) + mp.quadosc(lambda a_: a_*mp.sin(a_*x0)/(1 + a_*a_), [0, mp.inf], omega=x0))
    assert abs(val - mp.exp(-x0)) < 1e-8
P(id="F4-55", ch=15, sec="15.3", type="15-fint",
  src=r"수업 15.3 복소형식 · 새 문제",
  q=r"$f(x)=\begin{cases}0,&x<0\\e^{-x},&x>0\end{cases}$ 의 푸리에 적분을 복소형식 $f(x)=\dfrac{1}{2\pi}\displaystyle\int_{-\infty}^\infty C(\alpha)e^{-i\alpha x}\,d\alpha$ 로 쓸 때 $C(\alpha)$ 를 구하고, $C(\alpha)=A(\alpha)+iB(\alpha)$ 임을 확인해 실수형 푸리에 적분 표현도 쓰시오.",
  hint=r"$C(\alpha)=\int_{-\infty}^\infty f(x)e^{i\alpha x}dx=\int_0^\infty e^{-(1-i\alpha)x}dx$. 분모를 실수화하면 실수부가 $A(\alpha)$, 허수부가 $B(\alpha)$ 예요.",
  ans=r"$C(\alpha)=\dfrac{1}{1-i\alpha}=\dfrac{1+i\alpha}{1+\alpha^2}$, $\ f(x)=\dfrac1\pi\displaystyle\int_0^\infty\frac{\cos\alpha x+\alpha\sin\alpha x}{1+\alpha^2}\,d\alpha$",
  sol=[r"$C(\alpha)=\int_0^\infty e^{-(1-i\alpha)x}dx=\frac{1}{1-i\alpha}=\frac{1+i\alpha}{1+\alpha^2}$",
       r"$A(\alpha)=\int_0^\infty e^{-x}\cos\alpha x\,dx=\frac{1}{1+\alpha^2}$, $\ B(\alpha)=\int_0^\infty e^{-x}\sin\alpha x\,dx=\frac{\alpha}{1+\alpha^2}$ → $C=A+iB$",
       r"실수형: $f(x)=\frac1\pi\int_0^\infty[A\cos\alpha x+B\sin\alpha x]\,d\alpha=\frac1\pi\int_0^\infty\frac{\cos\alpha x+\alpha\sin\alpha x}{1+\alpha^2}\,d\alpha$"],
  check=_c)


# ───────── 15.4 푸리에 변환 ─────────
def _c():
    f = x*exp(-x)
    Fs = integrate(f*sin(A*x), (x, 0, oo), conds='none'); Fc = integrate(f*cos(A*x), (x, 0, oo), conds='none')
    assert EQ(Fs, 2*A/(1 + A**2)**2) and EQ(Fc, (1 - A**2)/(1 + A**2)**2)
    assert EQ(1/(1 + A**2) - Fc, A*Fs) and EQ(A/(1 + A**2) - Fs, -A*Fc)
P(id="F4-56", ch=15, sec="15.4", type="15-ftrans",
  src=r"수업 15.4 연산 성질 · 새 문제",
  q=r"$f(x)=xe^{-x}\ (x>0)$ 에 대해 $f'(x)=e^{-x}-f(x)$ 이다. 성질 $\mathcal F_c\{f'\}=\alpha\mathcal F_s\{f\}-f(0)$, $\ \mathcal F_s\{f'\}=-\alpha\mathcal F_c\{f\}$ 와 $\mathcal F_c\{e^{-x}\}=\dfrac{1}{1+\alpha^2}$, $\mathcal F_s\{e^{-x}\}=\dfrac{\alpha}{1+\alpha^2}$ 를 이용해, 적분하지 않고 $\mathcal F_s\{f\}$ 와 $\mathcal F_c\{f\}$ 를 구하시오.",
  hint=r"$f'=e^{-x}-f$ 의 양변에 코사인 변환, 사인 변환을 각각 취하면 $\mathcal F_s\{f\}$, $\mathcal F_c\{f\}$ 에 대한 연립방정식이 돼요. $f(0)=0$.",
  ans=r"$\mathcal F_s\{xe^{-x}\}=\dfrac{2\alpha}{(1+\alpha^2)^2}$, $\ \mathcal F_c\{xe^{-x}\}=\dfrac{1-\alpha^2}{(1+\alpha^2)^2}$",
  sol=[r"$S=\mathcal F_s\{f\}$, $C=\mathcal F_c\{f\}$ 라 하면 코사인 변환: $\frac{1}{1+\alpha^2}-C=\alpha S$",
       r"사인 변환: $\frac{\alpha}{1+\alpha^2}-S=-\alpha C$ → $S=\frac{\alpha}{1+\alpha^2}+\alpha C$",
       r"대입: $\frac{1}{1+\alpha^2}-C=\frac{\alpha^2}{1+\alpha^2}+\alpha^2C$ → $C=\frac{1-\alpha^2}{(1+\alpha^2)^2}$",
       r"$S=\frac{\alpha}{1+\alpha^2}+\frac{\alpha(1-\alpha^2)}{(1+\alpha^2)^2}=\frac{2\alpha}{(1+\alpha^2)^2}$"],
  check=_c)


def _c():
    g, h = exp(-x)*sin(x), exp(-x)*cos(x)
    assert EQ(diff(g, x, 2), -2*h) and EQ(diff(h, x, 2), 2*g)
    G = integrate(g*sin(A*x), (x, 0, oo), conds='none'); H = integrate(h*sin(A*x), (x, 0, oo), conds='none')
    assert EQ(G, 2*A/(A**4 + 4)) and EQ(H, A**3/(A**4 + 4))
P(id="F4-57", ch=15, sec="15.4", type="15-ftrans",
  src=r"수업 15.4 연산 성질 · 새 문제",
  q=r"$g(x)=e^{-x}\sin x$, $h(x)=e^{-x}\cos x\ (x>0)$ 에 대해 $g''=-2h$, $h''=2g$ 임을 확인하고, 성질 $\mathcal F_s\{f''(x)\}=-\alpha^2\mathcal F_s\{f\}+\alpha f(0)$ 를 두 함수에 적용해 $\mathcal F_s\{g\}$ 와 $\mathcal F_s\{h\}$ 를 구하시오.",
  hint=r"$G=\mathcal F_s\{g\}$, $H=\mathcal F_s\{h\}$ 로 놓으면 $-2H=-\alpha^2G+\alpha g(0)$, $\ 2G=-\alpha^2H+\alpha h(0)$. $g(0)=0$, $h(0)=1$.",
  ans=r"$\mathcal F_s\{e^{-x}\sin x\}=\dfrac{2\alpha}{\alpha^4+4}$, $\ \mathcal F_s\{e^{-x}\cos x\}=\dfrac{\alpha^3}{\alpha^4+4}$",
  sol=[r"$g'=h-g$, $h'=-h-g$ → $g''=h'-g'=-2h$, $\ h''=-h'-g'=2g$",
       r"$g$ 에 적용: $-2H=-\alpha^2G$ → $H=\frac{\alpha^2}{2}G$",
       r"$h$ 에 적용: $2G=-\alpha^2H+\alpha=-\frac{\alpha^4}{2}G+\alpha$ → $G=\frac{2\alpha}{\alpha^4+4}$",
       r"$H=\frac{\alpha^2}{2}\cdot\frac{2\alpha}{\alpha^4+4}=\frac{\alpha^3}{\alpha^4+4}$"],
  check=_c)


def _c():
    for x0 in (R(3, 4), R(7, 2)):
        assert EQ(2/pi*integrate((2 - t)*cos(t*x0), (t, 0, 2)), 2*(1 - cos(2*x0))/(pi*x0**2))
    v = mp.quad(lambda u: mp.sin(u)**2*mp.cos(u)/(u*u), mp.linspace(0, 400, 161))
    assert abs(v - mp.pi/4) < 5e-3
    al0 = mp.mpf('0.6')
    w = mp.quad(lambda u: 2*(1 - mp.cos(2*u))/(mp.pi*u*u)*mp.cos(al0*u), mp.linspace(0, 400, 161))
    assert abs(w - (2 - al0)) < 5e-3
P(id="F4-58", ch=15, sec="15.4", type="15-ftrans",
  src=r"숙제 15.4 #28 유형 · 숫자 바꾼 문제",
  q=r"적분방정식 $\displaystyle\int_0^\infty f(x)\cos\alpha x\,dx=\begin{cases}2-\alpha,&0\le\alpha\le2\\0,&\alpha>2\end{cases}$ 을 만족하는 $f(x)$ 를 구하고, 이 결과에 $\alpha=1$ 을 대입해 $\displaystyle\int_0^\infty\frac{\sin^2x\cos x}{x^2}\,dx$ 의 값을 구하시오.",
  hint=r"좌변은 $\mathcal F_c\{f\}$ 이므로 역변환 $f(x)=\frac2\pi\int_0^\infty F(\alpha)\cos\alpha x\,d\alpha$ 를 써요. 그다음 $1-\cos2x=2\sin^2x$.",
  ans=r"$f(x)=\dfrac{2(1-\cos2x)}{\pi x^2}=\dfrac{4\sin^2x}{\pi x^2}$, $\ \displaystyle\int_0^\infty\frac{\sin^2x\cos x}{x^2}\,dx=\frac\pi4$",
  sol=[r"$f(x)=\frac2\pi\int_0^2(2-\alpha)\cos\alpha x\,d\alpha=\frac2\pi\left[\frac{(2-\alpha)\sin\alpha x}{x}-\frac{\cos\alpha x}{x^2}\right]_0^2=\frac{2(1-\cos2x)}{\pi x^2}$",
       r"$1-\cos2x=2\sin^2x$ 이므로 $f(x)=\frac{4\sin^2x}{\pi x^2}$",
       r"주어진 식에 $\alpha=1$: $\int_0^\infty\frac{4\sin^2x}{\pi x^2}\cos x\,dx=2-1=1$ → $\int_0^\infty\frac{\sin^2x\cos x}{x^2}\,dx=\frac\pi4$"],
  check=_c)


def _c():
    f = 2/pi*integrate(exp(-A)*sin(A*x), (A, 0, oo), conds='none')
    assert EQ(f, 2*x/(pi*(1 + x**2)))
    v = mp.quadosc(lambda u: u*mp.sin(2*u)/(1 + u*u), [0, mp.inf], omega=2)
    assert abs(v - mp.pi/2*mp.exp(-2)) < 1e-8
P(id="F4-59", ch=15, sec="15.4", type="15-ftrans",
  src=r"숙제 15.4 #28 유형 · 새 문제",
  q=r"적분방정식 $\displaystyle\int_0^\infty f(x)\sin\alpha x\,dx=e^{-\alpha}\ (\alpha>0)$ 을 만족하는 $f(x)$ 를 구하고, 이 결과를 이용해 $\displaystyle\int_0^\infty\frac{x\sin2x}{1+x^2}\,dx$ 를 구하시오.",
  hint=r"좌변은 $\mathcal F_s\{f\}$ 예요. 역변환 $f(x)=\frac2\pi\int_0^\infty e^{-\alpha}\sin\alpha x\,d\alpha$ 를 계산하고, 구한 $f$ 를 주어진 식에 다시 넣어 $\alpha=2$ 를 대입해요.",
  ans=r"$f(x)=\dfrac{2x}{\pi(1+x^2)}$, $\ \displaystyle\int_0^\infty\frac{x\sin2x}{1+x^2}\,dx=\frac{\pi}{2e^2}$",
  sol=[r"$f(x)=\frac2\pi\int_0^\infty e^{-\alpha}\sin\alpha x\,d\alpha=\frac2\pi\cdot\frac{x}{1+x^2}$",
       r"주어진 식에 대입: $\frac2\pi\int_0^\infty\frac{x\sin\alpha x}{1+x^2}\,dx=e^{-\alpha}$",
       r"$\alpha=2$: $\int_0^\infty\frac{x\sin2x}{1+x^2}\,dx=\frac\pi2e^{-2}$"],
  check=_c)


def _c():
    xx = symbols('xx', positive=True)
    val = 2/pi*integrate(t*exp(-t)*sin(t*xx), (t, 0, oo), conds='none')
    assert EQ(val, 4*xx/(pi*(1 + xx**2)**2))
P(id="F4-60", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"적분방정식 $\displaystyle\int_0^\infty f(x)\sin\alpha x\,dx=\alpha e^{-\alpha}\ (\alpha>0)$ 을 만족하는 $f(x)$ 를 구하시오.",
  hint=r"사인 역변환 $f(x)=\frac2\pi\int_0^\infty\alpha e^{-\alpha}\sin\alpha x\,d\alpha$. $\int_0^\infty\alpha e^{-(1-ix)\alpha}d\alpha=\frac{1}{(1-ix)^2}$ 의 허수부를 써요.",
  ans=r"$f(x)=\dfrac{4x}{\pi(1+x^2)^2}$",
  sol=[r"$\int_0^\infty\alpha e^{-\alpha}\sin\alpha x\,d\alpha=\operatorname{Im}\frac{1}{(1-ix)^2}=\operatorname{Im}\frac{(1+ix)^2}{(1+x^2)^2}=\frac{2x}{(1+x^2)^2}$",
       r"$f(x)=\frac2\pi\cdot\frac{2x}{(1+x^2)^2}=\frac{4x}{\pi(1+x^2)^2}$"],
  check=_c)


def _c():
    F = integrate(exp(-x)*exp(I*A*x), (x, 0, oo), conds='none') + integrate(exp(2*x)*exp(I*A*x), (x, -oo, 0), conds='none')
    assert EQ(F, 1/(1 - I*A) + 1/(2 + I*A))
    assert EQ(re(F), 1/(1 + A**2) + 2/(4 + A**2))
    assert integrate(1/(1 + x**2) + 2/(4 + x**2), (x, -oo, oo)) == 2*pi
P(id="F4-61", ch=15, sec="15.4", type="15-ftrans",
  src=r"수업 15.4 변환쌍 · 새 문제",
  q=r"$f(x)=\begin{cases}e^{2x},&x<0\\e^{-x},&x>0\end{cases}$ 의 푸리에 변환 $F(\alpha)=\displaystyle\int_{-\infty}^\infty f(x)e^{i\alpha x}dx$ 를 구하고, 역변환에 $x=0$ 을 대입해 $\displaystyle\int_{-\infty}^\infty\left[\frac{1}{1+\alpha^2}+\frac{2}{4+\alpha^2}\right]d\alpha$ 의 값을 구하시오.",
  hint=r"$x<0$, $x>0$ 으로 나눠 적분해요. 역변환 $f(0)=\frac{1}{2\pi}\int_{-\infty}^\infty F(\alpha)\,d\alpha$ 에서 $F$ 의 허수부는 기함수라 적분에 기여하지 않아요.",
  ans=r"$F(\alpha)=\dfrac{1}{1-i\alpha}+\dfrac{1}{2+i\alpha}$, 적분값 $2\pi$",
  sol=[r"$\int_0^\infty e^{-(1-i\alpha)x}dx=\frac{1}{1-i\alpha}$, $\ \int_{-\infty}^0e^{(2+i\alpha)x}dx=\frac{1}{2+i\alpha}$",
       r"$F(\alpha)=\frac{1+i\alpha}{1+\alpha^2}+\frac{2-i\alpha}{4+\alpha^2}$ → 실수부 $\frac{1}{1+\alpha^2}+\frac{2}{4+\alpha^2}$, 허수부는 $\alpha$ 의 기함수",
       r"$f$ 는 $x=0$ 에서 연속이고 $f(0)=1$: $1=\frac{1}{2\pi}\int_{-\infty}^\infty\left[\frac{1}{1+\alpha^2}+\frac{2}{4+\alpha^2}\right]d\alpha$",
       r"적분값 $=2\pi$ (직접 계산해도 $\pi+\pi$)"],
  check=_c)


def _c():
    Fs = integrate(sin(x)*sin(A*x), (x, 0, pi))
    for a0 in (R(1, 3), R(5, 2)):
        assert EQ(Fs.subs(A, a0), sin(a0*pi)/(1 - a0**2))
    g = lambda a_: mp.sin(a_*mp.pi)*mp.sin(a_*mp.pi/2)/(1 - a_*a_) if abs(a_ - 1) > 1e-12 else mp.pi/2
    v = mp.quad(g, mp.linspace(0, 400, 801))            # 꼬리는 O(1/400)
    assert abs(v - mp.pi/2) < 5e-3
P(id="F4-62", ch=15, sec="15.4", type="15-ftrans",
  src=r"수업 15.4 변환쌍 · 새 문제",
  q=r"$f(x)=\begin{cases}\sin x,&0<x<\pi\\0,&x>\pi\end{cases}$ 의 푸리에 사인 변환을 구하고, 역변환에 $x=\dfrac\pi2$ 를 대입해 $\displaystyle\int_0^\infty\frac{\sin\alpha\pi\,\sin\frac{\alpha\pi}{2}}{1-\alpha^2}\,d\alpha$ 의 값을 구하시오.",
  hint=r"$\sin x\sin\alpha x=\frac12[\cos(1-\alpha)x-\cos(1+\alpha)x]$, $\ \sin(1\mp\alpha)\pi=\pm\sin\alpha\pi$. 역변환은 $f(x)=\frac2\pi\int_0^\infty F(\alpha)\sin\alpha x\,d\alpha$.",
  ans=r"$\mathcal F_s\{f\}=\dfrac{\sin\alpha\pi}{1-\alpha^2}$, 적분값 $\dfrac\pi2$",
  sol=[r"$\mathcal F_s\{f\}=\frac12\left[\frac{\sin(1-\alpha)\pi}{1-\alpha}-\frac{\sin(1+\alpha)\pi}{1+\alpha}\right]=\frac{\sin\alpha\pi}{2}\left[\frac{1}{1-\alpha}+\frac{1}{1+\alpha}\right]=\frac{\sin\alpha\pi}{1-\alpha^2}$",
       r"역변환: $f(x)=\frac2\pi\int_0^\infty\frac{\sin\alpha\pi}{1-\alpha^2}\sin\alpha x\,d\alpha$",
       r"$x=\frac\pi2$ (연속, $f=1$): $1=\frac2\pi\int_0^\infty\frac{\sin\alpha\pi\sin\frac{\alpha\pi}{2}}{1-\alpha^2}\,d\alpha$ → $\frac\pi2$"],
  check=_c)


def _c():
    a0 = mp.mpf('1.1')
    Fg = mp.quad(lambda u: mp.exp(-2*abs(u))*mp.expj(a0*u), [-mp.inf, 0, mp.inf])
    Fh = mp.quad(lambda u: mp.sign(u)*mp.exp(-2*abs(u))*mp.expj(a0*u), [-mp.inf, 0, mp.inf])
    Fo = mp.quad(lambda u: mp.exp(-2*u)*mp.expj(a0*u), [0, mp.inf])
    assert abs(Fg - 4/(4 + a0**2)) < 1e-10 and abs(Fh - 2j*a0/(4 + a0**2)) < 1e-10
    assert abs(Fo - (Fg + Fh)/2) < 1e-10 and abs(Fo - 1/(2 - 1j*a0)) < 1e-10
P(id="F4-63", ch=15, sec="15.4", type="15-ftrans",
  src=r"수업 15.4 정의 (세 변환의 관계) · 새 문제",
  q=r"$\mathcal F_c\{e^{-2x}\}=\dfrac{2}{4+\alpha^2}$, $\mathcal F_s\{e^{-2x}\}=\dfrac{\alpha}{4+\alpha^2}$ 를 이용해 (a) 우함수 $g(x)=e^{-2|x|}$, (b) 기함수 $h(x)=\begin{cases}e^{-2x},&x>0\\-e^{2x},&x<0\end{cases}$, (c) $k(x)=\begin{cases}e^{-2x},&x>0\\0,&x<0\end{cases}$ 의 푸리에 변환 $\mathcal F\{\cdot\}=\int_{-\infty}^\infty(\cdot)\,e^{i\alpha x}dx$ 를 각각 구하시오.",
  hint=r"우함수면 $\mathcal F=2\mathcal F_c$, 기함수면 $\mathcal F=2i\mathcal F_s$. 그리고 $k=\frac{g+h}{2}$ 예요.",
  ans=r"(a) $\dfrac{4}{4+\alpha^2}$ $\quad$ (b) $\dfrac{2i\alpha}{4+\alpha^2}$ $\quad$ (c) $\dfrac{2+i\alpha}{4+\alpha^2}=\dfrac{1}{2-i\alpha}$",
  sol=[r"(a) 우함수: $\mathcal F\{g\}=2\int_0^\infty e^{-2x}\cos\alpha x\,dx=2\mathcal F_c\{e^{-2x}\}=\frac{4}{4+\alpha^2}$",
       r"(b) 기함수: $\mathcal F\{h\}=2i\int_0^\infty e^{-2x}\sin\alpha x\,dx=2i\mathcal F_s\{e^{-2x}\}=\frac{2i\alpha}{4+\alpha^2}$",
       r"(c) $k=\frac{g+h}{2}$ → $\mathcal F\{k\}=\frac{2+i\alpha}{4+\alpha^2}=\frac{1}{2-i\alpha}$. 즉 $x<0$ 에서 $0$ 인 함수는 $\mathcal F=\mathcal F_c+i\mathcal F_s$"],
  check=_c)
