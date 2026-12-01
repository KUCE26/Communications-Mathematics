"""기말 3단계 · 응용 추가분 — Ch.12 직교함수와 푸리에 급수: F3-31 ~ F3-48"""
from lib import *  # noqa: F401,F403

p = symbols('p', positive=True)


# ───────── 12.1 직교함수 ─────────
def _c():
    assert integrate(1*x, (x, -pi, pi)) == 0
    assert integrate(1*x, (x, 0, pi)) == pi**2/2
P(id="F3-31", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 개념 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>두 함수가 구간 $[-\pi,\pi]$ 에서 직교하면 구간 $[0,\pi]$ 에서도 직교한다.",
  hint=r"직교는 구간이 정해져야 의미가 있어요. $f_1=1$, $f_2=x$ 로 두 구간의 내적을 각각 계산해 봐요.",
  ans=r"거짓 (F)",
  sol=[r"반례: $f_1=1$, $f_2=x$. $[-\pi,\pi]$ 에서는 $\int_{-\pi}^{\pi}x\,dx=0$ 이라 직교",
       r"$[0,\pi]$ 에서는 $\int_0^\pi x\,dx=\frac{\pi^2}{2}\ne0$ 이라 직교하지 않아요."],
  check=_c)


def _c():
    assert integrate(sin(2*pi*x/p)*sin(3*pi*x/p), (x, 0, p)) == 0
    assert integrate(sin(pi*x/p)*sin(4*pi*x/p), (x, 0, p)) == 0
    assert EQ(integrate(sin(nn*pi*x/p)**2, (x, 0, p)), p/2)
P(id="F3-32", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 연습문제 유형 · 새 문제",
  q=r"$m\ne n$ 인 양의 정수에 대하여 $\displaystyle\int_0^p\sin\frac{m\pi x}{p}\sin\frac{n\pi x}{p}\,dx=0$ 임을 보이고, $m=n$ 일 때의 값을 구하시오.",
  hint=r"곱을 합으로: $\sin a\sin b=\frac12[\cos(a-b)-\cos(a+b)]$. $m\pm n$ 이 $0$ 이 아닌 정수이면 $\sin(m\pm n)\pi=0$.",
  ans=r"$m\ne n$: $0$,  $m=n$: $\dfrac p2$",
  sol=[r"$\int_0^p\frac12\left[\cos\frac{(m-n)\pi x}{p}-\cos\frac{(m+n)\pi x}{p}\right]dx=\frac{p}{2\pi}\left[\frac{\sin(m-n)\pi}{m-n}-\frac{\sin(m+n)\pi}{m+n}\right]=0$",
       r"$m=n$: $\int_0^p\frac{1-\cos\frac{2n\pi x}{p}}{2}\,dx=\frac p2$ → $\left\{\sin\frac{n\pi x}{p}\right\}$ 는 $[0,p]$ 에서 직교집합, 노름 $\sqrt{p/2}$"],
  check=_c)


def _c():
    c1, c2 = symbols('c1 c2')
    g = x**2 + c1*x + c2
    sol = solve([integrate(g, (x, -1, 1)), integrate(g*x, (x, -1, 1))], [c1, c2])
    assert sol == {c1: 0, c2: -R(1, 3)}
P(id="F3-33", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 연습문제 유형 · 새 문제",
  q=r"$f_3(x)=x^2+c_1x+c_2$ 가 구간 $[-1,1]$ 에서 $f_1(x)=1$, $f_2(x)=x$ 와 모두 직교하도록 상수 $c_1,\ c_2$ 를 정하시오.",
  hint=r"$(f_3,1)=0$, $(f_3,x)=0$ 두 식을 세워요. 기함수 항은 적분하면 사라져요.",
  ans=r"$c_1=0$, $\ c_2=-\dfrac13$ $\ \left(f_3=x^2-\dfrac13\right)$",
  sol=[r"$(f_3,1)=\int_{-1}^1(x^2+c_2)\,dx=\frac23+2c_2=0$ → $c_2=-\frac13$",
       r"$(f_3,x)=\int_{-1}^1c_1x^2\,dx=\frac{2c_1}{3}=0$ → $c_1=0$"],
  check=_c)


