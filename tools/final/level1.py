"""기말고사 문제 은행 1단계 · 기본 — 옛 final/bank.html·final/concepts.html 에서 옮긴 문제.

문제 문장과 풀이는 옮기기만 했고, 정답 검산에서 틀린 곳만 고쳤어요(PR 설명의 「고친 내용」 표).
"""
from lib import *  # noqa: F401,F403


def _c():
    for f in (x**2*sin(x), x**3*cos(2*x)):
        assert simplify(f.subs(x, -x) + f) == 0          # 기함수
        for m in range(0, 6):
            assert integrate(f*cos(m*x), (x, -pi, pi)) == 0   # a_m = 0
        assert integrate(f*sin(x), (x, -pi, pi)) != 0      # b_1 은 0 이 아님
P(id="F1-01", old="b12-1", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 · 옛 기말 문제 은행 b12-1",
  q=r"구간 $[-\pi, \pi]$ 에서 정의된 $f(x) = x^2 \sin x$ 와 $g(x) = x^3 \cos(2x)$ 의 푸리에 급수 계수 $a_n, b_n$ 에 대해 옳은 성질을 판별하시오.",
  hint=r"$f(-x)$ 를 계산해 우함수인지 기함수인지부터 판별해요. (우함수)×(기함수) = 기함수.",
  ans=r"$f,\ g$ 모두 기함수 → $a_n=0\ (n=0,1,2,\dots)$, $b_n$ 만 남아요.",
  sol=[r"$x^2$ (우함수) $\times$ $\sin x$ (기함수)이므로 $f(x)$ 는 <b>기함수</b> $\implies a_n = 0$ ($n=0,1,2,\dots$).",
       r"$x^3$ (기함수) $\times$ $\cos(2x)$ (우함수)이므로 $g(x)$ 는 <b>기함수</b> $\implies a_n = 0$ ($n=0,1,2,\dots$)."],
  check=_c)


def _c():
    ws = [mp.mpf(2)**(mp.mpf(1)/4) * mp.expj((mp.pi/6 + 2*kk*mp.pi)/4) for kk in range(4)]
    for w in ws:
        assert abs(w**4 - (mp.sqrt(3) + 1j)) < 1e-12
    assert min(abs(a - b) for i, a in enumerate(ws) for b in ws[i+1:]) > 0.5   # 서로 다른 네 근
P(id="F1-02", old="b17-1", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 · 옛 기말 문제 은행 b17-1 · 숫자 바꾼 문제",
  q=r"$z = \sqrt3+i$ 의 4제곱근을 극형식으로 모두 구하시오.",
  hint=r"$|\sqrt3+i|=2$, $\operatorname{Arg}(\sqrt3+i)=\frac\pi6$ 로 극형식을 만든 뒤 $k=0,1,2,3$ 을 대입해요.",
  ans=r"$w_k=2^{1/4}\left[\cos\frac{\pi/6+2k\pi}{4}+i\sin\frac{\pi/6+2k\pi}{4}\right]\ (k=0,1,2,3)$",
  sol=[r"$|\sqrt3+i| = 2$, $\text{Arg}(\sqrt3+i) = \frac{\pi}{6}$ 이므로 $w_k = 2^{1/4}\left[\cos\left(\frac{\pi/6 + 2k\pi}{4}\right) + i\sin\left(\frac{\pi/6 + 2k\pi}{4}\right)\right]$ ($k=0,1,2,3$).",
       r"편각은 $\frac{\pi}{24},\ \frac{13\pi}{24},\ \frac{25\pi}{24},\ \frac{37\pi}{24}$ 로 $\frac\pi2$ 씩 벌어져요."],
  check=_c)


def _c():
    assert abs(3j - 2) > 1 and abs(-3j - 2) > 1
    assert NEAR(contour(lambda w: (w**2 + 1)/(w**2 + 9), 2, 1), 0)
P(id="F1-03", old="b18-1", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 · 옛 기말 문제 은행 b18-1",
  q=r"단순닫힌경로 $C: |z-2| = 1$ (반시계 방향)에 대하여 $\oint_C \frac{z^2+1}{z^2+9}\,dz$ 를 구하시오.",
  hint=r"분모가 $0$ 이 되는 점 $z=\pm3i$ 가 원 $|z-2|=1$ 안에 있는지부터 확인해요.",
  ans=r"$0$",
  sol=[r"피적분함수의 특이점은 $z = \pm 3i$ 인데, $|3i - 2| = \sqrt{13} > 1$ 이므로 경로 $C$ 내부에 특이점이 없습니다. 코시-구르사 정리에 의해 적분값은 <b>$0$</b> 입니다."],
  check=_c)


