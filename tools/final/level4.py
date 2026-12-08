"""기말고사 문제 은행 4단계 · 심화 — 옛 final/bank.html·final/concepts.html 에서 옮긴 문제.

문제 문장과 풀이는 옮기기만 했고, 정답 검산에서 틀린 곳만 고쳤어요(PR 설명의 「고친 내용」 표).
"""
from lib import *  # noqa: F401,F403


def _c():
    m = symbols('m', integer=True, positive=True)
    bm = 2/pi*integrate(x*(pi - x)*sin(m*x), (x, 0, pi))
    assert EQ(bm - 4*(1 - (-1)**m)/(pi*m**3), 0)
    assert abs(mp.nsum(lambda kk: (-1)**kk/(2*kk + 1)**3, [0, mp.inf]) - mp.pi**3/32) < 1e-12
P(id="F4-01", old="PB-1", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 · 옛 개념 정리 실전 1번",
  q=r"구간 $0 < x < \pi$에서 $f(x) = x(\pi - x)$를 푸리에 사인 급수(FSS)로 전개하고, 이를 이용하여 $\displaystyle\sum_{k=0}^\infty \frac{(-1)^k}{(2k+1)^3}$의 값을 구하시오.",
  hint=r"기함수로 확장해 $b_n=\frac2\pi\int_0^\pi x(\pi-x)\sin nx\,dx$ 를 구하고, 급수에 $x=\frac\pi2$ 를 넣어요.",
  ans=r"$x(\pi-x)=\frac8\pi\sum_{k=0}^\infty\frac{\sin(2k+1)x}{(2k+1)^3}$, $\ \sum_{k=0}^\infty\frac{(-1)^k}{(2k+1)^3}=\dfrac{\pi^3}{32}$",
  sol=[r"$b_n = \frac{2}{\pi}\int_0^\pi (x\pi - x^2)\sin(nx)\,dx = \frac{4}{\pi n^3}\big(1 - (-1)^n\big)$.",
       r"홀수항($n=2k+1$)만 남으므로 $x(\pi-x) = \frac{8}{\pi}\sum_{k=0}^\infty \frac{\sin((2k+1)x)}{(2k+1)^3}$.",
       r"$x = \frac{\pi}{2}$를 대입하면 $\frac{\pi^2}{4} = \frac{8}{\pi}\sum_{k=0}^\infty \frac{(-1)^k}{(2k+1)^3} \implies \mathbf{\frac{\pi^3}{32}}$."],
  check=_c)


def _c():
    A = symbols('A', real=True)
    f = exp(-x**2)                      # f → 0 인 예로 확인
    F1 = integrate(diff(f, x)*exp(I*A*x), (x, -oo, oo))
    F0 = integrate(f*exp(I*A*x), (x, -oo, oo))
    assert EQ(F1 - (-I*A*F0), 0)
P(id="F4-02", old="b15-3", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 · 옛 기말 문제 은행 b15-3",
  q=r"Zill 교재의 푸리에 변환 $\mathcal{F}\{f(x)\} = \int_{-\infty}^{\infty} f(x)e^{i\alpha x}\,dx$ 정의 아래에서, $f(x) \to 0$ ($|x|\to\infty$)일 때 $\mathcal{F}\{f'(x)\}$ 를 $\mathcal{F}\{f(x)\}$ 로 나타내시오.",
  hint=r"$\int f'(x)e^{i\alpha x}dx$ 를 부분적분해요. 경계항은 $f\to0$ 이라 사라져요.",
  ans=r"$\mathcal F\{f'(x)\}=-i\alpha\,\mathcal F\{f(x)\}$",
  sol=[r"부분적분을 적용하면",
       r"$$\mathcal{F}\{f'(x)\} = \int_{-\infty}^{\infty} f'(x)e^{i\alpha x}\,dx = \Big[f(x)e^{i\alpha x}\Big]_{-\infty}^{\infty} - i\alpha\int_{-\infty}^{\infty} f(x)e^{i\alpha x}\,dx = -i\alpha\mathcal{F}\{f(x)\}$$",
       r"핵심: 정의식에 $e^{+i\alpha x}$ 를 쓰므로 미분 시 $-i\alpha$ 가 곱해집니다."],
  check=_c)


def _c():
    a0 = mp.mpf('1.3')
    F = mp.quad(lambda u: mp.sign(u)*mp.exp(-abs(u))*mp.expj(a0*u), [-mp.inf, 0, mp.inf])
    assert abs(F - 2j*a0/(1 + a0**2)) < 1e-10
    # 미분 성질: F{f'} = -iαF{f}, f = e^{-|x|}, f' = -sgn(x)e^{-|x|}
    assert abs(-F - (-1j*a0)*2/(1 + a0**2)) < 1e-10
P(id="F4-03", ch=15, sec="15.4", type="15-ftrans",
  src=r"수업 15.4 연산 성질 · 새 문제",
  q=r"$\mathcal F\{e^{-|x|}\}=\dfrac{2}{1+\alpha^2}$ (교재 정의 $\mathcal F\{f\}=\int_{-\infty}^\infty f(x)e^{i\alpha x}dx$) 와 미분 성질 $\mathcal F\{f'(x)\}=-i\alpha F(\alpha)$ 를 이용해 $g(x)=\begin{cases}e^{-x},&x>0\\-e^{x},&x<0\end{cases}$ 의 푸리에 변환을 구하고, 정의대로 직접 적분한 결과와 비교하시오.",
  hint=r"$\dfrac{d}{dx}e^{-|x|}$ 를 $x>0$, $x<0$ 으로 나눠 구하면 $-g(x)$ 예요. 직접 적분은 $\int_0^\infty e^{-x}e^{i\alpha x}dx-\int_{-\infty}^0e^{x}e^{i\alpha x}dx$.",
  ans=r"$\mathcal F\{g\}=\dfrac{2i\alpha}{1+\alpha^2}$",
  sol=[r"$f(x)=e^{-|x|}$ 이면 $f'(x)=-e^{-x}\ (x>0)$, $\ e^{x}\ (x<0)$ → $f'=-g$",
       r"성질: $\mathcal F\{g\}=-\mathcal F\{f'\}=i\alpha\cdot\frac{2}{1+\alpha^2}=\frac{2i\alpha}{1+\alpha^2}$",
       r"직접: $\int_0^\infty e^{-(1-i\alpha)x}dx-\int_{-\infty}^0e^{(1+i\alpha)x}dx=\frac{1}{1-i\alpha}-\frac{1}{1+i\alpha}=\frac{2i\alpha}{1+\alpha^2}$ — 같아요.",
       r"$g$ 는 기함수라 변환이 순허수로 나와요."],
  check=_c)


def _c():
    f = sin(pi*z)/((z - 1)**2*(z - 2))
    assert EQ(residue(f, z, 1), pi) and residue(f, z, 2) == 0
    assert NEAR(contour(lambda w: mp.sin(mp.pi*w)/((w - 1)**2*(w - 2)), 0, 3), complex(2*pi**2*I))