def _c():
    assert integrate(x**2, (x, 0, pi))/pi == pi**2/3
    assert EQ(integrate(x**2*cos(nn*x), (x, 0, pi))/(pi/2), 4*(-1)**nn/nn**2)
P(id="F3-34", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 연습문제 유형 · 새 문제",
  q=r"직교집합 $\{1,\cos x,\cos2x,\dots\}$ (구간 $[0,\pi]$) 로 $f(x)=x^2$ 을 $f(x)=c_0+\sum_{n=1}^\infty c_n\cos nx$ 로 전개할 때 일반화된 푸리에 계수 $c_0$ 과 $c_n$ 을 구하시오.",
  hint=r"$c_n=\dfrac{(f,\phi_n)}{\|\phi_n\|^2}$. $\|1\|^2=\pi$, $\|\cos nx\|^2=\frac\pi2$.",
  ans=r"$c_0=\dfrac{\pi^2}{3}$, $\ c_n=\dfrac{4(-1)^n}{n^2}$",
  sol=[r"$c_0=\frac1\pi\int_0^\pi x^2\,dx=\frac{\pi^2}{3}$",
       r"$\int_0^\pi x^2\cos nx\,dx=\left[\frac{2x\cos nx}{n^2}\right]_0^\pi=\frac{2\pi(-1)^n}{n^2}$ → $c_n=\frac{2\pi(-1)^n/n^2}{\pi/2}=\frac{4(-1)^n}{n^2}$",
       r"(이것이 곧 $x^2$ 의 푸리에 코사인 급수: $c_0=\frac{a_0}{2}$, $c_n=a_n$)"],
  check=_c)


def _c():
    ph = lambda j: sqrt(2/pi)*sin(j*x)
    assert integrate(ph(1)**2, (x, 0, pi)) == 1 and integrate(ph(1)*ph(2), (x, 0, pi)) == 0
    assert sqrt(integrate((3*ph(1) - 4*ph(2))**2, (x, 0, pi))) == 5
P(id="F3-35", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 개념 · 새 문제",
  q=r"$\{\phi_1,\phi_2\}$ 가 구간 $[a,b]$ 에서 정규직교집합일 때 $f=3\phi_1-4\phi_2$ 의 노름 $\|f\|$ 를 구하시오.",
  hint=r"$\|f\|^2=(f,f)$ 를 전개해요. $(\phi_i,\phi_j)$ 는 $i=j$ 이면 $1$, 아니면 $0$.",
  ans=r"$\|f\|=5$",
  sol=[r"$\|f\|^2=9(\phi_1,\phi_1)-24(\phi_1,\phi_2)+16(\phi_2,\phi_2)=9+16=25$",
       r"$\|f\|=5$ (정규직교 전개에서는 $\|f\|^2=\sum c_n^2$, 피타고라스 정리와 같은 꼴)"],
  check=_c)


# ───────── 12.2 푸리에 급수 ─────────
def _c():
    assert 1/pi*integrate(x**2, (x, 0, pi)) == pi**2/3
    assert EQ(1/pi*integrate(x**2*cos(nn*x), (x, 0, pi)), 2*(-1)**nn/nn**2)
    assert EQ(1/pi*integrate(x**2*sin(nn*x), (x, 0, pi)), pi*(-1)**(nn + 1)/nn + 2*((-1)**nn - 1)/(pi*nn**3))
