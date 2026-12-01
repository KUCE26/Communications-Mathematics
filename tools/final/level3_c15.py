"""기말 3단계 · 응용 추가분 — Ch.15 푸리에 적분과 푸리에 변환: F3-49 ~ F3-63"""
from lib import *  # noqa: F401,F403


def _osc(f, w):
    """∫_0^∞ f(α) dα (진동 적분, 각진동수 w)"""
    return mp.quadosc(f, [0, mp.inf], omega=w)


def _sinc(c):
    """∫_0^∞ sin(cα)/α dα = π/2 (c>0) 를 수치로"""
    return _osc(lambda a: mp.sin(c*a)/a, c)


# ───────── 15.3 푸리에 적분 ─────────
def _c():
    for a0 in (R(1, 2), 2, R(3, 2)):
        assert EQ(integrate(sin(x)*cos(a0*x), (x, 0, pi)), (1 + cos(a0*pi))/(1 - a0**2))
        assert EQ(integrate(sin(x)*sin(a0*x), (x, 0, pi)), sin(a0*pi)/(1 - a0**2))
P(id="F3-49", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}\sin x,&0\le x\le\pi\\0,&x<0\ \text{또는}\ x>\pi\end{cases}$ 의 푸리에 적분 표현을 구하시오.",
  hint=r"$A(\alpha)=\int_0^\pi\sin x\cos\alpha x\,dx$, $B(\alpha)=\int_0^\pi\sin x\sin\alpha x\,dx$ 를 곱을 합으로 바꾸는 공식으로 계산하고, 마지막에 $\cos\alpha\pi\cos\alpha x+\sin\alpha\pi\sin\alpha x=\cos\alpha(\pi-x)$ 로 묶어요.",
  ans=r"$f(x)=\dfrac1\pi\displaystyle\int_0^\infty\frac{\cos\alpha x+\cos\alpha(\pi-x)}{1-\alpha^2}\,d\alpha$",
  sol=[r"$A(\alpha)=\frac12\int_0^\pi[\sin(1+\alpha)x+\sin(1-\alpha)x]\,dx=\frac{1+\cos\alpha\pi}{1-\alpha^2}$",
       r"$B(\alpha)=\frac12\int_0^\pi[\cos(1-\alpha)x-\cos(1+\alpha)x]\,dx=\frac{\sin\alpha\pi}{1-\alpha^2}$",
       r"$f(x)=\frac1\pi\int_0^\infty\frac{(1+\cos\alpha\pi)\cos\alpha x+\sin\alpha\pi\sin\alpha x}{1-\alpha^2}\,d\alpha=\frac1\pi\int_0^\infty\frac{\cos\alpha x+\cos\alpha(\pi-x)}{1-\alpha^2}\,d\alpha$"],
  check=_c)


def _c():
    got = integrate(exp(-x)*cos(x)*cos(A*x), (x, 0, oo), conds='none')
    for a0 in (R(1, 2), 1, 3):
        assert EQ(got.subs(A, a0), (a0**2 + 2)/(a0**4 + 4))
P(id="F3-50", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=e^{-x}\cos x\ (x>0)$ 의 푸리에 코사인 적분 표현을 구하시오.",
  hint=r"$\cos x\cos\alpha x=\frac12[\cos(1-\alpha)x+\cos(1+\alpha)x]$, $\ \int_0^\infty e^{-x}\cos bx\,dx=\frac{1}{1+b^2}$. 통분할 때 $(\alpha^2+2)^2-4\alpha^2=\alpha^4+4$.",
  ans=r"$e^{-x}\cos x=\dfrac2\pi\displaystyle\int_0^\infty\frac{\alpha^2+2}{\alpha^4+4}\cos\alpha x\,d\alpha$",
  sol=[r"$A(\alpha)=\frac12\left[\frac{1}{1+(1-\alpha)^2}+\frac{1}{1+(1+\alpha)^2}\right]$",
       r"$=\frac12\cdot\frac{(\alpha^2+2\alpha+2)+(\alpha^2-2\alpha+2)}{(\alpha^2-2\alpha+2)(\alpha^2+2\alpha+2)}=\frac{\alpha^2+2}{\alpha^4+4}$",
       r"$f(x)=\frac2\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha$"],
  check=_c)