# ════════════════════════════════════════════════════════════════════
# 1단계 추가 문제 (F1-04 ~ F1-30) — 교재(Zill) 각 절의 기본 공식을 그대로 쓰는 새 문제
# ════════════════════════════════════════════════════════════════════

def _c():
    assert integrate(x**5, (x, -3, 3)) == 0
    assert EQ(sqrt(integrate(x**2, (x, -3, 3))), 3*sqrt(2))
P(id="F1-04", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 기본 공식 · 새 문제",
  q=r"구간 $[-3,3]$ 에서 $f_1(x)=x$ 와 $f_2(x)=x^4$ 이 직교함을 보이고, 노름 $\|f_1\|$ 을 구하시오.",
  hint=r"내적 $(f_1,f_2)=\int_{-3}^{3}x\cdot x^4\,dx$ 는 기함수의 적분이에요. $\|f_1\|=\sqrt{\int_{-3}^3 x^2\,dx}$.",
  ans=r"$(f_1,f_2)=0$, $\ \|f_1\|=3\sqrt2$",
  sol=[r"$(f_1,f_2)=\int_{-3}^{3}x^5\,dx=0$ (기함수의 대칭 구간 적분)이므로 직교해요.",
       r"$\|f_1\|^2=\int_{-3}^{3}x^2\,dx=\frac{2\cdot27}{3}=18$ → $\|f_1\|=3\sqrt2$"],
  check=_c)


def _c():
    assert integrate(1, (x, 0, pi)) == pi
    assert EQ(integrate(cos(nn*x)**2, (x, 0, pi)), pi/2)
    assert integrate(cos(2*x)*cos(3*x), (x, 0, pi)) == 0 and integrate(cos(x), (x, 0, pi)) == 0