P(id="F3-36", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}0,&-\pi<x<0\\x^2,&0\le x<\pi\end{cases}$ 의 푸리에 계수 $a_0,\ a_n,\ b_n$ 을 구하시오.",
  hint=r"$\frac1\pi\int_0^\pi x^2\cos nx\,dx$, $\frac1\pi\int_0^\pi x^2\sin nx\,dx$ 를 부분적분 두 번(표 적분)으로 계산해요.",
  ans=r"$a_0=\dfrac{\pi^2}{3}$, $\ a_n=\dfrac{2(-1)^n}{n^2}$, $\ b_n=\dfrac{\pi(-1)^{n+1}}{n}+\dfrac{2\left((-1)^n-1\right)}{\pi n^3}$",
  sol=[r"$a_0=\frac1\pi\int_0^\pi x^2\,dx=\frac{\pi^2}{3}$",
       r"$a_n=\frac1\pi\left[\frac{x^2\sin nx}{n}+\frac{2x\cos nx}{n^2}-\frac{2\sin nx}{n^3}\right]_0^\pi=\frac{2(-1)^n}{n^2}$",
       r"$b_n=\frac1\pi\left[-\frac{x^2\cos nx}{n}+\frac{2x\sin nx}{n^2}+\frac{2\cos nx}{n^3}\right]_0^\pi=\frac{\pi(-1)^{n+1}}{n}+\frac{2((-1)^n-1)}{\pi n^3}$"],
  check=_c)


def _c():
    a = lambda j: 1/pi*integrate(sin(x)*cos(j*x), (x, 0, pi))
    b = lambda j: 1/pi*integrate(sin(x)*sin(j*x), (x, 0, pi))
    assert a(0) == 2/pi and a(1) == 0 and a(2) == -2/(3*pi) and a(3) == 0 and a(4) == -2/(15*pi)
    assert b(1) == R(1, 2) and b(2) == 0 and b(3) == 0
P(id="F3-37", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 유형 (반파 정류) · 새 문제",
  q=r"$f(x)=\begin{cases}0,&-\pi<x<0\\\sin x,&0\le x<\pi\end{cases}$ 의 푸리에 급수를 구하시오.",
  hint=r"$n=1$ 은 따로 계산해요. $\sin x\cos nx=\frac12[\sin(1+n)x+\sin(1-n)x]$, $\sin x\sin nx=\frac12[\cos(1-n)x-\cos(1+n)x]$.",
  ans=r"$f(x)\sim\dfrac1\pi+\dfrac12\sin x-\dfrac2\pi\sum_{k=1}^\infty\dfrac{\cos2kx}{4k^2-1}$",
  sol=[r"$a_0=\frac1\pi\int_0^\pi\sin x\,dx=\frac2\pi$ → 상수항 $\frac1\pi$",
       r"$a_1=0$, $\ n\ge2$: $a_n=\frac{1+(-1)^n}{\pi(1-n^2)}$ → 짝수 $n=2k$ 에서만 $-\frac{2}{\pi(4k^2-1)}$",
       r"$b_1=\frac1\pi\int_0^\pi\sin^2x\,dx=\frac12$, $\ n\ge2$: $b_n=0$"],
  check=_c)


def _c():
    assert 2/pi*integrate(cos(x/2), (x, 0, pi)) == 4/pi
    for j in (1, 2, 3):
        assert EQ(2/pi*integrate(cos(x/2)*cos(j*x), (x, 0, pi)), 4*(-1)**(j + 1)/(pi*(4*j**2 - 1)))
    assert abs(mp.nsum(lambda kk: 1/(4*kk**2 - 1), [1, mp.inf]) - 0.5) < 1e-12