def _c():
    got = integrate(exp(-x)*sin(x)*sin(A*x), (x, 0, oo), conds='none')
    for a0 in (R(1, 2), 1, 3):
        assert EQ(got.subs(A, a0), 2*a0/(a0**4 + 4))
P(id="F3-51", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=e^{-x}\sin x\ (x>0)$ 의 푸리에 사인 적분 표현을 구하시오.",
  hint=r"$\sin x\sin\alpha x=\frac12[\cos(1-\alpha)x-\cos(1+\alpha)x]$ 로 바꾼 뒤 $\int_0^\infty e^{-x}\cos bx\,dx=\frac{1}{1+b^2}$.",
  ans=r"$e^{-x}\sin x=\dfrac4\pi\displaystyle\int_0^\infty\frac{\alpha\sin\alpha x}{\alpha^4+4}\,d\alpha$",
  sol=[r"$B(\alpha)=\frac12\left[\frac{1}{1+(1-\alpha)^2}-\frac{1}{1+(1+\alpha)^2}\right]=\frac12\cdot\frac{4\alpha}{\alpha^4+4}=\frac{2\alpha}{\alpha^4+4}$",
       r"$f(x)=\frac2\pi\int_0^\infty B(\alpha)\sin\alpha x\,d\alpha=\frac4\pi\int_0^\infty\frac{\alpha\sin\alpha x}{\alpha^4+4}\,d\alpha$"],
  check=_c)


def _c():
    N = 400
    v = mp.quad(lambda a: (mp.sin(a)/a)**2, mp.linspace(0, N, N + 1)) + 1/mp.mpf(2*N)
    assert abs(v - mp.pi/2) < 1e-4
P(id="F3-52", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"삼각형 함수 $f(x)=1-|x|\ (|x|<1)$, $0\ (|x|>1)$ 의 푸리에 적분 표현에서 얻은 $\displaystyle\int_0^\infty\frac{1-\cos\alpha}{\alpha^2}\,d\alpha=\frac\pi2$ 를 이용해 $\displaystyle\int_0^\infty\frac{\sin^2t}{t^2}\,dt$ 를 구하시오.",
  hint=r"$1-\cos\alpha=2\sin^2\frac\alpha2$ 로 바꾸고 $\alpha=2t$ 로 치환해요.",
  ans=r"$\dfrac\pi2$",
  sol=[r"$\alpha=2t$, $d\alpha=2\,dt$: $\frac{1-\cos2t}{4t^2}\cdot2\,dt=\frac{2\sin^2t}{4t^2}\cdot2\,dt=\frac{\sin^2t}{t^2}\,dt$",
       r"$\int_0^\infty\frac{\sin^2t}{t^2}\,dt=\int_0^\infty\frac{1-\cos\alpha}{\alpha^2}\,d\alpha=\frac\pi2$"],
  check=_c)


def _c():
    v = 1/mp.pi*mp.quad(lambda a: 1/(1 + a*a), [0, mp.inf])
    assert abs(v - 0.5) < 1e-12        # x = 0 에서의 적분값은 1/2 (f(0+) = 1 이 아님)
