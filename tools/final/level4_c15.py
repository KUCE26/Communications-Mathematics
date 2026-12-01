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
    x0 = mp.mpf('0.7')
    v = 1/mp.sqrt(mp.pi)*mp.quad(lambda a: mp.exp(-a*a/4)*mp.cos(a*x0), [0, 2, 6, 14, mp.inf])
    assert abs(v - mp.exp(-x0**2)) < 1e-10
    assert EQ(2*integrate(exp(-x**2)*cos(A*x), (x, 0, oo)), sqrt(pi)*exp(-A**2/4))
P(id="F4-55", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3·15.4 연습문제 유형 · 새 문제",
  q=r"$\displaystyle\int_{-\infty}^\infty e^{-x^2}\cos\alpha x\,dx=\sqrt\pi\,e^{-\alpha^2/4}$ 임을 이용해 $f(x)=e^{-x^2}$ 의 푸리에 적분 표현을 쓰고, $x=0$ 을 대입해 $\displaystyle\int_0^\infty e^{-\alpha^2/4}\,d\alpha$ 를 구하시오.",
  hint=r"우함수라 $B=0$, $A(\alpha)=\sqrt\pi e^{-\alpha^2/4}$, $f(x)=\frac1\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha$.",
  ans=r"$e^{-x^2}=\dfrac{1}{\sqrt\pi}\displaystyle\int_0^\infty e^{-\alpha^2/4}\cos\alpha x\,d\alpha$, $\ \displaystyle\int_0^\infty e^{-\alpha^2/4}\,d\alpha=\sqrt\pi$",
  sol=[r"$A(\alpha)=\sqrt\pi e^{-\alpha^2/4}$ → $f(x)=\frac1\pi\int_0^\infty\sqrt\pi e^{-\alpha^2/4}\cos\alpha x\,d\alpha$",
       r"$x=0$: $1=\frac{1}{\sqrt\pi}\int_0^\infty e^{-\alpha^2/4}\,d\alpha$ → $\sqrt\pi$ (치환 $\alpha=2u$ 로도 $2\cdot\frac{\sqrt\pi}{2}$)",
       r"가우스 함수는 푸리에 적분에서도 가우스 함수 꼴이 그대로 나와요."],
  check=_c)


# ───────── 15.4 푸리에 변환 ─────────
def _c():
    u = exp(-x**2/(1 + 4*kk_*t))/sqrt(1 + 4*kk_*t)
    assert EQ(simplify(diff(u, t) - kk_*diff(u, x, 2)), 0)
    assert EQ(u.subs(t, 0), exp(-x**2))
P(id="F4-56", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 예제 (열방정식) 유형 · 새 문제",
  q=r"$u_t=ku_{xx}\ (-\infty<x<\infty,\ t>0)$, $u(x,0)=e^{-x^2}$ 을 푸리에 변환으로 풀려고 한다. $U(\alpha,t)=\mathcal F\{u\}$ 가 만족하는 식을 풀고, $\mathcal F\{e^{-ax^2}\}=\sqrt{\dfrac\pi a}\,e^{-\alpha^2/(4a)}$ 를 이용해 $u(x,t)$ 를 구하시오.",
  hint=r"$\mathcal F\{u_{xx}\}=-\alpha^2U$ → $U_t=-k\alpha^2U$. 해 $U=\sqrt\pi e^{-\alpha^2(1/4+kt)}$ 를 $\frac{1}{4a}=\frac14+kt$ 로 놓고 주어진 변환쌍과 맞춰요.",
  ans=r"$u(x,t)=\dfrac{1}{\sqrt{1+4kt}}\exp\left(-\dfrac{x^2}{1+4kt}\right)$",
  sol=[r"$x$ 에 대해 변환: $U_t=-k\alpha^2U$, $U(\alpha,0)=\sqrt\pi e^{-\alpha^2/4}$ → $U=\sqrt\pi e^{-\alpha^2/4}e^{-k\alpha^2t}=\sqrt\pi\,e^{-\alpha^2\left(\frac14+kt\right)}$",
       r"$\frac{1}{4a}=\frac14+kt$ → $a=\frac{1}{1+4kt}$. 이때 $\sqrt\pi\,e^{-\alpha^2/(4a)}=\sqrt a\cdot\sqrt{\frac\pi a}e^{-\alpha^2/(4a)}=\sqrt a\,\mathcal F\{e^{-ax^2}\}$",
       r"$u=\sqrt a\,e^{-ax^2}=\frac{1}{\sqrt{1+4kt}}e^{-x^2/(1+4kt)}$ (시간이 지나며 낮고 넓게 퍼지는 가우스 함수)"],
  check=_c)


def _c():
    a0 = mp.mpf('1.1')
    v = mp.quad(lambda u: u*mp.exp(-u*u)*mp.expj(a0*u), [-mp.inf, -3, 0, 3, mp.inf])
    assert abs(v - 1j*mp.sqrt(mp.pi)*a0/2*mp.exp(-a0**2/4)) < 1e-10