P(id="F3-38", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 유형 · 새 문제",
  q=r"$f(x)=\cos\dfrac x2\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하고, $x=\pi$ 를 대입해 $\displaystyle\sum_{n=1}^\infty\frac{1}{4n^2-1}$ 을 구하시오.",
  hint=r"우함수. $\cos\frac x2\cos nx=\frac12\left[\cos\left(n+\frac12\right)x+\cos\left(n-\frac12\right)x\right]$, $\ \sin\left(n\pm\frac12\right)\pi=\pm(-1)^n$.",
  ans=r"$\cos\dfrac x2\sim\dfrac2\pi+\dfrac4\pi\sum_{n=1}^\infty\dfrac{(-1)^{n+1}}{4n^2-1}\cos nx$, $\ \sum_{n=1}^\infty\dfrac{1}{4n^2-1}=\dfrac12$",
  sol=[r"$a_0=\frac2\pi\int_0^\pi\cos\frac x2\,dx=\frac4\pi$ → 상수항 $\frac2\pi$",
       r"$a_n=\frac1\pi\left[\frac{(-1)^n}{n+\frac12}-\frac{(-1)^n}{n-\frac12}\right]=\frac{4(-1)^{n+1}}{\pi(4n^2-1)}$",
       r"$x=\pi$ (주기 확장이 연속): $0=\frac2\pi+\frac4\pi\sum\frac{(-1)^{n+1}(-1)^n}{4n^2-1}=\frac2\pi-\frac4\pi\sum\frac{1}{4n^2-1}$ → 합 $\frac12$"],
  check=_c)


def _c():
    assert (limit(x, x, pi, '-') + limit(x, x, -pi, '+'))/2 == 0
P(id="F3-39", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 수렴 정리 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f(x)=x\ (-\pi<x<\pi)$ 는 구간 안에서 연속이므로, 그 푸리에 급수는 $x=\pi$ 에서 $\pi$ 로 수렴한다.",
  hint=r"급수는 주기 $2\pi$ 로 확장한 함수를 나타내요. $x=\pi$ 에서 주기 확장의 좌극한과 우극한을 봐요.",
  ans=r"거짓 (F) — $0$ 으로 수렴해요.",
  sol=[r"주기 확장에서 $f(\pi-)=\pi$, $f(\pi+)=f(-\pi+)=-\pi$ → $x=\pi$ 는 불연속점",
       r"급수는 평균 $\frac{\pi+(-\pi)}{2}=0$ 으로 수렴 (실제로 $2\sum\frac{(-1)^{n+1}}{n}\sin n\pi=0$)"],
  check=_c)


def _c():
    assert integrate(1, (x, -1, 0)) + integrate(x, (x, 0, 1)) == R(3, 2)
    assert EQ(integrate(cos(nn*pi*x), (x, -1, 0)) + integrate(x*cos(nn*pi*x), (x, 0, 1)), ((-1)**nn - 1)/(nn**2*pi**2))
    assert EQ(integrate(sin(nn*pi*x), (x, -1, 0)) + integrate(x*sin(nn*pi*x), (x, 0, 1)), -1/(nn*pi))
P(id="F3-40", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&-1<x<0\\x,&0\le x<1\end{cases}$ 의 푸리에 급수를 구하시오. ($p=1$)",
  hint=r"두 구간으로 나눠 적분해요. $b_n$ 은 두 조각의 $(-1)^n$ 항이 서로 지워져요.",
  ans=r"$f(x)\sim\dfrac34+\sum_{n=1}^\infty\left[\dfrac{(-1)^n-1}{n^2\pi^2}\cos n\pi x-\dfrac{1}{n\pi}\sin n\pi x\right]$",
  sol=[r"$a_0=\int_{-1}^01\,dx+\int_0^1x\,dx=\frac32$ → 상수항 $\frac34$",
       r"$a_n=\int_{-1}^0\cos n\pi x\,dx+\int_0^1x\cos n\pi x\,dx=0+\frac{(-1)^n-1}{n^2\pi^2}$",
       r"$b_n=\frac{-1+(-1)^n}{n\pi}+\frac{(-1)^{n+1}}{n\pi}=-\frac{1}{n\pi}$"],
  check=_c)


def _c():
    a = lambda j: 2/pi*integrate(x*sin(x)*cos(j*x), (x, 0, pi))
    assert a(0) == 2 and a(1) == -R(1, 2)
    for j in (2, 3, 4):
        assert a(j) == R(2*(-1)**(j + 1), j**2 - 1)