P(id="F3-53", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 수렴 정리 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f(x)=\begin{cases}0,&x<0\\e^{-x},&x\ge0\end{cases}$ 의 푸리에 적분 $\dfrac1\pi\displaystyle\int_0^\infty\frac{\cos\alpha x+\alpha\sin\alpha x}{1+\alpha^2}\,d\alpha$ 는 $x=0$ 에서 $f(0)=1$ 로 수렴한다.",
  hint=r"$x=0$ 은 불연속점이에요. 직접 $x=0$ 을 넣어 $\frac1\pi\int_0^\infty\frac{d\alpha}{1+\alpha^2}$ 를 계산해 봐도 돼요.",
  ans=r"거짓 (F) — $\dfrac12$ 로 수렴해요.",
  sol=[r"불연속점에서는 $\frac{f(0+)+f(0-)}{2}=\frac{1+0}{2}=\frac12$ 로 수렴",
       r"직접 계산: $\frac1\pi\int_0^\infty\frac{d\alpha}{1+\alpha^2}=\frac1\pi\cdot\frac\pi2=\frac12$"],
  check=_c)


def _c():
    assert EQ(2*integrate(x*sin(A*x), (x, 0, 1)), 2*(sin(A) - A*cos(A))/A**2)
    N = 400
    s2 = mp.quad(lambda a: (mp.sin(a)/a)**2, mp.linspace(0, N, N + 1)) + 1/mp.mpf(2*N)
    v = s2 - _sinc(2)/2               # (sinα − α cosα) sinα / α² = sin²α/α² − sin2α/(2α)
    assert abs(v - mp.pi/4) < 1e-4
P(id="F3-54", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}x,&|x|<1\\0,&|x|>1\end{cases}$ 의 푸리에 적분 표현을 구하고, $x=1$ 에서의 수렴값을 이용해 $\displaystyle\int_0^\infty\frac{(\sin\alpha-\alpha\cos\alpha)\sin\alpha}{\alpha^2}\,d\alpha$ 를 구하시오.",
  hint=r"기함수라 $A(\alpha)=0$, $B(\alpha)=2\int_0^1x\sin\alpha x\,dx$. $x=1$ 은 불연속점이라 $\frac{1+0}{2}$ 로 수렴해요.",
  ans=r"$f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{\sin\alpha-\alpha\cos\alpha}{\alpha^2}\sin\alpha x\,d\alpha$, 적분값 $\dfrac\pi4$",
  sol=[r"$B(\alpha)=2\int_0^1x\sin\alpha x\,dx=\frac{2(\sin\alpha-\alpha\cos\alpha)}{\alpha^2}$",
       r"$f(x)=\frac1\pi\int_0^\infty B(\alpha)\sin\alpha x\,d\alpha$",
       r"$x=1$: $\frac12=\frac2\pi\int_0^\infty\frac{(\sin\alpha-\alpha\cos\alpha)\sin\alpha}{\alpha^2}\,d\alpha$ → $\frac\pi4$"],
  check=_c)


def _c():
    xx = symbols('xx', real=True)
    assert EQ(integrate(exp(-t)*cos(t*xx), (t, 0, oo), conds='none'), 1/(1 + xx**2))
    a0 = mp.mpf('1.5')
    v = 2*mp.quadosc(lambda u: mp.cos(a0*u)/(1 + u*u), [0, mp.inf], omega=a0)
    assert abs(v - mp.pi*mp.e**(-a0)) < 1e-9
P(id="F3-55", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\dfrac{1}{1+x^2}$ 에 대하여 $A(\alpha)=\displaystyle\int_{-\infty}^\infty\frac{\cos\alpha x}{1+x^2}\,dx=\pi e^{-\alpha}\ (\alpha>0)$ 임이 알려져 있다. 이를 이용해 $f$ 의 푸리에 적분 표현을 쓰고, 그 적분을 직접 계산해 $f(x)$ 가 다시 나옴을 확인하시오.",
  hint=r"우함수라 $B=0$, $f(x)=\frac1\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha$. $\int_0^\infty e^{-\alpha}\cos\alpha x\,d\alpha=\frac{1}{1+x^2}$.",
  ans=r"$\dfrac{1}{1+x^2}=\displaystyle\int_0^\infty e^{-\alpha}\cos\alpha x\,d\alpha$",
  sol=[r"$f(x)=\frac1\pi\int_0^\infty\pi e^{-\alpha}\cos\alpha x\,d\alpha=\int_0^\infty e^{-\alpha}\cos\alpha x\,d\alpha$",
       r"$\int_0^\infty e^{-\alpha}\cos\alpha x\,d\alpha=\frac{a}{a^2+x^2}\Big|_{a=1}=\frac{1}{1+x^2}$ — 처음의 $f(x)$ 와 같아요.",
       r"$e^{-|x|}\leftrightarrow\frac{1}{1+\alpha^2}$ 쌍에서 $x$ 와 $\alpha$ 의 역할을 바꾼 것이에요."],
  check=_c)