P(id="F4-57", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연산 성질 · 새 문제",
  q=r"교재 정의 $F(\alpha)=\displaystyle\int_{-\infty}^\infty f(x)e^{i\alpha x}dx$ 를 $\alpha$ 로 미분해 $\mathcal F\{xf(x)\}=-iF'(\alpha)$ 임을 보이고, $\mathcal F\{e^{-x^2}\}=\sqrt\pi e^{-\alpha^2/4}$ 를 이용해 $\mathcal F\{xe^{-x^2}\}$ 를 구하시오.",
  hint=r"$\frac{d}{d\alpha}e^{i\alpha x}=ixe^{i\alpha x}$ 이므로 $F'(\alpha)=i\int xf(x)e^{i\alpha x}dx$.",
  ans=r"$\mathcal F\{xe^{-x^2}\}=\dfrac{i\sqrt\pi}{2}\,\alpha\,e^{-\alpha^2/4}$",
  sol=[r"$F'(\alpha)=\int_{-\infty}^\infty ixf(x)e^{i\alpha x}dx=i\mathcal F\{xf\}$ → $\mathcal F\{xf\}=\frac1iF'(\alpha)=-iF'(\alpha)$",
       r"$F(\alpha)=\sqrt\pi e^{-\alpha^2/4}$ → $F'(\alpha)=-\frac{\sqrt\pi}{2}\alpha e^{-\alpha^2/4}$",
       r"$\mathcal F\{xe^{-x^2}\}=\frac{i\sqrt\pi}{2}\alpha e^{-\alpha^2/4}$ (기함수의 변환이라 순허수)"],
  check=_c)


def _c():
    a0 = mp.mpf('0.6')
    v = mp.quad(lambda u: mp.exp(-abs(u))*mp.cos(2*u)*mp.expj(a0*u), [-mp.inf, -10, 0, 10, mp.inf])
    assert abs(v - (1/(1 + (a0 + 2)**2) + 1/(1 + (a0 - 2)**2))) < 1e-9
P(id="F4-58", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연습문제 유형 (변조) · 새 문제",
  q=r"$\mathcal F\{e^{-|x|}\}=\dfrac{2}{1+\alpha^2}$ (교재 정의) 와 $\cos2x=\dfrac{e^{2ix}+e^{-2ix}}{2}$ 를 이용해 $\mathcal F\{e^{-|x|}\cos2x\}$ 를 구하시오.",
  hint=r"$\mathcal F\{f(x)e^{icx}\}=\int f(x)e^{i(\alpha+c)x}dx=F(\alpha+c)$ 예요.",
  ans=r"$\dfrac{1}{1+(\alpha+2)^2}+\dfrac{1}{1+(\alpha-2)^2}$",
  sol=[r"$\mathcal F\{f(x)e^{\pm2ix}\}=F(\alpha\pm2)$",
       r"$\mathcal F\{e^{-|x|}\cos2x\}=\frac12\left[F(\alpha+2)+F(\alpha-2)\right]=\frac{1}{1+(\alpha+2)^2}+\frac{1}{1+(\alpha-2)^2}$",
       r"코사인을 곱하면 스펙트럼이 $\alpha=\pm2$ 로 옮겨져요 (변조)."],
  check=_c)


def _c():
    assert EQ(integrate(exp(-x**2/2)*cos(A*x), (x, 0, oo)), sqrt(pi/2)*exp(-A**2/2))