P(id="F3-41", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 유형 · 새 문제",
  q=r"$f(x)=x\sin x\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하시오.",
  hint=r"우함수. $x\sin x\cos nx=\frac x2[\sin(n+1)x-\sin(n-1)x]$, $\ \int_0^\pi x\sin mx\,dx=\frac{\pi(-1)^{m+1}}{m}$. $n=1$ 은 따로 계산해요.",
  ans=r"$x\sin x\sim1-\dfrac12\cos x+2\sum_{n=2}^\infty\dfrac{(-1)^{n+1}}{n^2-1}\cos nx$",
  sol=[r"$a_0=\frac2\pi\int_0^\pi x\sin x\,dx=2$ → 상수항 $1$, $\ b_n=0$",
       r"$a_1=\frac1\pi\int_0^\pi x\sin2x\,dx=-\frac12$",
       r"$n\ge2$: $a_n=\frac1\pi\left[\frac{\pi(-1)^{n}}{n+1}-\frac{\pi(-1)^{n}}{n-1}\right]=\frac{2(-1)^{n+1}}{n^2-1}$"],
  check=_c)


def _c():
    per = lambda v: ((v + pi) % (2*pi)) - pi
    assert per(3*pi/2) == -pi/2 and (per(3*pi/2))**2 == pi**2/4
    assert per(5*pi) == -pi and pi**2 == (-pi)**2
P(id="F3-42", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 수렴 정리 · 새 문제",
  q=r"$f(x)=x^2\ (-\pi<x<\pi)$ 의 푸리에 급수가 (a) $x=\dfrac{3\pi}2$, (b) $x=5\pi$ 에서 수렴하는 값을 구하시오.",
  hint=r"급수는 주기 $2\pi$ 인 확장을 나타내요. 점을 $2\pi$ 씩 옮겨 $[-\pi,\pi]$ 안으로 가져와요. $x^2$ 의 주기 확장은 연속이에요.",
  ans=r"(a) $\dfrac{\pi^2}{4}$ $\quad$ (b) $\pi^2$",
  sol=[r"(a) $\frac{3\pi}2-2\pi=-\frac\pi2$ → $\left(-\frac\pi2\right)^2=\frac{\pi^2}{4}$",
       r"(b) $5\pi-4\pi=\pi$. 주기 확장에서 $f(\pi-)=f(-\pi+)=\pi^2$ 로 연속 → $\pi^2$"],
  check=_c)


# ───────── 12.3 푸리에 코사인·사인 급수 ─────────
def _c():
    assert EQ(2*integrate(exp(x), (x, 0, 1)), 2*(E - 1))
    assert EQ(2*integrate(exp(x)*cos(nn*pi*x), (x, 0, 1)), 2*(E*(-1)**nn - 1)/(1 + nn**2*pi**2))
P(id="F3-43", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=e^x\ (0<x<1)$ 을 푸리에 코사인 급수로 전개하시오.",
  hint=r"$\int e^x\cos bx\,dx=\frac{e^x(\cos bx+b\sin bx)}{1+b^2}$ 에 $b=n\pi$ 를 넣어요.",
  ans=r"$e^x\sim(e-1)+2\sum_{n=1}^\infty\dfrac{e(-1)^n-1}{1+n^2\pi^2}\cos n\pi x$",
  sol=[r"$a_0=2\int_0^1e^x\,dx=2(e-1)$ → 상수항 $e-1$",
       r"$a_n=2\left[\frac{e^x(\cos n\pi x+n\pi\sin n\pi x)}{1+n^2\pi^2}\right]_0^1=\frac{2(e(-1)^n-1)}{1+n^2\pi^2}$"],
  check=_c)


def _c():
    b = lambda j: 2/pi*(integrate(x*sin(j*x), (x, 0, pi/2)) + integrate((pi - x)*sin(j*x), (x, pi/2, pi)))
    for j in (1, 2, 3, 4, 5):
        assert EQ(b(j), 4*sin(j*pi/2)/(pi*j**2))