def _c():
    assert EQ(2*integrate(cos(A*x), (x, 1, 2)), 2*(sin(2*A) - sin(A))/A)
    v = (_sinc(3.5) + _sinc(0.5) - _sinc(2.5) + _sinc(0.5))/2
    assert abs(v - mp.pi/2) < 1e-8
P(id="F3-56", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&1<|x|<2\\0,&\text{그 밖}\end{cases}$ 의 푸리에 적분 표현을 구하고, 이를 이용해 $\displaystyle\int_0^\infty\frac{(\sin2\alpha-\sin\alpha)\cos\frac{3\alpha}{2}}{\alpha}\,d\alpha$ 를 구하시오.",
  hint=r"우함수: $A(\alpha)=2\int_1^2\cos\alpha x\,dx$. $x=\frac32$ 는 $f=1$ 인 연속점이에요.",
  ans=r"$f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{\sin2\alpha-\sin\alpha}{\alpha}\cos\alpha x\,d\alpha$, 적분값 $\dfrac\pi2$",
  sol=[r"$A(\alpha)=2\left[\frac{\sin\alpha x}{\alpha}\right]_1^2=\frac{2(\sin2\alpha-\sin\alpha)}{\alpha}$, $B=0$",
       r"$f(x)=\frac1\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha$",
       r"$x=\frac32$: $1=\frac2\pi\int_0^\infty\frac{(\sin2\alpha-\sin\alpha)\cos\frac{3\alpha}2}{\alpha}\,d\alpha$ → $\frac\pi2$"],
  check=_c)


# ───────── 15.4 푸리에 변환 ─────────
def _c():
    f = exp(-2*x)
    lhs = integrate(diff(f, x)*cos(A*x), (x, 0, oo), conds='none')
    rhs = A*integrate(f*sin(A*x), (x, 0, oo), conds='none') - f.subs(x, 0)
    assert EQ(lhs, rhs) and EQ(lhs, -4/(4 + A**2))
P(id="F3-57", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연산 성질 · 새 문제",
  q=r"$f(x)\to0\ (x\to\infty)$ 일 때 $\mathcal F_c\{f'(x)\}=\alpha\,\mathcal F_s\{f(x)\}-f(0)$ 임을 부분적분으로 보이고, $f(x)=e^{-2x}$ 로 양변을 각각 계산해 확인하시오.",
  hint=r"$\int_0^\infty f'(x)\cos\alpha x\,dx$ 에서 $u=\cos\alpha x$, $dv=f'(x)\,dx$.",
  ans=r"$\mathcal F_c\{f'\}=\big[f(x)\cos\alpha x\big]_0^\infty+\alpha\displaystyle\int_0^\infty f(x)\sin\alpha x\,dx=\alpha\mathcal F_s\{f\}-f(0)$; $\ f=e^{-2x}$ 일 때 양변 모두 $-\dfrac{4}{4+\alpha^2}$",
  sol=[r"부분적분: $\int_0^\infty f'\cos\alpha x\,dx=\big[f\cos\alpha x\big]_0^\infty+\alpha\int_0^\infty f\sin\alpha x\,dx=-f(0)+\alpha\mathcal F_s\{f\}$",
       r"좌변: $\mathcal F_c\{-2e^{-2x}\}=-2\cdot\frac{2}{4+\alpha^2}=-\frac{4}{4+\alpha^2}$",
       r"우변: $\alpha\cdot\frac{\alpha}{4+\alpha^2}-1=\frac{\alpha^2-4-\alpha^2}{4+\alpha^2}=-\frac{4}{4+\alpha^2}$ — 좌변과 같아요."],
  check=_c)