P(id="F1-05", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 기본 공식 · 새 문제",
  q=r"집합 $\{1,\ \cos x,\ \cos 2x,\ \dots\}$ 은 구간 $[0,\pi]$ 에서 직교집합이다. 노름 $\|1\|$ 과 $\|\cos nx\|\ (n\ge1)$ 을 구하시오.",
  hint=r"$\|f\|^2=\int_0^\pi f(x)^2\,dx$, $\ \cos^2nx=\frac{1+\cos2nx}{2}$ 예요.",
  ans=r"$\|1\|=\sqrt\pi$, $\ \|\cos nx\|=\sqrt{\dfrac\pi2}$",
  sol=[r"$\|1\|^2=\int_0^\pi1\,dx=\pi$ → $\|1\|=\sqrt\pi$",
       r"$\|\cos nx\|^2=\int_0^\pi\frac{1+\cos2nx}{2}\,dx=\frac\pi2$ → $\|\cos nx\|=\sqrt{\frac\pi2}$"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate(x*sin(nn*x), (x, 0, pi)), 2*(-1)**(nn + 1)/nn)
    assert integrate(x*cos(nn*x), (x, -pi, pi)) == 0
P(id="F1-06", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 기본 공식 · 새 문제",
  q=r"$f(x)=x\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하시오.",
  hint=r"기함수라 $a_0=a_n=0$ 이에요. $b_n=\frac{2}{\pi}\int_0^\pi x\sin nx\,dx$ 를 부분적분으로 구해요.",
  ans=r"$x\sim2\sum_{n=1}^\infty\dfrac{(-1)^{n+1}}{n}\sin nx$",
  sol=[r"$f$ 는 기함수 → $a_0=a_n=0$",
       r"$b_n=\frac2\pi\int_0^\pi x\sin nx\,dx=\frac2\pi\left[-\frac{x\cos nx}{n}\right]_0^\pi+\frac{2}{n\pi}\int_0^\pi\cos nx\,dx=\frac{2(-1)^{n+1}}{n}$"],
  check=_c)


def _c():
    assert integrate(1, (x, 0, 1)) == 1
    assert integrate(cos(nn*pi*x), (x, 0, 1)) == 0
    assert EQ(integrate(sin(nn*pi*x), (x, 0, 1)), (1 - (-1)**nn)/(nn*pi))
P(id="F1-07", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 기본 공식 · 새 문제",
  q=r"$f(x)=\begin{cases}0,&-1<x<0\\1,&0\le x<1\end{cases}$ 의 푸리에 급수를 구하시오. ($p=1$)",
  hint=r"$p=1$ 이라 $a_0=\int_{-1}^1f\,dx$, $a_n=\int_0^1\cos n\pi x\,dx$, $b_n=\int_0^1\sin n\pi x\,dx$ 예요.",
  ans=r"$f(x)\sim\dfrac12+\dfrac1\pi\sum_{n=1}^\infty\dfrac{1-(-1)^n}{n}\sin n\pi x$",
  sol=[r"$a_0=\int_0^1dx=1$ → 상수항 $\frac{a_0}{2}=\frac12$",
       r"$a_n=\int_0^1\cos n\pi x\,dx=\frac{\sin n\pi}{n\pi}=0$",
       r"$b_n=\int_0^1\sin n\pi x\,dx=\frac{1-\cos n\pi}{n\pi}=\frac{1-(-1)^n}{n\pi}$"],
  check=_c)


def _c():
    assert integrate(x, (x, 0, 2)) == 2
    assert EQ(integrate(x*cos(nn*pi*x/2), (x, 0, 2)), 4*((-1)**nn - 1)/(nn**2*pi**2))
P(id="F1-08", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 기본 공식 · 새 문제",
  q=r"$f(x)=x\ (0<x<2)$ 를 푸리에 코사인 급수로 전개하시오.",
  hint=r"우함수로 확장하고 $p=2$: $a_0=\frac22\int_0^2x\,dx$, $a_n=\frac22\int_0^2x\cos\frac{n\pi x}{2}\,dx$ 예요.",
  ans=r"$x\sim1+\dfrac{4}{\pi^2}\sum_{n=1}^\infty\dfrac{(-1)^n-1}{n^2}\cos\dfrac{n\pi x}{2}$",
  sol=[r"$a_0=\int_0^2x\,dx=2$ → 상수항 $\frac{a_0}2=1$",
       r"$a_n=\int_0^2x\cos\frac{n\pi x}2\,dx=\left[\frac{2x}{n\pi}\sin\frac{n\pi x}{2}\right]_0^2+\left[\frac{4}{n^2\pi^2}\cos\frac{n\pi x}{2}\right]_0^2=\frac{4((-1)^n-1)}{n^2\pi^2}$"],
  check=_c)


def _c():
    assert EQ(2*integrate(exp(-x)*cos(A*x), (x, 0, oo), conds='none'), 2/(1 + A**2))
    x0 = mp.mpf('0.5')
    v = 2/mp.pi*mp.quadosc(lambda a: mp.cos(a*x0)/(1 + a*a), [0, mp.inf], omega=x0)
    assert abs(v - mp.e**(-x0)) < 1e-9
P(id="F1-09", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 기본 공식 · 새 문제",
  q=r"$f(x)=e^{-|x|}$ 의 푸리에 적분 표현을 구하시오.",
  hint=r"우함수라 $B(\alpha)=0$ 이고 $A(\alpha)=\int_{-\infty}^\infty e^{-|x|}\cos\alpha x\,dx=2\int_0^\infty e^{-x}\cos\alpha x\,dx$ 예요.",
  ans=r"$e^{-|x|}=\dfrac2\pi\displaystyle\int_0^\infty\frac{\cos\alpha x}{1+\alpha^2}\,d\alpha$",
  sol=[r"$f$ 는 우함수 → $B(\alpha)=0$",
       r"$A(\alpha)=2\int_0^\infty e^{-x}\cos\alpha x\,dx=\frac{2}{1+\alpha^2}$",
       r"$f(x)=\frac1\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha=\frac2\pi\int_0^\infty\frac{\cos\alpha x}{1+\alpha^2}\,d\alpha$ ($f$ 가 연속이라 모든 $x$ 에서 등호)"],
  check=_c)


def _c():
    assert EQ(integrate(exp(-x)*cos(A*x), (x, 0, oo), conds='none'), 1/(1 + A**2))
    assert EQ(integrate(exp(-x)*sin(A*x), (x, 0, oo), conds='none'), A/(1 + A**2))
P(id="F1-10", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 기본 공식 · 새 문제",
  q=r"$f(x)=\begin{cases}0,&x<0\\e^{-x},&x>0\end{cases}$ 의 푸리에 적분 표현을 구하시오.",
  hint=r"$A(\alpha)=\int_0^\infty e^{-x}\cos\alpha x\,dx$, $\ B(\alpha)=\int_0^\infty e^{-x}\sin\alpha x\,dx$ 를 구해 $f(x)=\frac1\pi\int_0^\infty(A\cos\alpha x+B\sin\alpha x)\,d\alpha$ 에 넣어요.",
  ans=r"$f(x)=\dfrac1\pi\displaystyle\int_0^\infty\frac{\cos\alpha x+\alpha\sin\alpha x}{1+\alpha^2}\,d\alpha\ \ (x\ne0)$",
  sol=[r"$A(\alpha)=\int_0^\infty e^{-x}\cos\alpha x\,dx=\frac{1}{1+\alpha^2}$, $\ B(\alpha)=\int_0^\infty e^{-x}\sin\alpha x\,dx=\frac{\alpha}{1+\alpha^2}$",
       r"$f(x)=\frac1\pi\int_0^\infty\frac{\cos\alpha x+\alpha\sin\alpha x}{1+\alpha^2}\,d\alpha$ (불연속점 $x=0$ 에서는 평균 $\frac12$)"],
  check=_c)


def _c():
    assert EQ(integrate(cos(A*x), (x, 0, 2)), sin(2*A)/A)
    v = 2/mp.pi*mp.quadosc(lambda a: mp.sin(2*a)*mp.cos(a)/a, [0, mp.inf], period=2*mp.pi)
    assert abs(v - 1) < 1e-9
P(id="F1-11", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 기본 공식 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&0<x<2\\0,&x>2\end{cases}$ 의 푸리에 코사인 적분 표현을 구하시오.",
  hint=r"코사인 적분: $f(x)=\frac2\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha$, $\ A(\alpha)=\int_0^\infty f(x)\cos\alpha x\,dx$.",
  ans=r"$f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{\sin2\alpha}{\alpha}\cos\alpha x\,d\alpha$",
  sol=[r"$A(\alpha)=\int_0^2\cos\alpha x\,dx=\frac{\sin2\alpha}{\alpha}$",
       r"$f(x)=\frac2\pi\int_0^\infty\frac{\sin2\alpha}{\alpha}\cos\alpha x\,d\alpha$ ($x=2$ 에서는 평균 $\frac12$)"],
  check=_c)


def _c():
    assert EQ(integrate(exp(-3*x)*sin(A*x), (x, 0, oo), conds='none'), A/(A**2 + 9))
P(id="F1-12", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 기본 공식 · 새 문제",
  q=r"$f(x)=e^{-3x}\ (x>0)$ 의 푸리에 사인 변환 $\mathcal F_s\{f(x)\}$ 를 구하시오.",
  hint=r"$\mathcal F_s\{f\}=\int_0^\infty f(x)\sin\alpha x\,dx$, $\ \int_0^\infty e^{-ax}\sin\alpha x\,dx=\frac{\alpha}{a^2+\alpha^2}$ 예요.",
  ans=r"$\mathcal F_s\{e^{-3x}\}=\dfrac{\alpha}{\alpha^2+9}$",
  sol=[r"$\mathcal F_s\{e^{-3x}\}=\int_0^\infty e^{-3x}\sin\alpha x\,dx$",
       r"부분적분 두 번(또는 공식)으로 $\frac{\alpha}{3^2+\alpha^2}=\frac{\alpha}{\alpha^2+9}$"],
  check=_c)


def _c():
    assert EQ(2*integrate(exp(-2*x)*cos(A*x), (x, 0, oo), conds='none'), 4/(4 + A**2))
P(id="F1-13", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 기본 공식 · 새 문제",
  q=r"교재 정의 $\mathcal F\{f(x)\}=\int_{-\infty}^\infty f(x)e^{i\alpha x}\,dx$ 로 $f(x)=e^{-2|x|}$ 의 푸리에 변환을 구하시오.",
  hint=r"우함수라 $e^{i\alpha x}=\cos\alpha x+i\sin\alpha x$ 중 사인 부분은 적분하면 $0$ 이에요. $2\int_0^\infty e^{-2x}\cos\alpha x\,dx$.",
  ans=r"$\mathcal F\{e^{-2|x|}\}=\dfrac{4}{4+\alpha^2}$",
  sol=[r"$\int_{-\infty}^\infty e^{-2|x|}\sin\alpha x\,dx=0$ (기함수)",
       r"$\mathcal F=2\int_0^\infty e^{-2x}\cos\alpha x\,dx=2\cdot\frac{2}{4+\alpha^2}=\frac{4}{4+\alpha^2}$"],
  check=_c)


def _c():
    assert expand((1 + sqrt(3)*I)**6) == 64
P(id="F1-14", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 기본 공식 · 새 문제",
  q=r"$(1+\sqrt3\,i)^6$ 을 극형식을 이용해 계산하시오.",
  hint=r"$1+\sqrt3 i=2\left(\cos\frac\pi3+i\sin\frac\pi3\right)$ 로 바꾸고 드 무아브르 정리를 써요.",
  ans=r"$64$",
  sol=[r"$|1+\sqrt3i|=2$, $\ \operatorname{Arg}(1+\sqrt3i)=\frac\pi3$",
       r"$(1+\sqrt3i)^6=2^6\left(\cos2\pi+i\sin2\pi\right)=64$"],
  check=_c)


def _c():
    assert expand((1 + I)**2) == 2*I and expand((-1 - I)**2) == 2*I
P(id="F1-15", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 기본 공식 · 새 문제",
  q=r"$z^2=2i$ 를 만족하는 복소수 $z$ 를 모두 직교형식으로 구하시오.",
  hint=r"$2i=2\left(\cos\frac\pi2+i\sin\frac\pi2\right)$, 제곱근은 $\sqrt2\left[\cos\frac{\pi/2+2k\pi}{2}+i\sin\frac{\pi/2+2k\pi}{2}\right]\ (k=0,1)$.",
  ans=r"$z=1+i,\ \ -1-i$",
  sol=[r"$k=0$: $\sqrt2\left(\cos\frac\pi4+i\sin\frac\pi4\right)=1+i$",
       r"$k=1$: $\sqrt2\left(\cos\frac{5\pi}4+i\sin\frac{5\pi}4\right)=-1-i$"],
  check=_c)


def _c():
    u, v = xr**3 - 3*xr*yr**2, 3*xr**2*yr - yr**3
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
    assert EQ(expand(3*(xr + I*yr)**2) - (diff(u, xr) + I*diff(v, xr)), 0)
P(id="F1-16", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 기본 공식 · 새 문제",
  q=r"$f(z)=(x^3-3xy^2)+i(3x^2y-y^3)$ 가 모든 점에서 코시-리만 방정식을 만족함을 보이고 $f'(z)$ 를 구하시오.",
  hint=r"$u_x=v_y,\ u_y=-v_x$ 를 확인하고 $f'(z)=u_x+iv_x$ 를 $z$ 에 관한 식으로 정리해요.",
  ans=r"$f'(z)=3z^2$",
  sol=[r"$u_x=3x^2-3y^2=v_y$, $\ u_y=-6xy=-v_x$ → 모든 점에서 C-R 방정식이 성립하고 편도함수가 연속이라 모든 점에서 해석적이에요.",
       r"$f'(z)=u_x+iv_x=3x^2-3y^2+6ixy=3(x+iy)^2=3z^2$"],
  check=_c)


def _c():
    u, v = 2*xr - xr**3 + 3*xr*yr**2, 2*yr - 3*xr**2*yr + yr**3
    assert EQ(diff(u, xr, 2) + diff(u, yr, 2), 0)
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0) and v.subs({xr: 0, yr: 0}) == 0
    zz = xr + I*yr
    assert EQ(expand(2*zz - zz**3) - (u + I*v), 0)