P(id="F3-44", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}x,&0<x<\frac\pi2\\\pi-x,&\frac\pi2\le x<\pi\end{cases}$ 를 푸리에 사인 급수로 전개하시오.",
  hint=r"두 구간으로 나눠 부분적분해요. 경계항은 서로 지워지고 $\frac{\sin(n\pi/2)}{n^2}$ 꼴만 두 번 남아요.",
  ans=r"$f(x)\sim\dfrac4\pi\sum_{n=1}^\infty\dfrac{\sin\frac{n\pi}{2}}{n^2}\sin nx=\dfrac4\pi\left(\sin x-\dfrac{\sin3x}{9}+\dfrac{\sin5x}{25}-\cdots\right)$",
  sol=[r"$\int_0^{\pi/2}x\sin nx\,dx=-\frac{\pi}{2n}\cos\frac{n\pi}{2}+\frac{1}{n^2}\sin\frac{n\pi}2$",
       r"$\int_{\pi/2}^\pi(\pi-x)\sin nx\,dx=\frac{\pi}{2n}\cos\frac{n\pi}2+\frac1{n^2}\sin\frac{n\pi}{2}$",
       r"$b_n=\frac2\pi\cdot\frac{2}{n^2}\sin\frac{n\pi}{2}=\frac{4}{\pi n^2}\sin\frac{n\pi}2$ (짝수 $n$ 은 $0$)"],
  check=_c)


def _c():
    for j in (1, 2, 3):
        assert EQ(4/pi*integrate(cos(x)*sin(2*j*x), (x, 0, pi/2)), R(8*j, 4*j**2 - 1)/pi)
P(id="F3-45", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\cos x\ \left(0<x<\dfrac\pi2\right)$ 를 푸리에 사인 급수로 전개하시오.",
  hint=r"$L=\frac\pi2$: $b_n=\frac4\pi\int_0^{\pi/2}\cos x\sin2nx\,dx$. $\sin2nx\cos x=\frac12[\sin(2n+1)x+\sin(2n-1)x]$.",
  ans=r"$\cos x\sim\dfrac8\pi\sum_{n=1}^\infty\dfrac{n}{4n^2-1}\sin2nx$",
  sol=[r"$b_n=\frac2\pi\left[-\frac{\cos(2n+1)x}{2n+1}-\frac{\cos(2n-1)x}{2n-1}\right]_0^{\pi/2}$",
       r"$\cos\frac{(2n\pm1)\pi}{2}=0$ 이라 위끝은 $0$ → $b_n=\frac2\pi\left(\frac{1}{2n+1}+\frac{1}{2n-1}\right)=\frac{8n}{\pi(4n^2-1)}$"],
  check=_c)


def _c():
    # 코사인 급수(우함수 확장 |x|)는 x=π 에서 연속 → π, 사인 급수(기함수 확장)는 sin nπ = 0 → 0
    assert limit(abs(x), x, pi) == pi
    assert all(sin(j*pi) == 0 for j in range(1, 10))
