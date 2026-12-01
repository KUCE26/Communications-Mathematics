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
    a = symbols('a', positive=True)
    A = symbols('A', real=True)
    assert EQ(integrate(exp(-a*x**2)*exp(I*A*x), (x, -oo, oo)), sqrt(pi/a)*exp(-A**2/(4*a)))
P(id="F4-03", old="PB-2", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 · 옛 개념 정리 실전 2번",
  q=r"$\int_{-\infty}^\infty e^{-x^2}\,dx = \sqrt\pi$임을 이용하여 $f(x) = e^{-ax^2}$ ($a>0$)의 푸리에 변환 $\mathcal{F}\{f(x)\} = \int_{-\infty}^\infty e^{-ax^2}e^{i\alpha x}\,dx$를 구하시오.",
  hint=r"지수를 완전제곱 $-a\left(x-\frac{i\alpha}{2a}\right)^2-\frac{\alpha^2}{4a}$ 로 묶고, 평행이동한 적분이 $\sqrt{\pi/a}$ 임을 써요.",
  ans=r"$\mathcal F\{e^{-ax^2}\}=\sqrt{\dfrac\pi a}\,e^{-\alpha^2/(4a)}$",
  sol=[r"지수를 완전제곱식으로 묶으면 $-ax^2 + i\alpha x = -a\left(x - \frac{i\alpha}{2a}\right)^2 - \frac{\alpha^2}{4a}$.",
       r"코시 정리에 의해 평행이동 적분값이 보존되므로 $\int_{-\infty}^\infty e^{-au^2}\,du = \sqrt{\frac{\pi}{a}}$.",
       r"따라서 $\mathcal{F}\{e^{-ax^2}\} = \mathbf{\sqrt{\frac{\pi}{a}}\,e^{-\alpha^2/(4a)}}$."],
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
    z1, z2 = exp(I*pi/4), exp(3*I*pi/4)
    r1, r2 = 1/(4*z1**3), 1/(4*z2**3)
    assert EQ(r1, exp(-3*I*pi/4)/4) and EQ(r2, exp(-I*pi/4)/4)
    assert EQ(r1 + r2, -sqrt(2)*I/4)
    assert EQ(2*pi*I*(r1 + r2), pi/sqrt(2))
    assert EQ(integrate(1/(x**4 + 1), (x, 0, oo)), pi/(2*sqrt(2)))
P(id="F4-07", old="b19-3", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 · 옛 기말 문제 은행 b19-3",
  q=r"유수 정리를 이용하여 $\int_0^{\infty} \frac{dx}{x^4 + 1}$ 의 값을 구하시오.",
  hint=r"$\int_{-\infty}^\infty$ 를 상반평면 반원 경로로 구한 뒤 우함수라서 반으로 나눠요. 상반평면 극점은 $e^{i\pi/4},\ e^{i3\pi/4}$ 예요.",
  ans=r"$\dfrac{\pi}{2\sqrt2}$",
  sol=[r"$f(z) = \frac{1}{z^4 + 1}$ 의 상반평면($\text{Im}\,z > 0$) 극점은 $z_1 = e^{i\pi/4}$ 와 $z_2 = e^{i3\pi/4}$ 입니다.",
       r"$\text{Res}(f, e^{i\pi/4}) = \frac{1}{4(e^{i\pi/4})^3} = \frac{1}{4e^{i3\pi/4}} = \frac{1}{4}e^{-i3\pi/4}$.",
       r"$\text{Res}(f, e^{i3\pi/4}) = \frac{1}{4(e^{i3\pi/4})^3} = \frac{1}{4e^{i9\pi/4}} = \frac{1}{4}e^{-i\pi/4}$.",
       r"두 유수의 합은 $\frac{1}{4}\left(-\frac{1}{\sqrt{2}} - \frac{i}{\sqrt{2}}\right) + \frac{1}{4}\left(\frac{1}{\sqrt{2}} - \frac{i}{\sqrt{2}}\right) = -\frac{\sqrt{2}}{4}i$ 이므로 $\int_{-\infty}^{\infty}\frac{dx}{x^4+1} = 2\pi i \cdot \left(-\frac{\sqrt{2}}{4}i\right) = \frac{\pi}{\sqrt{2}}$, 따라서 $\int_0^{\infty}\frac{dx}{x^4+1} = \frac{\pi}{2\sqrt{2}}$ 입니다."],
  check=_c)


def _c():
    g = exp(I*z)/(z*(z**2 - 2*z + 2))
    tot = 2*pi*I*residue(g, z, 1 + I) + pi*I*residue(g, z, 0)
    want = pi/2*(1 + exp(-1)*(sin(1) - cos(1)))
    assert EQ(im(expand(tot, complex=True)), want)
    f = lambda q: mp.sin(q)/(q*(q*q - 2*q + 2)) if q != 0 else mp.mpf(1)/2
    num = mp.quadosc(f, [-mp.inf, 0], omega=1) + mp.quadosc(f, [0, mp.inf], omega=1)
    assert abs(num - complex(N(want, 30)).real) < 1e-9
P(id="F4-08", old="ex19-2", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 · 옛 개념 정리 예상 문제 19-2",
  q=r"우회 경로(Indented contour)를 이용하여 다음 코시 주값(Cauchy Principal Value)을 구하시오.<br> $$\text{P.V.} \int_{-\infty}^{\infty} \frac{\sin x}{x(x^2 - 2x + 2)}\,dx$$",
  hint=r"$g(z)=\frac{e^{iz}}{z(z^2-2z+2)}$ 로 두고, 상반평면 극점 $1+i$ 는 $2\pi i\operatorname{Res}$, 실축 위 극점 $0$ 은 $\pi i\operatorname{Res}$ 로 더한 뒤 허수부를 취해요.",
  ans=r"$\dfrac{\pi}{2}\left\{1+e^{-1}(\sin1-\cos1)\right\}$",
  sol=[r"복소함수 $g(z) = \frac{e^{iz}}{z(z^2 - 2z + 2)} = \frac{e^{iz}}{z(z - (1+i))(z - (1-i))}$로 둡니다.",
       r"① 상반평면($\text{Im}\,z > 0$) 내부 극점: $z = 1+i$.",
       r"$\text{Res}(g, 1+i) = \frac{e^{i(1+i)}}{(1+i)(2i)} = \frac{e^{-1+i}}{-2+2i} = -\frac{e^{-1+i}(1+i)}{4}$.",
       r"② 실축 위 단순극점: $z = 0$.",
       r"$\text{Res}(g, 0) = \frac{e^0}{2} = \frac{1}{2}$.",
       r"③ 주값 공식 적용: $\text{P.V.}\int_{-\infty}^\infty g(x)\,dx = 2\pi i\,\text{Res}(g, 1+i) + \pi i\,\text{Res}(g, 0)$",
       r"$= -\frac{\pi i}{2}(1+i)e^{-1}(\cos 1 + i\sin 1) + \frac{\pi i}{2}$.",
       r"양변의 허수부($\text{Im}$)를 취하면: $\mathbf{\frac{\pi}{2}\big\{1 + e^{-1}(\sin 1 - \cos 1)\big\}}$."],
  check=_c)