def _c():
    f = exp(-3*x)
    lhs = integrate(diff(f, x)*sin(A*x), (x, 0, oo), conds='none')
    rhs = -A*integrate(f*cos(A*x), (x, 0, oo), conds='none')
    assert EQ(lhs, rhs) and EQ(lhs, -3*A/(9 + A**2))
P(id="F3-58", ch=15, sec="15.4", type="15-ftrans",
  src=r"수업 15.4 연산 성질 · 새 문제",
  q=r"$f(x)\to0\ (x\to\infty)$ 일 때 $\mathcal F_s\{f'(x)\}=-\alpha\,\mathcal F_c\{f(x)\}$ 임을 부분적분으로 보이고, $f(x)=e^{-3x}$ 로 양변을 각각 계산해 확인하시오.",
  hint=r"$\int_0^\infty f'(x)\sin\alpha x\,dx$ 에서 $u=\sin\alpha x$, $dv=f'(x)\,dx$. 경계항은 $x=0$ 에서 $\sin0=0$ 이라 사라져요.",
  ans=r"$\mathcal F_s\{f'\}=\big[f(x)\sin\alpha x\big]_0^\infty-\alpha\displaystyle\int_0^\infty f(x)\cos\alpha x\,dx=-\alpha\mathcal F_c\{f\}$; $\ f=e^{-3x}$ 일 때 양변 모두 $-\dfrac{3\alpha}{9+\alpha^2}$",
  sol=[r"부분적분: $\int_0^\infty f'\sin\alpha x\,dx=\big[f\sin\alpha x\big]_0^\infty-\alpha\int_0^\infty f\cos\alpha x\,dx=0-\alpha\mathcal F_c\{f\}$",
       r"좌변: $\mathcal F_s\{-3e^{-3x}\}=-3\cdot\frac{\alpha}{9+\alpha^2}$",
       r"우변: $-\alpha\cdot\frac{3}{9+\alpha^2}=-\frac{3\alpha}{9+\alpha^2}$ — 좌변과 같아요. (코사인 쪽은 $\mathcal F_c\{f'\}=\alpha\mathcal F_s\{f\}-f(0)$ 로 $f(0)$ 이 남아요.)"],
  check=_c)


def _c():
    assert EQ(integrate(x*exp(-x)*cos(A*x), (x, 0, oo), conds='none'), (1 - A**2)/(1 + A**2)**2)
    assert integrate((1 - t**2)/(1 + t**2)**2, (t, 0, oo)) == 0
P(id="F3-59", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연습문제 유형 · 새 문제",
  q=r"$f(x)=xe^{-x}\ (x>0)$ 의 푸리에 코사인 변환을 구하고, 코사인 역변환 식에 $x=0$ 을 대입해 $\displaystyle\int_0^\infty\frac{1-\alpha^2}{(1+\alpha^2)^2}\,d\alpha$ 의 값을 구하시오.",
  hint=r"$\int_0^\infty xe^{-(1-i\alpha)x}dx=\frac{1}{(1-i\alpha)^2}$ 의 실수부. 역변환: $f(x)=\frac2\pi\int_0^\infty F(\alpha)\cos\alpha x\,d\alpha$, $f(0)=0$.",
  ans=r"$\mathcal F_c\{xe^{-x}\}=\dfrac{1-\alpha^2}{(1+\alpha^2)^2}$, 적분값 $0$",
  sol=[r"$\frac{1}{(1-i\alpha)^2}=\frac{(1+i\alpha)^2}{(1+\alpha^2)^2}$ 의 실수부: $\frac{1-\alpha^2}{(1+\alpha^2)^2}$",
       r"우함수 확장 $|x|e^{-|x|}$ 는 $x=0$ 에서 연속 → $0=f(0)=\frac2\pi\int_0^\infty\frac{1-\alpha^2}{(1+\alpha^2)^2}\,d\alpha$",
       r"적분값은 $0$ (직접: $\left[\frac{\alpha}{1+\alpha^2}\right]_0^\infty=0$)"],
  check=_c)