P(id="F3-46", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 개념 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f(x)=x\ (0<x<\pi)$ 의 코사인 급수와 사인 급수는 $0<x<\pi$ 에서는 같은 값 $x$ 로 수렴하지만, $x=\pi$ 에서는 서로 다른 값으로 수렴한다.",
  hint=r"코사인 급수는 우함수 확장 $|x|$, 사인 급수는 기함수 확장 $x$ 의 주기 확장을 나타내요. $x=\pi$ 에서 각각 연속인지 봐요.",
  ans=r"참 (T) — $x=\pi$ 에서 코사인 급수는 $\pi$, 사인 급수는 $0$",
  sol=[r"$0<x<\pi$ 에서는 $f$ 가 연속이라 두 급수 모두 $x$ 로 수렴",
       r"우함수 확장 $|x|$ 의 주기 확장은 $x=\pi$ 에서 연속 → 코사인 급수는 $\pi$",
       r"기함수 확장은 $x=\pi$ 에서 $\pi$ 와 $-\pi$ 로 끊김 → 사인 급수는 평균 $0$ (각 항 $\sin n\pi=0$)"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate(x**2*sin(nn*x), (x, 0, pi)), 2*pi*(-1)**(nn + 1)/nn + 4*((-1)**nn - 1)/(pi*nn**3))
P(id="F3-47", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=x^2\ (0<x<\pi)$ 을 푸리에 사인 급수로 전개할 때 계수 $b_n$ 을 구하고, $b_1$ 의 값을 쓰시오.",
  hint=r"$b_n=\frac2\pi\int_0^\pi x^2\sin nx\,dx$ 를 부분적분 두 번 해요.",
  ans=r"$b_n=\dfrac{2\pi(-1)^{n+1}}{n}+\dfrac{4\left((-1)^n-1\right)}{\pi n^3}$, $\ b_1=2\pi-\dfrac8\pi$",
  sol=[r"$\int_0^\pi x^2\sin nx\,dx=\left[-\frac{x^2\cos nx}{n}+\frac{2x\sin nx}{n^2}+\frac{2\cos nx}{n^3}\right]_0^\pi=\frac{\pi^2(-1)^{n+1}}{n}+\frac{2((-1)^n-1)}{n^3}$",
       r"$\frac2\pi$ 를 곱하면 $b_n=\frac{2\pi(-1)^{n+1}}{n}+\frac{4((-1)^n-1)}{\pi n^3}$, $\ n=1$: $2\pi-\frac8\pi$"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate(x*cos(nn*x), (x, 0, pi)), 2*((-1)**nn - 1)/(pi*nn**2))
    assert EQ(2/pi*integrate(x*sin(nn*x), (x, 0, pi)), 2*(-1)**(nn + 1)/nn)
    x0 = -1.2                       # −π<x<0 의 한 점에서 두 급수의 부분합
    cs = mp.pi/2 + mp.fsum(2*((-1)**j - 1)/(mp.pi*j*j)*mp.cos(j*x0) for j in range(1, 4001))
    assert abs(cs - abs(x0)) < 1e-3
    ss = mp.nsum(lambda j: 2*(-1)**(j + 1)/j*mp.sin(j*x0), [1, mp.inf])
    assert abs(ss - x0) < 1e-6
P(id="F3-48", ch=12, sec="12.3", type="12-half",
  src=r"숙제 12.3 #54 유형 · 새 문제",
  q=r"$f(x)=x\ (0<x<\pi)$ 의 코사인 급수 계수 $a_n$ 과 사인 급수 계수 $b_n$ 을 구하고, 구간 $-\pi<x<0$ 에서 두 급수가 각각 어떤 함수로 수렴하는지 쓰시오.",
  hint=r"코사인 급수는 $f$ 를 우함수로, 사인 급수는 기함수로 확장한 함수를 나타내요. $-\pi<x<0$ 에서 확장된 함수의 식을 써 봐요.",
  ans=r"$a_0=\pi$, $a_n=\dfrac{2((-1)^n-1)}{\pi n^2}$, $\ b_n=\dfrac{2(-1)^{n+1}}{n}$; $\ -\pi<x<0$ 에서 코사인 급수는 $-x\ (=|x|)$, 사인 급수는 $x$",
  sol=[r"$a_0=\frac2\pi\int_0^\pi x\,dx=\pi$, $\ a_n=\frac2\pi\int_0^\pi x\cos nx\,dx=\frac{2((-1)^n-1)}{\pi n^2}$",
       r"$b_n=\frac2\pi\int_0^\pi x\sin nx\,dx=\frac{2(-1)^{n+1}}{n}$",
       r"우함수 확장: $f(-x)=f(x)$ → $-\pi<x<0$ 에서 $f(x)=-x$.  기함수 확장: $f(-x)=-f(x)$ → $-\pi<x<0$ 에서 $f(x)=x$",
       r"같은 함수 $x$ 라도 $0<x<\pi$ 밖에서는 두 급수가 서로 다른 함수를 나타내요."],
  check=_c)