P(id="F4-59", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연습문제 유형 · 새 문제",
  q=r"$\mathcal F\{e^{-ax^2}\}=\displaystyle\int_{-\infty}^\infty e^{-ax^2}e^{i\alpha x}dx=\sqrt{\frac\pi a}\,e^{-\alpha^2/(4a)}$ 를 이용해 $f(x)=e^{-x^2/2}$ 의 푸리에 코사인 변환을 구하고, $f$ 와 $\mathcal F_c\{f\}$ 의 함수 꼴을 비교하시오.",
  hint=r"우함수이면 $\int_{-\infty}^\infty f(x)e^{i\alpha x}dx=2\int_0^\infty f(x)\cos\alpha x\,dx=2\mathcal F_c\{f\}$. $a=\frac12$ 을 넣어요.",
  ans=r"$\mathcal F_c\{e^{-x^2/2}\}=\sqrt{\dfrac\pi2}\,e^{-\alpha^2/2}$ — 원래 함수와 같은 꼴(상수배)",
  sol=[r"$a=\frac12$: $\mathcal F\{e^{-x^2/2}\}=\sqrt{2\pi}\,e^{-\alpha^2/2}$",
       r"$\mathcal F_c\{f\}=\frac12\mathcal F\{f\}=\sqrt{\frac\pi2}e^{-\alpha^2/2}$",
       r"$e^{-x^2/2}$ 은 코사인 변환을 해도 자기 자신의 상수배가 돼요."],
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
    y = (exp(-x) - exp(-2*x))/3
    assert EQ(simplify(diff(y, x, 2) - y + exp(-2*x)), 0) and y.subs(x, 0) == 0
    assert EQ(apart(A/((A**2 + 1)*(A**2 + 4)), A) - (A/(3*(A**2 + 1)) - A/(3*(A**2 + 4))), 0)
P(id="F4-61", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 예제 (사인 변환 응용) 유형 · 새 문제",
  q=r"푸리에 사인 변환과 $\mathcal F_s\{y''\}=-\alpha^2Y(\alpha)+\alpha y(0)$ 을 이용해 $y''-y=-e^{-2x}\ (x>0)$, $y(0)=0$, $y\to0\ (x\to\infty)$ 의 해를 구하시오.",
  hint=r"양변을 사인 변환: $-\alpha^2Y-Y=-\frac{\alpha}{\alpha^2+4}$. $Y$ 를 부분분수로 나눠 $\mathcal F_s\{e^{-ax}\}=\frac{\alpha}{\alpha^2+a^2}$ 로 되돌려요.",
  ans=r"$y=\dfrac{e^{-x}-e^{-2x}}{3}$",
  sol=[r"$-(\alpha^2+1)Y=-\frac{\alpha}{\alpha^2+4}$ → $Y=\frac{\alpha}{(\alpha^2+1)(\alpha^2+4)}$",
       r"$\frac{1}{(\alpha^2+1)(\alpha^2+4)}=\frac13\left[\frac{1}{\alpha^2+1}-\frac{1}{\alpha^2+4}\right]$ → $Y=\frac13\left[\frac{\alpha}{\alpha^2+1}-\frac{\alpha}{\alpha^2+4}\right]$",
       r"역변환: $y=\frac13\left(e^{-x}-e^{-2x}\right)$ (검산: $y(0)=0$, $y''-y=-e^{-2x}$)"],
  check=_c)


def _c():
    y = exp(-x)/3 - exp(-2*x)/6
    assert EQ(simplify(diff(y, x, 2) - 4*y + exp(-x)), 0) and diff(y, x).subs(x, 0) == 0
P(id="F4-62", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 예제 (코사인 변환 응용) 유형 · 새 문제",
  q=r"푸리에 코사인 변환과 $\mathcal F_c\{y''\}=-\alpha^2Y(\alpha)-y'(0)$ 을 이용해 $y''-4y=-e^{-x}\ (x>0)$, $y'(0)=0$, $y\to0\ (x\to\infty)$ 의 해를 구하시오.",
  hint=r"도함수 조건 $y'(0)$ 이 주어졌으니 코사인 변환이에요. $-(\alpha^2+4)Y=-\frac{1}{\alpha^2+1}$, $\ \mathcal F_c\{e^{-ax}\}=\frac{a}{\alpha^2+a^2}$.",
  ans=r"$y=\dfrac13e^{-x}-\dfrac16e^{-2x}$",
  sol=[r"$-\alpha^2Y-0-4Y=-\frac{1}{\alpha^2+1}$ → $Y=\frac{1}{(\alpha^2+1)(\alpha^2+4)}=\frac13\left[\frac{1}{\alpha^2+1}-\frac{1}{\alpha^2+4}\right]$",
       r"$\frac{1}{\alpha^2+1}=\mathcal F_c\{e^{-x}\}$, $\ \frac{1}{\alpha^2+4}=\frac12\mathcal F_c\{e^{-2x}\}$",
       r"$y=\frac13e^{-x}-\frac16e^{-2x}$ (검산: $y'(0)=-\frac13+\frac13=0$)"],
  check=_c)


def _c():
    a0 = mp.mpf('0.9')
    v = mp.quad(lambda u: mp.exp(-2*abs(u - 1))*mp.expj(a0*u), [-mp.inf, -8, 1, 10, mp.inf])
    assert abs(v - 4*mp.expj(a0)/(4 + a0**2)) < 1e-9
P(id="F4-63", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연습문제 유형 (척도·이동) · 새 문제",
  q=r"$F(\alpha)=\mathcal F\{e^{-|x|}\}=\dfrac{2}{1+\alpha^2}$ (교재 정의) 이다. 치환으로 $\mathcal F\{f(cx)\}=\dfrac1cF\left(\dfrac\alpha c\right)\ (c>0)$ 와 $\mathcal F\{f(x-a)\}=e^{i\alpha a}F(\alpha)$ 를 확인하고, 이를 써서 $\mathcal F\left\{e^{-2|x-1|}\right\}$ 를 구하시오.",
  hint=r"먼저 척도 $c=2$ 로 $\mathcal F\{e^{-2|x|}\}$ 를 구한 뒤, $a=1$ 만큼 이동해요.",
  ans=r"$\mathcal F\{e^{-2|x-1|}\}=\dfrac{4e^{i\alpha}}{4+\alpha^2}$",
  sol=[r"$u=cx$: $\int f(cx)e^{i\alpha x}dx=\frac1c\int f(u)e^{i(\alpha/c)u}du=\frac1cF\left(\frac\alpha c\right)$",
       r"$c=2$: $\mathcal F\{e^{-2|x|}\}=\frac12\cdot\frac{2}{1+\alpha^2/4}=\frac{4}{4+\alpha^2}$",
       r"$a=1$ 이동: $\mathcal F\{e^{-2|x-1|}\}=e^{i\alpha}\cdot\frac{4}{4+\alpha^2}$"],
  check=_c)