def _c():
    xx = symbols('xx', real=True)
    val = 1/(2*pi)*2*integrate(exp(-t)*cos(t*xx), (t, 0, oo), conds='none')
    assert EQ(val, 1/(pi*(1 + xx**2)))
P(id="F3-60", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연습문제 유형 · 새 문제",
  q=r"$F(\alpha)=e^{-|\alpha|}$ 의 푸리에 역변환 $f(x)=\dfrac{1}{2\pi}\displaystyle\int_{-\infty}^\infty F(\alpha)e^{-i\alpha x}\,d\alpha$ 를 구하시오.",
  hint=r"$F$ 가 우함수라 $e^{-i\alpha x}$ 의 사인 부분은 사라져요: $\frac{1}{2\pi}\cdot2\int_0^\infty e^{-\alpha}\cos\alpha x\,d\alpha$.",
  ans=r"$f(x)=\dfrac{1}{\pi(1+x^2)}$",
  sol=[r"$f(x)=\frac{1}{2\pi}\cdot2\int_0^\infty e^{-\alpha}\cos\alpha x\,d\alpha$",
       r"$\int_0^\infty e^{-\alpha}\cos\alpha x\,d\alpha=\frac{1}{1+x^2}$ → $f(x)=\frac{1}{\pi(1+x^2)}$"],
  check=_c)


def _c():
    a0 = mp.mpf('1.5')
    v = mp.quadosc(lambda u: u*mp.sin(a0*u)/(1 + u*u), [0, mp.inf], omega=a0)
    assert abs(v - mp.pi/2*mp.e**(-a0)) < 1e-8
P(id="F3-61", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연습문제 유형 · 새 문제",
  q=r"$\mathcal F_s\{e^{-x}\}=\dfrac{\alpha}{1+\alpha^2}$ 과 사인 역변환 식을 이용해 $\mathcal F_s\left\{\dfrac{x}{1+x^2}\right\}$ 를 구하시오. ($\alpha>0$)",
  hint=r"역변환 $e^{-x}=\frac2\pi\int_0^\infty\frac{\alpha\sin\alpha x}{1+\alpha^2}\,d\alpha$ 에서 문자 $x$ 와 $\alpha$ 를 서로 바꿔 읽어요.",
  ans=r"$\mathcal F_s\left\{\dfrac{x}{1+x^2}\right\}=\dfrac\pi2e^{-\alpha}$",
  sol=[r"역변환: $\frac2\pi\int_0^\infty\frac{\alpha\sin\alpha x}{1+\alpha^2}\,d\alpha=e^{-x}\ (x>0)$",
       r"$x\leftrightarrow\alpha$ 를 바꾸면 $\int_0^\infty\frac{x\sin\alpha x}{1+x^2}\,dx=\frac\pi2e^{-\alpha}$",
       r"좌변이 곧 $\mathcal F_s\left\{\frac{x}{1+x^2}\right\}$ 이에요."],
  check=_c)