P(id="F1-17", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 기본 공식 · 새 문제",
  q=r"$u(x,y)=2x-x^3+3xy^2$ 이 조화함수임을 보이고, $v(0,0)=0$ 인 조화켤레함수 $v(x,y)$ 를 구하시오.",
  hint=r"$u_{xx}+u_{yy}=0$ 을 확인한 뒤 $v_y=u_x$ 를 $y$ 로 적분하고, $v_x=-u_y$ 로 $h(x)$ 를 정해요.",
  ans=r"$v(x,y)=2y-3x^2y+y^3$ $\ \big(f(z)=2z-z^3\big)$",
  sol=[r"$u_{xx}=-6x$, $\ u_{yy}=6x$ → $u_{xx}+u_{yy}=0$",
       r"$v=\int(2-3x^2+3y^2)\,dy=2y-3x^2y+y^3+h(x)$",
       r"$v_x=-6xy+h'(x)=-u_y=-6xy$ → $h'(x)=0$, $\ v(0,0)=0$ → $h=0$"],
  check=_c)


def _c():
    for kk in (-1, 0, 1):
        assert EQ(exp(log(2)/2 + I*(pi/4 + 2*kk*pi)), 1 + I)
P(id="F1-18", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 기본 공식 · 새 문제",
  q=r"$e^z=1+i$ 를 만족하는 복소수 $z$ 를 모두 구하시오.",
  hint=r"$e^z=w$ 의 해는 $z=\ln|w|+i(\operatorname{Arg}w+2n\pi)$ 예요.",
  ans=r"$z=\dfrac12\ln2+i\left(\dfrac\pi4+2n\pi\right)\ (n\in\mathbb Z)$",
  sol=[r"$|1+i|=\sqrt2$, $\ \operatorname{Arg}(1+i)=\frac\pi4$",
       r"$z=\ln\sqrt2+i\left(\frac\pi4+2n\pi\right)=\frac12\ln2+i\left(\frac\pi4+2n\pi\right)$"],
  check=_c)