P(id="F4-04", old="PB-4", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 · 옛 개념 정리 실전 4번",
  q=r"반시계 방향 원 $C: |z| = 3$에 대하여 $\displaystyle\oint_C \frac{\sin(\pi z)}{(z-1)^2(z-2)}\,dz$의 값을 구하시오.",
  hint=r"$z=1$ (2차)과 $z=2$ (1차)가 모두 원 안에 있어요. 두 점의 유수(또는 두 코시 적분 공식)를 따로 구해 더해요.",
  ans=r"$2\pi^2 i$",
  sol=[r"$z=1$(2차 극점)과 $z=2$(단순극점) 모두 $|z|=3$ 내부에 위치.",
       r"① $z=1$ 유수: $\lim_{z\to 1}\frac{d}{dz}\left[\frac{\sin(\pi z)}{z-2}\right] = \left.\frac{\pi\cos(\pi z)(z-2) - \sin(\pi z)}{(z-2)^2}\right|_{z=1} = \frac{(-\pi)(-1) - 0}{1} = \pi$.",
       r"② $z=2$ 유수: $\frac{\sin(2\pi)}{(2-1)^2} = 0$.",
       r"따라서 $2\pi i(\pi + 0) = \mathbf{2\pi^2 i}$."],
  check=_c)


def _c():
    w = symbols('w')
    ser = series(sin(w), w, 0, 8).removeO().subs(w, 1/z)*z**2
    assert EQ(expand(ser).coeff(z, -1), -R(1, 6))
    assert NEAR(contour(lambda q: q**2*mp.sin(1/q), 0, 1), complex(-pi*I/3))
P(id="F4-05", old="PB-5", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 · 옛 개념 정리 실전 5번",
  q=r"원점 중심 단위원 $C: |z| = 1$ (반시계 방향)에 대하여 $\displaystyle\oint_C z^2 \sin\left(\frac{1}{z}\right)\,dz$의 값을 구하시오.",
  hint=r"$z=0$ 은 본질적 특이점이라 유수 공식을 못 써요. $\sin\frac1z$ 를 급수로 펼쳐 $\frac1z$ 의 계수를 찾아요.",
  ans=r"$-\dfrac{\pi i}{3}$",
  sol=[r"$\sin(1/z) = \frac{1}{z} - \frac{1}{3!z^3} + \frac{1}{5!z^5} - \cdots$ 이므로,",
       r"$z^2\sin(1/z) = z - \frac{1}{6z} + \frac{1}{120z^3} - \cdots$.",
       r"$z=0$에서의 유수($1/z$의 계수 $a_{-1}$)는 $-\frac{1}{6}$이므로 적분값은 $2\pi i\left(-\frac{1}{6}\right) = \mathbf{-\frac{\pi i}{3}}$."],
  check=_c)


def _c():
    assert abs(mp.quad(lambda th: 1/(5 + 3*mp.cos(th)), [0, 2*mp.pi]) - mp.pi/2) < 1e-12
    g = 2/(I*(3*z**2 + 10*z + 3))
    assert EQ(2*pi*I*residue(g, z, -R(1, 3)), pi/2)
P(id="F4-06", old="PB-6", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 · 옛 개념 정리 실전 6번",
  q=r"정적분 $\displaystyle\int_0^{2\pi} \frac{d\theta}{5 + 3\cos\theta}$의 값을 복소적분을 이용하여 구하시오.",
  hint=r"$z=e^{i\theta}$ 로 두면 $\cos\theta=\frac{z+z^{-1}}2$, $d\theta=\frac{dz}{iz}$ 예요. 단위원 안의 극점만 골라요.",
  ans=r"$\dfrac\pi2$",
  sol=[r"$\cos\theta = \frac{z+z^{-1}}{2}$, $d\theta = \frac{dz}{iz}$ 대입 시 $\oint_{|z|=1} \frac{2}{i(3z^2 + 10z + 3)}\,dz = \frac{2}{i}\oint_{|z|=1} \frac{dz}{(3z+1)(z+3)}$.",
       r"단위원 내부 극점은 $z = -\frac{1}{3}$뿐이므로 $\text{Res} = \frac{1}{3(-1/3 + 3)} = \frac{1}{8}$.",
       r"따라서 $\frac{2}{i} \cdot 2\pi i \cdot \frac{1}{8} = \mathbf{\frac{\pi}{2}}$."],
  check=_c)


def _c():
    z1, z2 = 1 + I, -1 + I
    r1, r2 = 1/(4*z1**3), 1/(4*z2**3)
    assert EQ(r1, -(1 + I)/16) and EQ(r2, (1 - I)/16)
    assert EQ(r1 + r2, -I/8)
    assert EQ(2*pi*I*(r1 + r2), pi/4)
    assert EQ(integrate(1/(x**4 + 4), (x, 0, oo)), pi/8)
P(id="F4-07", old="b19-3", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 · 옛 기말 문제 은행 b19-3 · 숫자 바꾼 문제",
  q=r"유수 정리를 이용하여 $\int_0^{\infty} \frac{dx}{x^4 + 4}$ 의 값을 구하시오.",
  hint=r"$\int_{-\infty}^\infty$ 를 상반평면 반원 경로로 구한 뒤 우함수라서 반으로 나눠요. $z^4=-4$ 의 근은 $\pm1\pm i$ 이고, 상반평면 극점은 $1+i,\ -1+i$ 예요.",
  ans=r"$\dfrac{\pi}{8}$",
  sol=[r"$f(z) = \frac{1}{z^4 + 4}$ 의 상반평면($\text{Im}\,z > 0$) 극점은 $z_1 = 1+i$ 와 $z_2 = -1+i$ 입니다.",
       r"단순극점이므로 $\text{Res}(f, z_k) = \frac{1}{4z_k^3}$. $(1+i)^3=-2+2i$ 이라 $\text{Res}(f,1+i)=\frac{1}{4(-2+2i)}=-\frac{1+i}{16}$.",
       r"$(-1+i)^3=2+2i$ 이라 $\text{Res}(f,-1+i)=\frac{1}{4(2+2i)}=\frac{1-i}{16}$.",
       r"두 유수의 합은 $-\frac{i}{8}$ 이므로 $\int_{-\infty}^{\infty}\frac{dx}{x^4+4} = 2\pi i \cdot \left(-\frac{i}{8}\right) = \frac{\pi}{4}$, 따라서 $\int_0^{\infty}\frac{dx}{x^4+4} = \frac{\pi}{8}$ 입니다."],
  check=_c)


def _c():
    g = exp(I*z)/(z*(z**2 - 4*z + 5))
    tot = 2*pi*I*residue(g, z, 2 + I) + pi*I*residue(g, z, 0)
    want = pi/5*(1 + exp(-1)*(2*sin(2) - cos(2)))
    assert EQ(im(expand(tot, complex=True)), want)
    f = lambda q: mp.sin(q)/(q*(q*q - 4*q + 5)) if q != 0 else mp.mpf(1)/5
    num = mp.quadosc(f, [-mp.inf, 0], omega=1) + mp.quadosc(f, [0, mp.inf], omega=1)
    assert abs(num - complex(N(want, 30)).real) < 1e-9