def _c():
    a0 = mp.mpf('0.9')
    Fe = mp.quad(lambda u: mp.exp(-abs(u))*mp.expj(a0*u), [-mp.inf, 0, mp.inf])
    Fo = mp.quad(lambda u: u*mp.exp(-abs(u))*mp.expj(a0*u), [-mp.inf, 0, mp.inf])
    Fc = mp.quad(lambda u: mp.exp(-u)*mp.cos(a0*u), [0, mp.inf])
    Fs = mp.quad(lambda u: u*mp.exp(-u)*mp.sin(a0*u), [0, mp.inf])
    assert abs(Fe - 2*Fc) < 1e-10 and abs(Fe.imag) < 1e-10
    assert abs(Fo - 2j*Fs) < 1e-10 and abs(Fo.real) < 1e-10
P(id="F3-62", ch=15, sec="15.4", type="15-ftrans",
  src=r"수업 15.4 정의 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>교재 정의 $\mathcal F\{f\}=\int_{-\infty}^\infty f(x)e^{i\alpha x}dx$ 에서, 실함수 $f$ 가 우함수이면 $\mathcal F\{f\}=2\mathcal F_c\{f\}$ 로 실수값이고, 기함수이면 $\mathcal F\{f\}=2i\,\mathcal F_s\{f\}$ 로 순허수값이다.",
  hint=r"$e^{i\alpha x}=\cos\alpha x+i\sin\alpha x$ 로 나눠요. (우함수)×(기함수) 를 대칭 구간에서 적분하면 $0$ 이에요.",
  ans=r"참 (T)",
  sol=[r"$\mathcal F\{f\}=\int_{-\infty}^\infty f\cos\alpha x\,dx+i\int_{-\infty}^\infty f\sin\alpha x\,dx$",
       r"우함수: 둘째 적분이 $0$, 첫째는 $2\int_0^\infty f\cos\alpha x\,dx=2\mathcal F_c\{f\}$ (실수)",
       r"기함수: 첫째 적분이 $0$, 둘째는 $2i\int_0^\infty f\sin\alpha x\,dx=2i\mathcal F_s\{f\}$ (순허수). 예: $\mathcal F\{e^{-|x|}\}=\frac{2}{1+\alpha^2}$, $\ \mathcal F\{xe^{-|x|}\}=\frac{4i\alpha}{(1+\alpha^2)^2}$"],
  check=_c)


def _c():
    for a0 in (R(1, 2), 2, R(5, 2)):
        assert EQ(integrate(sin(x)*sin(a0*x), (x, -pi, pi)), 2*sin(a0*pi)/(1 - a0**2))
        assert integrate(sin(x)*cos(a0*x), (x, -pi, pi)) == 0
P(id="F3-63", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연습문제 유형 · 새 문제",
  q=r"교재 정의 $\mathcal F\{f\}=\int_{-\infty}^\infty f(x)e^{i\alpha x}dx$ 로 $f(x)=\begin{cases}\sin x,&|x|<\pi\\0,&|x|>\pi\end{cases}$ 의 푸리에 변환을 구하시오.",
  hint=r"기함수라 $\cos\alpha x$ 부분은 $0$. $\mathcal F\{f\}=2i\int_0^\pi\sin x\sin\alpha x\,dx$, 곱을 합으로 바꿔 적분해요.",
  ans=r"$\mathcal F\{f\}=\dfrac{2i\sin\alpha\pi}{1-\alpha^2}$",
  sol=[r"$\mathcal F\{f\}=i\int_{-\pi}^{\pi}\sin x\sin\alpha x\,dx=2i\int_0^\pi\sin x\sin\alpha x\,dx$",
       r"$\int_0^\pi\sin x\sin\alpha x\,dx=\frac12\left[\frac{\sin(1-\alpha)\pi}{1-\alpha}-\frac{\sin(1+\alpha)\pi}{1+\alpha}\right]=\frac{\sin\alpha\pi}{1-\alpha^2}$",
       r"$\mathcal F\{f\}=\frac{2i\sin\alpha\pi}{1-\alpha^2}$ ($\alpha=\pm1$ 에서는 극한값 $\pm\pi i$)"],
  check=_c)