def _c():
    assert EQ((1 + I)**3/3, (-2 + 2*I)/3)
    assert NEAR(seg(lambda w: w*w, 0, 1 + 1j), complex((-2 + 2*I)/3))
P(id="F1-19", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 기본 공식 · 새 문제",
  q=r"$C$ 가 $0$ 에서 $1+i$ 까지 가는 임의의 매끄러운 곡선일 때 $\displaystyle\int_C z^2\,dz$ 를 구하시오.",
  hint=r"$z^2$ 은 모든 점에서 해석적이라 역도함수 $\frac{z^3}{3}$ 의 끝점 값 차로 구해요.",
  ans=r"$\dfrac{-2+2i}{3}$",
  sol=[r"$z^2$ 은 전해석함수 → 적분은 경로에 무관하고 $\int_C z^2dz=\left[\frac{z^3}{3}\right]_0^{1+i}$",
       r"$(1+i)^2=2i$, $(1+i)^3=2i(1+i)=-2+2i$ → $\frac{-2+2i}{3}$"],
  check=_c)


def _c():
    assert EQ(exp(pi*I) - 1, -2)
    assert NEAR(seg(lambda w: mp.exp(w), 0, mp.pi*1j), -2)
P(id="F1-20", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 기본 공식 · 새 문제",
  q=r"$0$ 에서 $\pi i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\displaystyle\int_C e^z\,dz$ 를 구하시오.",
  hint=r"$e^z$ 의 역도함수는 $e^z$ 예요.",
  ans=r"$-2$",
  sol=[r"$e^z$ 는 전해석함수 → $\int_C e^zdz=e^{\pi i}-e^0$",
       r"$e^{\pi i}=\cos\pi+i\sin\pi=-1$ → $-1-1=-2$"],
  check=_c)