P(id="F4-08", old="ex19-2", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 · 옛 개념 정리 예상 문제 19-2 · 숫자 바꾼 문제",
  q=r"우회 경로(Indented contour)를 이용하여 다음 코시 주값(Cauchy Principal Value)을 구하시오.<br> $$\text{P.V.} \int_{-\infty}^{\infty} \frac{\sin x}{x(x^2 - 4x + 5)}\,dx$$",
  hint=r"$g(z)=\frac{e^{iz}}{z(z^2-4z+5)}$ 로 두고, 상반평면 극점 $2+i$ 는 $2\pi i\operatorname{Res}$, 실축 위 극점 $0$ 은 $\pi i\operatorname{Res}$ 로 더한 뒤 허수부를 취해요.",
  ans=r"$\dfrac{\pi}{5}\left\{1+e^{-1}(2\sin2-\cos2)\right\}$",
  sol=[r"복소함수 $g(z) = \frac{e^{iz}}{z(z^2 - 4z + 5)} = \frac{e^{iz}}{z(z - (2+i))(z - (2-i))}$로 둡니다.",
       r"① 상반평면($\text{Im}\,z > 0$) 내부 극점: $z = 2+i$.",
       r"$\text{Res}(g, 2+i) = \frac{e^{i(2+i)}}{(2+i)(2i)} = \frac{e^{-1+2i}}{-2+4i} = -\frac{(1+2i)e^{-1+2i}}{10}$.",
       r"② 실축 위 단순극점: $z = 0$.",
       r"$\text{Res}(g, 0) = \frac{e^0}{5} = \frac{1}{5}$.",
       r"③ 주값 공식 적용: $\text{P.V.}\int_{-\infty}^\infty g(x)\,dx = 2\pi i\,\text{Res}(g, 2+i) + \pi i\,\text{Res}(g, 0)$",
       r"$= -\frac{\pi i}{5}(1+2i)e^{-1}(\cos 2 + i\sin 2) + \frac{\pi i}{5}$.",
       r"$(1+2i)(\cos2+i\sin2)$ 의 실수부가 $\cos2-2\sin2$ 이므로 양변의 허수부($\text{Im}$)를 취하면: $\mathbf{\frac{\pi}{5}\big\{1 + e^{-1}(2\sin 2 - \cos 2)\big\}}$."],
  check=_c)


# ════════════════════════════════════════════════════════════════════
# 4단계 추가 문제 (F4-09 ~ F4-30) — 개념 두세 개를 엮는 심화 문제
# ════════════════════════════════════════════════════════════════════

def _c():
    a, b = symbols('a b')
    q2 = x**2 + a*x + b
    sol = solve([integrate(q2, (x, 0, 1)), integrate((x - R(1, 2))*q2, (x, 0, 1))], [a, b], dict=True)
    assert sol == [{a: -1, b: R(1, 6)}]
    assert integrate(x - R(1, 2), (x, 0, 1)) == 0
    assert EQ(sqrt(integrate((x**2 - x + R(1, 6))**2, (x, 0, 1))), sqrt(5)/30)
P(id="F4-09", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 심화 · 새 문제",
  q=r"$\left\{1,\ x-\tfrac12,\ x^2+ax+b\right\}$ 가 구간 $[0,1]$ 에서 직교집합이 되도록 상수 $a,\ b$ 를 정하고, 세 번째 함수의 노름을 구하시오.",
  hint=r"$(1,\ x^2+ax+b)=0$ 과 $(x-\frac12,\ x^2+ax+b)=0$ 두 식을 연립해요. 앞의 두 함수는 이미 직교해요.",
  ans=r"$a=-1,\ b=\dfrac16$, $\ \left\|x^2-x+\dfrac16\right\|=\dfrac{\sqrt5}{30}$",
  sol=[r"$\int_0^1(x^2+ax+b)dx=\frac13+\frac a2+b=0$",
       r"$\int_0^1\left(x-\frac12\right)(x^2+ax+b)dx=\frac1{12}+\frac a{12}=0$ → $a=-1$, $b=\frac16$",
       r"$\int_0^1\left(x^2-x+\frac16\right)^2dx=\frac1{180}$ → 노름 $\frac{1}{6\sqrt5}=\frac{\sqrt5}{30}$"],
  check=_c)


def _c():
    f_l, f_r = -pi, pi - x
    assert (integrate(f_l, (x, -pi, 0)) + integrate(f_r, (x, 0, pi)))/pi == -pi/2
    assert EQ((integrate(f_l*cos(nn*x), (x, -pi, 0)) + integrate(f_r*cos(nn*x), (x, 0, pi)))/pi, (1 - (-1)**nn)/(nn**2*pi))
    assert EQ((integrate(f_l*sin(nn*x), (x, -pi, 0)) + integrate(f_r*sin(nn*x), (x, 0, pi)))/pi, (2 - (-1)**nn)/nn)
    assert abs(mp.nsum(lambda k: 1/(2*k + 1)**2, [0, mp.inf]) - mp.pi**2/8) < 1e-10
    xs = mp.mpf('1.0')                                  # 부분합이 f 로 가는지 한 점에서 확인
    s = -mp.pi/4 + mp.fsum(((1 - (-1)**j)/(j*j*mp.pi))*mp.cos(j*xs) + ((2 - (-1)**j)/j)*mp.sin(j*xs) for j in range(1, 40001))
    assert abs(s - (mp.pi - xs)) < 2e-3