def _c():
    assert integrate(t*(1 + I), (t, 0, 1)) == (1 + I)/2
    assert NEAR(seg(lambda w: w.real, 0, 1 + 1j), complex((1 + I)/2))
P(id="F1-21", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 기본 공식 · 새 문제",
  q=r"$C$ 가 $0$ 에서 $1+i$ 까지의 선분일 때 $\displaystyle\int_C\operatorname{Re}(z)\,dz$ 를 구하시오.",
  hint=r"$\operatorname{Re}z$ 는 해석적이 아니라 역도함수를 쓸 수 없어요. $z(t)=(1+i)t\ (0\le t\le1)$ 로 매개화해요.",
  ans=r"$\dfrac{1+i}{2}$",
  sol=[r"$z(t)=(1+i)t$, $\ \operatorname{Re}z=t$, $\ dz=(1+i)\,dt$",
       r"$\int_C\operatorname{Re}z\,dz=\int_0^1t(1+i)\,dt=\frac{1+i}{2}$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: mp.exp(w)/w, 0, 1), complex(2*pi*I))
P(id="F1-22", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 기본 공식 · 새 문제",
  q=r"양의 방향 원 $|z|=1$ 에 대하여 $\displaystyle\oint_{|z|=1}\frac{e^z}{z}\,dz$ 를 구하시오.",
  hint=r"$f(z)=e^z$, $z_0=0$ 인 코시 적분 공식 $\oint\frac{f(z)}{z-z_0}dz=2\pi if(z_0)$.",
  ans=r"$2\pi i$",
  sol=[r"$z_0=0$ 은 원 안, $f(z)=e^z$ 는 해석적",
       r"$\oint\frac{e^z}{z}dz=2\pi i\,e^0=2\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: (w + 1)/(w - 2), 0, 3), complex(6*pi*I))
P(id="F1-23", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 기본 공식 · 새 문제",
  q=r"양의 방향 원 $|z|=3$ 에 대하여 $\displaystyle\oint_{|z|=3}\frac{z+1}{z-2}\,dz$ 를 구하시오.",
  hint=r"$z_0=2$ 가 원 안에 있어요. $f(z)=z+1$ 로 두고 코시 적분 공식을 써요.",
  ans=r"$6\pi i$",
  sol=[r"$|2|<3$ 이므로 $z_0=2$ 는 원 안, $f(z)=z+1$",
       r"$\oint\frac{z+1}{z-2}dz=2\pi if(2)=2\pi i\cdot3=6\pi i$"],
  check=_c)


def _c():
    ser = series(1/(1 - 2*z), z, 0, 6).removeO()
    assert all(ser.coeff(z, kk) == 2**kk for kk in range(6))
    assert solve(1 - 2*z, z) == [R(1, 2)]
P(id="F1-24", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{1}{1-2z}$ 의 매클로린 급수와 수렴 반지름을 구하시오.",
  hint=r"기하급수 $\frac1{1-w}=\sum_{k=0}^\infty w^k\ (|w|<1)$ 에 $w=2z$ 를 넣어요.",
  ans=r"$\sum_{k=0}^\infty2^kz^k$, 수렴 반지름 $\dfrac12$",
  sol=[r"$\frac{1}{1-2z}=\sum_{k=0}^\infty(2z)^k=\sum_{k=0}^\infty2^kz^k$",
       r"$|2z|<1$ 일 때 수렴 → $|z|<\frac12$ (가장 가까운 특이점 $z=\frac12$ 까지의 거리)"],
  check=_c)


def _c():
    s3 = series(cos(z)/z**3, z, 0, 2).removeO()
    assert EQ(s3 - (1/z**3 - 1/(2*z) + z/24), 0)
    assert limit(z**3*cos(z)/z**3, z, 0) == 1
P(id="F1-25", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 기본 공식 · 숫자 바꾼 문제",
  q=r"$f(z)=\dfrac{\cos z}{z^3}$ 의 $0<|z|$ 에서의 로랑 급수의 처음 세 항을 쓰고, $z=0$ 이 어떤 특이점인지 쓰시오.",
  hint=r"$\cos z=1-\frac{z^2}{2!}+\frac{z^4}{4!}-\cdots$ 를 $z^3$ 으로 나눠요.",
  ans=r"$\dfrac{1}{z^3}-\dfrac{1}{2z}+\dfrac{z}{24}-\cdots$, $\ z=0$ 은 3차 극점",
  sol=[r"$\frac{\cos z}{z^3}=\frac{1}{z^3}\left(1-\frac{z^2}{2}+\frac{z^4}{24}-\cdots\right)=\frac1{z^3}-\frac1{2z}+\frac{z}{24}-\cdots$",
       r"주부의 가장 낮은 차수가 $z^{-3}$ 이므로 3차 극점이에요."],
  check=_c)


def _c():
    z0 = mp.mpf('0.5')
    assert abs(-1/(4*z0) - mp.nsum(lambda kk: z0**kk/4**(kk + 2), [0, mp.inf]) - 1/(z0*(z0 - 4))) < 1e-12
    assert EQ(apart(1/(z*(z - 4)), z) - (1/(4*(z - 4)) - 1/(4*z)), 0)
P(id="F1-26", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 기본 공식 · 숫자 바꾼 문제",
  q=r"$f(z)=\dfrac{1}{z(z-4)}$ 을 $0<|z|<4$ 에서 로랑 급수로 전개하시오.",
  hint=r"$\frac{1}{z(z-4)}=-\frac{1}{4z}\cdot\frac{1}{1-z/4}$ 로 쓰고 $\left|\frac z4\right|<1$ 에서 기하급수로 펼쳐요.",
  ans=r"$-\dfrac{1}{4z}-\sum_{k=0}^\infty \dfrac{z^k}{4^{k+2}}$",
  sol=[r"$\frac{1}{z(z-4)}=-\frac{1}{4z}\cdot\frac1{1-z/4}=-\frac{1}{4z}\sum_{k=0}^\infty \frac{z^k}{4^k}$",
       r"$=-\frac{1}{4z}-\frac1{16}-\frac{z}{64}-\cdots=-\frac{1}{4z}-\sum_{k=0}^\infty \frac{z^k}{4^{k+2}}$"],
  check=_c)


def _c():
    assert EQ(residue(1/(z**2 + 1), z, I), -I/2)
P(id="F1-27", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z^2+1}$ 의 $z=i$ 에서의 유수 $\operatorname{Res}(f,i)$ 를 구하시오.",
  hint=r"$z=i$ 는 1차 극점이에요. $\operatorname{Res}(f,i)=\lim_{z\to i}(z-i)f(z)$.",
  ans=r"$-\dfrac{i}{2}$",
  sol=[r"$z^2+1=(z-i)(z+i)$ → $z=i$ 는 1차 극점",
       r"$\operatorname{Res}(f,i)=\frac{1}{i+i}=\frac1{2i}=-\frac i2$"],
  check=_c)


def _c():
    assert residue(exp(z)/z**3, z, 0) == R(1, 2)
P(id="F1-28", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{e^z}{z^3}$ 의 $z=0$ 에서의 유수를 구하시오.",
  hint=r"3차 극점이에요. $e^z=1+z+\frac{z^2}{2!}+\cdots$ 에서 $\frac1z$ 의 계수를 찾거나 $\frac1{2!}\lim\frac{d^2}{dz^2}[z^3f(z)]$.",
  ans=r"$\dfrac12$",
  sol=[r"$\frac{e^z}{z^3}=\frac1{z^3}+\frac1{z^2}+\frac{1}{2z}+\frac16+\cdots$",
       r"$\frac1z$ 의 계수 $=\frac12$ → $\operatorname{Res}(f,0)=\frac12$"],
  check=_c)


def _c():
    f = (z - 1)/(z**2*(z + 3))
    assert limit(z**2*f, z, 0) == -R(1, 3) and limit((z + 3)*f, z, -3) == -R(4, 9)
    assert residue(f, z, -3) == -R(4, 9)
P(id="F1-29", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4–19.5 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{z-1}{z^2(z+3)}$ 의 극점과 그 차수를 쓰고, $\operatorname{Res}(f,-3)$ 을 구하시오.",
  hint=r"분자 $z-1$ 은 $z=0,\ -3$ 에서 $0$ 이 아니라 약분되는 인수가 없어요.",
  ans=r"$z=0$: 2차 극점, $\ z=-3$: 1차 극점, $\ \operatorname{Res}(f,-3)=-\dfrac49$",
  sol=[r"분모 $z^2(z+3)$, 분자는 두 점에서 $0$ 이 아님 → $z=0$ 은 2차, $z=-3$ 은 1차 극점",
       r"$\operatorname{Res}(f,-3)=\lim_{z\to-3}(z+3)f(z)=\frac{-3-1}{(-3)^2}=-\frac49$"],
  check=_c)


def _c():
    assert EQ(integrate(1/(x**2 + 4), (x, -oo, oo)), pi/2)
    assert EQ(2*pi*I*residue(1/(z**2 + 4), z, 2*I), pi/2)
P(id="F1-30", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 기본 공식 · 새 문제",
  q=r"유수 정리를 이용해 $\displaystyle\int_{-\infty}^{\infty}\frac{dx}{x^2+4}$ 를 구하시오.",
  hint=r"상반평면의 극점은 $z=2i$ 하나예요. $\int=2\pi i\operatorname{Res}(f,2i)$.",
  ans=r"$\dfrac\pi2$",
  sol=[r"$f(z)=\frac{1}{(z-2i)(z+2i)}$, 상반평면 극점 $z=2i$",
       r"$\operatorname{Res}(f,2i)=\frac{1}{4i}$ → $\int_{-\infty}^\infty\frac{dx}{x^2+4}=2\pi i\cdot\frac1{4i}=\frac\pi2$"],
  check=_c)