P(id="F4-10", ch=12, sec="12.2", type="12-fs",
  src=r"수업 12.2 예제 1 유형 · 숫자 바꾼 문제",
  q=r"$f(x)=\begin{cases}-\pi,&-\pi<x<0\\\pi-x,&0\le x<\pi\end{cases}$ 의 푸리에 급수를 구하고, (a) $x=0$ 에서의 수렴값으로 $\displaystyle\sum_{k=0}^\infty\frac{1}{(2k+1)^2}$ 을, (b) $x=\dfrac\pi2$ 를 대입해 $\displaystyle\sum_{k=0}^\infty\frac{(-1)^k}{2k+1}$ 을 구하시오.",
  hint=r"두 구간으로 나눠 적분해요: $a_n=\frac1\pi\left[\int_{-\pi}^0(-\pi)\cos nx\,dx+\int_0^\pi(\pi-x)\cos nx\,dx\right]$. $x=0$ 은 불연속점이라 급수는 $\frac{f(0+)+f(0-)}{2}$ 로 수렴해요.",
  ans=r"$f(x)\sim-\dfrac\pi4+\displaystyle\sum_{n=1}^\infty\left[\frac{1-(-1)^n}{n^2\pi}\cos nx+\frac{2-(-1)^n}{n}\sin nx\right]$ $\quad$ (a) $\dfrac{\pi^2}{8}$ $\quad$ (b) $\dfrac\pi4$",
  sol=[r"$a_0=\frac1\pi\left(-\pi^2+\frac{\pi^2}{2}\right)=-\frac\pi2$ → 상수항 $-\frac\pi4$",
       r"$a_n$: 왼쪽 구간의 $\int_{-\pi}^0\cos nx\,dx=0$ 이라 $\frac1\pi\int_0^\pi(\pi-x)\cos nx\,dx=\frac{1-(-1)^n}{n^2\pi}$",
       r"$b_n=\frac1\pi\int_0^\pi(\pi-x)\sin nx\,dx-\int_{-\pi}^0\sin nx\,dx=\frac1n+\frac{1-(-1)^n}{n}=\frac{2-(-1)^n}{n}$",
       r"(a) $x=0$: $\frac{-\pi+\pi}{2}=0=-\frac\pi4+\frac2\pi\sum_{k=0}^\infty\frac{1}{(2k+1)^2}$ → $\sum\frac{1}{(2k+1)^2}=\frac{\pi^2}{8}$",
       r"(b) $x=\frac\pi2$ (연속, $f=\frac\pi2$): 홀수 $n$ 에서 $\cos\frac{n\pi}2=0$, 짝수 $n$ 에서 $\sin\frac{n\pi}2=0$ 이고 홀수 $n$ 의 $b_n=\frac3n$",
       r"$\frac\pi2=-\frac\pi4+3\left(1-\frac13+\frac15-\cdots\right)$ → $\sum_{k=0}^\infty\frac{(-1)^k}{2k+1}=\frac\pi4$"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate(sin(x), (x, 0, pi)), 4/pi)
    assert integrate(sin(x)*cos(x), (x, 0, pi)) == 0
    for m in range(2, 8):
        assert EQ(2/pi*integrate(sin(x)*cos(m*x), (x, 0, pi)), -2*(1 + (-1)**m)/(pi*(m**2 - 1)))
    s1 = mp.nsum(lambda kk: (-1)**(kk + 1)/(4*kk*kk - 1), [1, mp.inf])
    assert abs(s1 - (mp.pi - 2)/4) < 1e-12
P(id="F4-11", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 심화 · 새 문제",
  q=r"$f(x)=|\sin x|\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하고, $x=\frac\pi2$ 를 대입해 $\displaystyle\sum_{k=1}^\infty\frac{(-1)^{k+1}}{4k^2-1}$ 을 구하시오.",
  hint=r"우함수라 $b_n=0$, $a_n=\frac2\pi\int_0^\pi\sin x\cos nx\,dx$ (곱을 합으로, $n=1$ 은 따로). 홀수 $n$ 의 계수는 $0$ 이에요.",
  ans=r"$|\sin x|\sim\dfrac2\pi-\dfrac4\pi\sum_{k=1}^\infty\dfrac{\cos2kx}{4k^2-1}$, $\ \sum\dfrac{(-1)^{k+1}}{4k^2-1}=\dfrac{\pi-2}{4}$",
  sol=[r"$a_0=\frac2\pi\int_0^\pi\sin x\,dx=\frac4\pi$ → 상수항 $\frac2\pi$, $\ a_1=0$",
       r"$n\ge2$: $a_n=-\frac{2(1+(-1)^n)}{\pi(n^2-1)}$ → $a_{2k}=-\frac{4}{\pi(4k^2-1)}$",
       r"$x=\frac\pi2$: $1=\frac2\pi-\frac4\pi\sum\frac{(-1)^k}{4k^2-1}$ → $\sum\frac{(-1)^{k+1}}{4k^2-1}=\frac\pi4\left(1-\frac2\pi\right)=\frac{\pi-2}4$"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate(exp(-x), (x, 0, pi)), 2*(1 - exp(-pi))/pi)
    assert EQ(2/pi*integrate(exp(-x)*cos(nn*x), (x, 0, pi)), 2*(1 - (-1)**nn*exp(-pi))/(pi*(1 + nn**2)))
    x0 = mp.mpf('-0.8')
    a = lambda j: 2*(1 - (-1)**j*mp.exp(-mp.pi))/(mp.pi*(1 + j*j))
    s = (1 - mp.exp(-mp.pi))/mp.pi + mp.fsum(a(j)*mp.cos(j*x0) for j in range(1, 20001))
    assert abs(s - mp.exp(x0)) < 2e-3
P(id="F4-12", ch=12, sec="12.3", type="12-half",
  src=r"숙제 12.3 #54 유형 · 숫자 바꾼 문제",
  q=r"$f(x)=e^{-x}\ (0<x<\pi)$ 를 푸리에 코사인 급수로 전개하시오. 또 이 급수가 (a) 구간 $-\pi<x<0$ 에서 나타내는 함수와 (b) $x=0$, $x=\pi$ 에서 수렴하는 값을 쓰시오.",
  hint=r"$\int e^{-x}\cos nx\,dx=\frac{e^{-x}(n\sin nx-\cos nx)}{1+n^2}$. 코사인 급수는 우함수 확장을 나타내고, 우함수 확장은 $x=0$, $x=\pm\pi$ 에서 연속이에요.",
  ans=r"$e^{-x}\sim\dfrac{1-e^{-\pi}}{\pi}+\dfrac2\pi\displaystyle\sum_{n=1}^\infty\frac{1-(-1)^ne^{-\pi}}{1+n^2}\cos nx$ $\quad$ (a) $e^{x}$ $\quad$ (b) $x=0$ 에서 $1$, $x=\pi$ 에서 $e^{-\pi}$",
  sol=[r"$a_0=\frac2\pi\int_0^\pi e^{-x}\,dx=\frac{2(1-e^{-\pi})}{\pi}$ → 상수항 $\frac{1-e^{-\pi}}{\pi}$",
       r"$a_n=\frac2\pi\left[\frac{e^{-x}(n\sin nx-\cos nx)}{1+n^2}\right]_0^\pi=\frac{2\left(1-(-1)^ne^{-\pi}\right)}{\pi(1+n^2)}$",
       r"(a) 우함수 확장: $-\pi<x<0$ 에서 $f(x)=f(-x)=e^{x}$",
       r"(b) 우함수 확장 $e^{-|x|}$ 는 $x=0$ 과 $x=\pm\pi$ 에서 연속 → $e^0=1$, $e^{-\pi}$"],
  check=_c)


def _c():
    assert EQ(integrate(exp(x)*cos(nn*x), (x, -pi, pi))/pi - 2*(-1)**nn*sinh(pi)/(pi*(nn**2 + 1)), 0)
    s1 = mp.nsum(lambda kk: 1/(kk*kk + 1), [1, mp.inf])
    assert abs(s1 - (mp.pi*mp.coth(mp.pi) - 1)/2) < 1e-12
    assert EQ((exp(pi) + exp(-pi))/2, cosh(pi))
P(id="F4-13", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 심화 · 새 문제",
  q=r"$f(x)=e^x\ (-\pi<x<\pi)$ 의 푸리에 급수의 코사인 계수 $a_n$ 을 구하고, 급수가 $x=\pi$ 에서 수렴하는 값을 이용해 $\displaystyle\sum_{n=1}^\infty\frac{1}{n^2+1}$ 을 구하시오.",
  hint=r"$\int e^x\cos nx\,dx$ 는 부분적분을 두 번 하면 원래 적분이 다시 나와요. $x=\pi$ 는 불연속점이라 $\frac{e^\pi+e^{-\pi}}2=\cosh\pi$ 로 수렴하고, 사인 항은 $0$ 이에요.",
  ans=r"$a_n=\dfrac{2(-1)^n\sinh\pi}{\pi(n^2+1)}$, $\ \sum\dfrac1{n^2+1}=\dfrac{\pi\coth\pi-1}{2}$",
  sol=[r"$a_0=\frac1\pi\int_{-\pi}^\pi e^xdx=\frac{2\sinh\pi}\pi$ → 상수항 $\frac{\sinh\pi}\pi$, $\ a_n=\frac{2(-1)^n\sinh\pi}{\pi(n^2+1)}$",
       r"$x=\pi$: $\cosh\pi=\frac{\sinh\pi}\pi+\sum\frac{2(-1)^n\sinh\pi}{\pi(n^2+1)}(-1)^n=\frac{\sinh\pi}{\pi}\left(1+2\sum\frac1{n^2+1}\right)$",
       r"$\sum_{n=1}^\infty\frac1{n^2+1}=\frac12\left(\frac{\pi\cosh\pi}{\sinh\pi}-1\right)=\frac{\pi\coth\pi-1}2$"],
  check=_c)


def _c():
    assert EQ(integrate(cos(A*x), (x, -1, 1)), 2*sin(A)/A)
    v0 = mp.quadosc(lambda a: mp.sin(a)/a, [0, mp.inf], omega=1)
    v1 = mp.quadosc(lambda a: mp.sin(a)*mp.cos(a)/a, [0, mp.inf], omega=2)
    assert abs(v0 - mp.pi/2) < 1e-9 and abs(v1 - mp.pi/4) < 1e-9
P(id="F4-14", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 심화 · 새 문제",
  q=r"$f(x)=\begin{cases}1,&|x|<1\\0,&|x|>1\end{cases}$ 의 푸리에 적분 표현을 이용해 (a) $\displaystyle\int_0^\infty\frac{\sin\alpha}{\alpha}\,d\alpha$ 와 (b) $\displaystyle\int_0^\infty\frac{\sin\alpha\cos\alpha}{\alpha}\,d\alpha$ 를 구하시오.",
  hint=r"$f(x)=\frac2\pi\int_0^\infty\frac{\sin\alpha\cos\alpha x}{\alpha}d\alpha$. (a) 는 연속점 $x=0$, (b) 는 불연속점 $x=1$ 에서의 값을 써요.",
  ans=r"(a) $\dfrac\pi2$ $\quad$ (b) $\dfrac\pi4$",
  sol=[r"$A(\alpha)=\int_{-1}^1\cos\alpha x\,dx=\frac{2\sin\alpha}\alpha$ → $f(x)=\frac2\pi\int_0^\infty\frac{\sin\alpha\cos\alpha x}{\alpha}d\alpha$",
       r"(a) $x=0$: $1=\frac2\pi\int_0^\infty\frac{\sin\alpha}\alpha d\alpha$ → $\frac\pi2$",
       r"(b) $x=1$: 평균 $\frac12=\frac2\pi\int_0^\infty\frac{\sin\alpha\cos\alpha}\alpha d\alpha$ → $\frac\pi4$"],
  check=_c)


def _c():
    Aex = 2*integrate(cos(x)*cos(3*x), (x, 0, pi/2))                    # α = 3 에서 공식 확인
    assert EQ(Aex, 2*cos(3*pi/2)/(1 - 9))
    for a0 in (R(1, 2), 2, R(5, 2)):
        assert EQ(2*integrate(cos(x)*cos(a0*x), (x, 0, pi/2)), 2*cos(a0*pi/2)/(1 - a0**2))
    g = lambda a: mp.pi/4 if abs(a - 1) < mp.mpf('1e-12') else mp.cos(a*mp.pi/2)/(1 - a*a)
    v = mp.quad(g, [0, 1, 3]) + mp.quadosc(g, [3, mp.inf], period=4)
    assert abs(v - mp.pi/2) < 1e-8
P(id="F4-15", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 심화 · 새 문제",
  q=r"$f(x)=\begin{cases}\cos x,&|x|<\frac\pi2\\0,&|x|>\frac\pi2\end{cases}$ 의 푸리에 적분 표현을 구하고, 이를 이용해 $\displaystyle\int_0^\infty\frac{\cos(\alpha\pi/2)}{1-\alpha^2}\,d\alpha$ 를 구하시오.",
  hint=r"우함수라 $A(\alpha)=2\int_0^{\pi/2}\cos x\cos\alpha x\,dx$, 곱을 합으로 바꿔요. $f$ 는 $x=0$ 에서 연속이고 $f(0)=1$.",
  ans=r"$f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{\cos(\alpha\pi/2)}{1-\alpha^2}\cos\alpha x\,d\alpha$, $\ $ 적분값 $\dfrac\pi2$",
  sol=[r"$A(\alpha)=\int_0^{\pi/2}[\cos(1-\alpha)x+\cos(1+\alpha)x]dx=\frac{\cos(\alpha\pi/2)}{1-\alpha}+\frac{\cos(\alpha\pi/2)}{1+\alpha}=\frac{2\cos(\alpha\pi/2)}{1-\alpha^2}$",
       r"$f(x)=\frac1\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha$ ($\alpha=1$ 은 제거가능한 점)",
       r"$x=0$: $1=\frac2\pi\int_0^\infty\frac{\cos(\alpha\pi/2)}{1-\alpha^2}d\alpha$ → $\frac\pi2$"],
  check=_c)


def _c():
    a0 = mp.mpf('0.7')
    F0 = mp.quadosc(lambda u: mp.cos(a0*u)/(1 + u*u), [0, mp.inf], omega=a0)*2
    assert abs(F0 - mp.pi*mp.exp(-a0)) < 1e-8
    G = 2j*mp.quadosc(lambda u: u*mp.sin(a0*u)/(1 + u*u)**2, [0, mp.inf], omega=a0)
    assert abs(G - 1j*mp.pi*a0/2*mp.exp(-a0)) < 1e-8
    assert EQ(diff(1/(1 + x**2), x), -2*x/(1 + x**2)**2)
P(id="F4-16", ch=15, sec="15.4", type="15-ftrans",
  src=r"수업 15.4 연산 성질 · 새 문제",
  q=r"$\mathcal F\left\{\dfrac{1}{1+x^2}\right\}=\pi e^{-|\alpha|}$ (교재 정의 $\mathcal F\{f\}=\int_{-\infty}^\infty f(x)e^{i\alpha x}dx$) 와 미분 성질 $\mathcal F\{f'(x)\}=-i\alpha F(\alpha)$ 를 이용해 $\mathcal F\left\{\dfrac{x}{(1+x^2)^2}\right\}$ 를 구하시오.",
  hint=r"$\dfrac{d}{dx}\dfrac{1}{1+x^2}=-\dfrac{2x}{(1+x^2)^2}$ 이므로 구하는 함수는 $-\frac12f'(x)$ 예요.",
  ans=r"$\mathcal F\left\{\dfrac{x}{(1+x^2)^2}\right\}=\dfrac{i\pi\alpha}{2}e^{-|\alpha|}$",
  sol=[r"$f(x)=\frac{1}{1+x^2}$, $\ f'(x)=-\frac{2x}{(1+x^2)^2}$ → $\frac{x}{(1+x^2)^2}=-\frac12f'(x)$",
       r"$\mathcal F\{f'\}=-i\alpha\cdot\pi e^{-|\alpha|}$",
       r"$\mathcal F\left\{\frac{x}{(1+x^2)^2}\right\}=-\frac12\left(-i\alpha\pi e^{-|\alpha|}\right)=\frac{i\pi\alpha}{2}e^{-|\alpha|}$ (기함수라 순허수)"],
  check=_c)


def _c():
    w = mp.expj(2*mp.pi/5)
    assert abs(sum(w**kk for kk in range(5))) < 1e-12
    p = 1
    for kk in range(1, 5):
        p *= (1 - w**kk)
    assert abs(p - 5) < 1e-12
    assert EQ(factor(z**5 - 1), (z - 1)*(z**4 + z**3 + z**2 + z + 1)) and (z**4 + z**3 + z**2 + z + 1).subs(z, 1) == 5
P(id="F4-17", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 심화 · 새 문제",
  q=r"$\omega=\cos\frac{2\pi}5+i\sin\frac{2\pi}5$ 일 때 (a) $1+\omega+\omega^2+\omega^3+\omega^4$ 과 (b) $(1-\omega)(1-\omega^2)(1-\omega^3)(1-\omega^4)$ 을 구하시오.",
  hint=r"$1,\omega,\dots,\omega^4$ 는 $z^5=1$ 의 다섯 근이에요. $z^5-1=(z-1)(z^4+z^3+z^2+z+1)$ 을 이용해요.",
  ans=r"(a) $0$ $\quad$ (b) $5$",
  sol=[r"(a) $\omega^5=1,\ \omega\ne1$ → $(\omega-1)(1+\omega+\cdots+\omega^4)=\omega^5-1=0$ → $0$",
       r"(b) $\omega,\dots,\omega^4$ 는 $z^4+z^3+z^2+z+1=0$ 의 네 근 → $z^4+z^3+z^2+z+1=\prod_{k=1}^4(z-\omega^k)$",
       r"$z=1$ 대입: $\prod_{k=1}^4(1-\omega^k)=5$"],
  check=_c)


def _c():
    a, b, c, d = symbols('a b c d')
    u, v = xr**2 + a*xr*yr + b*yr**2, c*xr**2 + d*xr*yr + yr**2
    eqs = [e for e in (expand(diff(u, xr) - diff(v, yr)), expand(diff(u, yr) + diff(v, xr)))]
    coeffs = [cc for e in eqs for cc in (e.coeff(xr), e.coeff(yr))]
    assert solve(coeffs, [a, b, c, d], dict=True) == [{a: 2, b: -1, c: -1, d: 2}]
    zz = xr + I*yr
    assert EQ(expand((1 - I)*zz**2) - (xr**2 + 2*xr*yr - yr**2 + I*(-xr**2 + 2*xr*yr + yr**2)), 0)
P(id="F4-18", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 심화 · 새 문제",
  q=r"$f(z)=(x^2+axy+by^2)+i(cx^2+dxy+y^2)$ 이 모든 점에서 해석적이 되도록 실수 $a,b,c,d$ 를 정하고, $f(z)$ 와 $f'(z)$ 를 $z$ 의 식으로 나타내시오.",
  hint=r"$u_x=v_y$, $u_y=-v_x$ 가 모든 $(x,y)$ 에서 성립하려면 $x$ 의 계수와 $y$ 의 계수가 각각 같아야 해요.",
  ans=r"$a=2,\ b=-1,\ c=-1,\ d=2$, $\ f(z)=(1-i)z^2$, $\ f'(z)=2(1-i)z$",
  sol=[r"$u_x=2x+ay=v_y=dx+2y$ → $d=2,\ a=2$",
       r"$u_y=ax+2by=-v_x=-2cx-dy$ → $a=-2c,\ 2b=-d$ → $c=-1,\ b=-1$",
       r"$f=(x^2+2xy-y^2)+i(-x^2+2xy+y^2)=(1-i)(x+iy)^2=(1-i)z^2$, $\ f'(z)=2(1-i)z$"],
  check=_c)


def _c():
    kk = symbols('kk', real=True)
    u = exp(kk*xr)*cos(2*yr)
    assert set(solve(simplify((diff(u, xr, 2) + diff(u, yr, 2))/u), kk)) == {-2, 2}
    u2, v2 = exp(2*xr)*cos(2*yr), exp(2*xr)*sin(2*yr)
    assert EQ(diff(u2, xr) - diff(v2, yr), 0) and EQ(diff(u2, yr) + diff(v2, xr), 0)
    assert EQ(expand(exp(2*(xr + I*yr)), complex=True) - (u2 + I*v2), 0)
P(id="F4-19", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 심화 · 새 문제",
  q=r"$u(x,y)=e^{kx}\cos2y$ 가 조화함수가 되는 실수 $k$ 를 모두 구하고, $k=2$ 일 때 $f(0)=1$ 인 해석함수 $f=u+iv$ 를 $z$ 의 식으로 나타내시오.",
  hint=r"$u_{xx}+u_{yy}=(k^2-4)e^{kx}\cos2y$. $k=2$ 이면 $v_y=u_x$ 를 적분해 $v$ 를 구해요.",
  ans=r"$k=\pm2$, $\ f(z)=e^{2z}$",
  sol=[r"$u_{xx}+u_{yy}=(k^2-4)e^{kx}\cos2y=0$ → $k=\pm2$",
       r"$k=2$: $v=\int2e^{2x}\cos2y\,dy=e^{2x}\sin2y+h(x)$, $\ v_x=2e^{2x}\sin2y+h'=-u_y=2e^{2x}\sin2y$ → $h$ 상수",
       r"$f=e^{2x}(\cos2y+i\sin2y)+ih=e^{2z}+ih$, $\ f(0)=1$ → $h=0$, $f(z)=e^{2z}$"],
  check=_c)


def _c():
    u, v = 4*xr**2*yr**3, -6*xr**3*yr**2
    e1 = factor(diff(u, xr) - diff(v, yr)); e2 = factor(diff(u, yr) + diff(v, xr))
    assert EQ(e1, 4*xr*yr*(3*xr**2 + 2*yr**2)) and EQ(e2, -6*xr**2*yr**2)
    for pt in ({xr: 0, yr: R(3)}, {xr: R(-2), yr: 0}):
        assert e1.subs(pt) == 0 and e2.subs(pt) == 0
        assert (diff(u, xr) + I*diff(v, xr)).subs(pt) == 0
    assert e2.subs({xr: 1, yr: 1}) != 0
P(id="F4-20", ch=17, sec="17.5", type="17-cr",
  src=r"수업 17.5 복습문제 유형 · 숫자 바꾼 문제",
  q=r"$f(z)=4x^2y^3-6ix^3y^2$ 이 미분가능한 점을 모두 구하고, 그 점에서 $f'(z)$ 의 값을 구하시오. 또 $f$ 가 해석적인 점이 있는지 판단하시오.",
  hint=r"$u=4x^2y^3$, $v=-6x^3y^2$ 로 코시-리만 방정식 두 개를 인수분해해요. 해석적이려면 그 점의 근방 전체에서 미분가능해야 해요.",
  ans=r"좌표축 위의 점 ($x=0$ 또는 $y=0$) 에서만 미분가능하고 거기서 $f'(z)=0$; 해석적인 점은 없음",
  sol=[r"$u_x=8xy^3$, $v_y=-12x^3y$ → $u_x=v_y$: $8xy^3+12x^3y=4xy(2y^2+3x^2)=0$",
       r"$u_y=12x^2y^2$, $-v_x=18x^2y^2$ → $u_y=-v_x$: $6x^2y^2=0$",
       r"$2y^2+3x^2=0$ 은 원점뿐이므로 두 식 모두 $xy=0$, 곧 $x$ 축과 $y$ 축 위의 점이에요. 편도함수가 연속이므로 거기서 미분가능해요.",
       r"그 점에서 $f'=u_x+iv_x=8xy^3-18ix^2y^2=0$. 좌표축 위 어느 점의 근방에도 미분불가능한 점이 있으므로 해석적인 점은 없어요."],
  check=_c)


def _c():
    assert EQ((I - 1)/(1 + I), I)
    for kk in (-1, 0, 1, 2):
        zk = pi/4 + kk*pi
        assert EQ(exp(2*I*zk), I) and EQ(cos(zk) - sin(zk), 0)
P(id="F4-21", ch=17, sec="17.7", type="17-trans",
  src=r"Zill 17.7 심화 · 새 문제",
  q=r"복소수 범위에서 방정식 $\cos z=\sin z$ 의 해를 모두 구하고, 해가 모두 실수임을 보이시오.",
  hint=r"$\cos z=\frac{e^{iz}+e^{-iz}}2$, $\sin z=\frac{e^{iz}-e^{-iz}}{2i}$ 를 넣고 $e^{2iz}$ 에 관한 식으로 정리해요.",
  ans=r"$z=\dfrac\pi4+n\pi\ (n\in\mathbb Z)$ — 모두 실수",
  sol=[r"$i(e^{iz}+e^{-iz})=e^{iz}-e^{-iz}$ → $(1-i)e^{iz}=(1+i)e^{-iz}$ → $e^{2iz}=\frac{1+i}{1-i}=i$",
       r"$2iz=\ln i=i\left(\frac\pi2+2n\pi\right)$ → $z=\frac\pi4+n\pi$",
       r"$\ln i$ 의 실수부가 $\ln|i|=0$ 이라 $z$ 의 허수부도 $0$ → 모든 해가 실수"],
  check=_c)


def _c():
    for kk in (-1, 0, 1):
        assert NEAR(mp.tan(mp.pi/2 + kk*mp.pi + 1j*mp.log(3)/2), 2j)
    assert EQ((I + 2*I)/(I - 2*I), -3)
P(id="F4-22", ch=17, sec="17.8", type="17-trans",
  src=r"Zill 17.8 심화 · 새 문제",
  q=r"공식 $\tan^{-1}z=\dfrac i2\ln\dfrac{i+z}{i-z}$ 를 이용해 $\tan w=2i$ 를 만족하는 $w$ 를 모두 구하시오.",
  hint=r"$\frac{i+2i}{i-2i}=-3$ 이고 $\ln(-3)=\ln3+i(\pi+2n\pi)$ 예요.",
  ans=r"$w=\dfrac\pi2+n\pi+\dfrac i2\ln3\ \ (n\in\mathbb Z)$",
  sol=[r"$w=\frac i2\ln\frac{3i}{-i}=\frac i2\ln(-3)=\frac i2\left[\ln3+i(\pi+2n\pi)\right]$",
       r"$=-\frac{\pi}2-n\pi+\frac i2\ln3$, 정수 $n$ 을 다시 쓰면 $w=\frac\pi2+n\pi+\frac i2\ln3$",
       r"확인: $\tan\left(\frac\pi2+iy\right)=-\cot(iy)=i\coth y$, $\ y=\frac12\ln3$ 이면 $\coth y=\frac{\sqrt3+1/\sqrt3}{\sqrt3-1/\sqrt3}=2$"],
  check=_c)


def _c():
    for th0 in (0.0, 0.7, 1.3, 2.9):
        assert abs((3*mp.expj(th0))**2 + 4) >= 5 - 1e-12
    assert EQ(6*pi*R(1, 5), 6*pi/5)
    assert NEAR(contour(lambda w: 1/(w*w + 4), 0, 3), 0)
    assert EQ(residue(1/(z**2 + 4), z, 2*I) + residue(1/(z**2 + 4), z, -2*I), 0)
P(id="F4-23", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 심화 (ML 부등식) · 숫자 바꾼 문제",
  q=r"$C$ 가 양의 방향 원 $|z|=3$ 일 때 (a) ML 부등식으로 $\left|\displaystyle\oint_C\frac{dz}{z^2+4}\right|$ 의 상계를 구하고, (b) 실제 값을 구하시오.",
  hint=r"$|z|=3$ 위에서 $|z^2+4|\ge|z|^2-4=5$, 원의 길이 $L=6\pi$. (b) 는 부분분수로 두 특이점 $\pm2i$ 둘레의 적분을 더해요.",
  ans=r"(a) $\dfrac{6\pi}5$ 이하 $\quad$ (b) $0$",
  sol=[r"(a) $\left|\frac1{z^2+4}\right|\le\frac15=M$, $L=6\pi$ → $\left|\oint\right|\le ML=\frac{6\pi}5$",
       r"(b) $\frac{1}{z^2+4}=\frac{1}{4i}\left(\frac{1}{z-2i}-\frac{1}{z+2i}\right)$, 두 점 모두 원 안 → $\frac{1}{4i}(2\pi i-2\pi i)=0$ (상계 $\frac{6\pi}5$ 안에 있어요)"],
  check=_c)


def _c():
    tt = symbols('tt', real=True)
    assert EQ(integrate(I, (tt, 0, pi)), pi*I) and EQ(integrate(I, (tt, 0, -pi)), -pi*I)
    assert NEAR(contour(lambda w: 1/w, 0, 1), complex(2*pi*I))
P(id="F4-24", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 심화 · 새 문제",
  q=r"$\displaystyle\int_C\frac{dz}{z}$ 를 (a) $C_1$: 단위원의 위쪽 반 ($1$ 에서 $-1$ 로), (b) $C_2$: 단위원의 아래쪽 반 ($1$ 에서 $-1$ 로) 따라 각각 구하고, 두 값이 다른 이유를 쓰시오.",
  hint=r"$z=e^{it}$ 이면 $\frac{dz}{z}=i\,dt$. 위쪽은 $t:0\to\pi$, 아래쪽은 $t:0\to-\pi$.",
  ans=r"(a) $\pi i$ $\quad$ (b) $-\pi i$ — $\frac1z$ 는 원점을 둘러싼 영역(단순연결이 아님)에서만 해석적이라 경로 무관성이 성립하지 않아요",
  sol=[r"(a) $\int_0^\pi i\,dt=\pi i$, $\ $ (b) $\int_0^{-\pi}i\,dt=-\pi i$",
       r"두 경로를 이으면 원점을 감는 닫힌 경로이고 $\oint\frac{dz}z=2\pi i\ne0$. $\frac1z$ 는 원점에서 해석적이 아니고, 원점을 빼면 영역이 단순연결이 아니라 경로 무관성이 깨져요."],
  check=_c)


def _c():
    f = exp(I*pi*z)/(z**2 + 1)
    val = 2*pi*I*(residue(f, z, I) + residue(f, z, -I))
    assert EQ(val, -2*pi*sinh(pi))
    assert NEAR(contour(lambda w: mp.exp(1j*mp.pi*w)/(w*w + 1), 0, 2), complex(N(val, 30)))
P(id="F4-25", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 심화 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{e^{i\pi z}}{z^2+1}\,dz$ 를 구하시오.",
  hint=r"$\frac1{z^2+1}=\frac1{2i}\left(\frac1{z-i}-\frac1{z+i}\right)$ 로 나누고 코시 적분 공식을 두 번. $e^{i\pi(\pm i)}=e^{\mp\pi}$.",
  ans=r"$-2\pi\sinh\pi$",
  sol=[r"$\oint=\frac1{2i}\left[2\pi ie^{i\pi\cdot i}-2\pi ie^{i\pi(-i)}\right]=\pi\left(e^{-\pi}-e^{\pi}\right)$",
       r"$=-2\pi\cdot\frac{e^\pi-e^{-\pi}}2=-2\pi\sinh\pi$"],
  check=_c)


def _c():
    assert EQ(2*pi*I*diff(sin(z), z, 3).subs(z, 0)/6, -pi*I/3)
    assert NEAR(contour(lambda w: mp.sin(w)/w**4, 0, 1), complex(-pi*I/3))
P(id="F4-26", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 심화 · 새 문제",
  q=r"양의 방향 원 $|z|=1$ 에 대하여 $\displaystyle\oint\frac{\sin z}{z^4}\,dz$ 를 구하시오.",
  hint=r"$\frac{f(z)}{(z-0)^{3+1}}$ 꼴, $n=3$: $\oint=\frac{2\pi i}{3!}f'''(0)$, $f=\sin z$.",
  ans=r"$-\dfrac{\pi i}3$",
  sol=[r"$f(z)=\sin z$, $\ f'''(z)=-\cos z$, $\ f'''(0)=-1$",
       r"$\oint\frac{\sin z}{z^4}dz=\frac{2\pi i}{3!}(-1)=-\frac{\pi i}3$"],
  check=_c)


def _c():
    f = exp(z)/(z*(z - 1)**2)
    assert residue(f, z, 0) == 1 and residue(f, z, 1) == 0
    assert NEAR(contour(lambda w: mp.exp(w)/(w*(w - 1)**2), 0, 2), complex(2*pi*I))
P(id="F4-27", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 심화 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{e^z}{z(z-1)^2}\,dz$ 를 구하시오.",
  hint=r"두 특이점 $0,\ 1$ 을 각각 작은 원으로 감싸 나눠요. $z=0$ 에는 코시 적분 공식, $z=1$ 에는 $n=1$ 인 도함수 공식.",
  ans=r"$2\pi i$",
  sol=[r"$z=0$ 둘레: $\oint\frac{e^z/(z-1)^2}{z}dz=2\pi i\cdot\frac{e^0}{1}=2\pi i$",
       r"$z=1$ 둘레: $\oint\frac{e^z/z}{(z-1)^2}dz=2\pi i\frac{d}{dz}\frac{e^z}z\Big|_{z=1}=2\pi i\cdot\frac{e(1-1)}{1}=0$",
       r"합: $2\pi i+0=2\pi i$"],
  check=_c)


def _c():
    z0 = mp.mpf(3)
    assert abs(-mp.nsum(lambda kk: z0**(-kk - 3), [0, mp.inf]) - 1/(z0*z0*(1 - z0))) < 1e-12
    f = 1/(z**2*(1 - z))
    assert residue(f, z, 0) + residue(f, z, 1) == 0
    assert NEAR(contour(lambda w: 1/(w*w*(1 - w)), 0, 2), 0)
P(id="F4-28", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 심화 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z^2(1-z)}$ 을 $|z|>1$ 에서 로랑 급수로 전개하고, 이를 이용해 양의 방향 원 $|z|=2$ 위의 $\displaystyle\oint f(z)\,dz$ 를 구하시오.",
  hint=r"$|z|>1$ 이면 $\frac1{1-z}=-\frac1z\cdot\frac1{1-1/z}$. $|z|=2$ 는 이 고리 안의 닫힌 경로라 $\oint=2\pi i\,a_{-1}$.",
  ans=r"$f(z)=-\sum_{k=0}^\infty\dfrac1{z^{k+3}}$, $\ \oint_{|z|=2}f\,dz=0$",
  sol=[r"$f=\frac1{z^2}\cdot\left(-\frac1z\right)\sum_{k=0}^\infty\frac1{z^k}=-\frac1{z^3}-\frac1{z^4}-\cdots$",
       r"$\frac1z$ 항이 없으므로 $a_{-1}=0$ → $\oint_{|z|=2}f\,dz=0$ (유수 $\operatorname{Res}(f,0)=1$, $\operatorname{Res}(f,1)=-1$ 의 합과 같아요)"],
  check=_c)


def _c():
    w = symbols('w')
    ser = expand(series(cos(w), w, 0, 8).removeO().subs(w, 1/z)*z)
    assert ser.coeff(z, -1) == -R(1, 2) and ser.coeff(z, 1) == 1
    assert NEAR(contour(lambda q: q*mp.cos(1/q), 0, 1), complex(-pi*I))
P(id="F4-29", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 심화 · 새 문제",
  q=r"$f(z)=z\cos\dfrac1z$ 의 $0<|z|$ 에서의 로랑 급수를 쓰고, $z=0$ 의 특이점 종류와 양의 방향 원 $|z|=1$ 위의 $\displaystyle\oint f(z)\,dz$ 를 구하시오.",
  hint=r"$\cos w=1-\frac{w^2}{2!}+\frac{w^4}{4!}-\cdots$ 에 $w=\frac1z$ 를 넣고 $z$ 를 곱해요.",
  ans=r"$z-\dfrac{1}{2z}+\dfrac{1}{24z^3}-\cdots$, 본질적 특이점, $\ \oint=-\pi i$",
  sol=[r"$z\cos\frac1z=z\left(1-\frac1{2z^2}+\frac1{24z^4}-\cdots\right)=z-\frac1{2z}+\frac1{24z^3}-\cdots$",
       r"음의 거듭제곱 항이 끝없이 이어지므로 본질적 특이점",
       r"$a_{-1}=-\frac12$ → $\oint_{|z|=1}f\,dz=2\pi i\left(-\frac12\right)=-\pi i$"],
  check=_c)


def _c():
    g = z*exp(I*z)/(z**2 + 4)
    tot = 2*pi*I*residue(g, z, 2*I)
    assert EQ(im(expand(tot, complex=True)), pi*exp(-2)) and EQ(re(expand(tot, complex=True)), 0)
    v = 2*mp.quadosc(lambda q: q*mp.sin(q)/(q*q + 4), [0, mp.inf], omega=1)
    assert abs(v - mp.pi*mp.e**-2) < 1e-8
P(id="F4-30", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 심화 · 숫자 바꾼 문제",
  q=r"유수 정리를 이용해 $\displaystyle\int_{-\infty}^\infty\frac{x\sin x}{x^2+4}\,dx$ 를 구하시오.",
  hint=r"$\oint\frac{ze^{iz}}{z^2+4}dz$ 를 상반평면 반원으로 계산하고 허수부를 취해요. 분모·분자 차수 차가 $1$ 뿐이지만 $e^{iz}$ 가 곱해져 있어서 큰 반원 위 적분이 $0$ 으로 가요.",
  ans=r"$\dfrac{\pi}{e^2}$",
  sol=[r"상반평면 극점 $z=2i$: $\operatorname{Res}=\frac{2ie^{-2}}{4i}=\frac{e^{-2}}2$",
       r"$\int_{-\infty}^\infty\frac{xe^{ix}}{x^2+4}dx=2\pi i\cdot\frac{e^{-2}}2=\pi ie^{-2}$ ($e^{iz}$ 꼴이고 분모 차수가 $1$ 높아 $R\to\infty$ 에서 큰 반원 위 적분은 $0$)",
       r"허수부: $\int_{-\infty}^\infty\frac{x\sin x}{x^2+4}dx=\pi e^{-2}$"],
  check=_c)
