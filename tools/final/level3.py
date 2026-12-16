"""기말고사 문제 은행 3단계 · 응용 — 옛 final/bank.html·final/concepts.html 에서 옮긴 문제.

문제 문장과 풀이는 옮기기만 했고, 정답 검산에서 틀린 곳만 고쳤어요(PR 설명의 「고친 내용」 표).
"""
from lib import *  # noqa: F401,F403


def _c():
    c1, c2 = R(3), R(-5)
    assert integrate(c1*sin(x)*c2*sin(2*x), (x, 0, pi)) == 0          # 상수배를 해도 내적은 c_m c_n (φ_m, φ_n) = 0
P(id="F3-01", old="TF-8", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 · 직교집합의 정의 · 숫자 바꾼 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$\{\phi_1, \phi_2, \dots\}$ 가 구간 $[a,b]$ 에서 직교집합이면, 각 함수에 $0$ 이 아닌 상수 $c_n$ 을 곱한 $\{c_1\phi_1, c_2\phi_2, \dots\}$ 도 $[a,b]$ 에서 직교집합이다.",
  hint=r"$m\ne n$ 일 때 $(c_m\phi_m, c_n\phi_n)$ 을 내적의 성질로 정리해 봐요.",
  ans=r"참 (T)",
  sol=[r"$m\ne n$ 이면 $(c_m\phi_m,c_n\phi_n)=\int_a^bc_mc_n\phi_m\phi_n\,dx=c_mc_n(\phi_m,\phi_n)=0$ 이므로 여전히 직교해요.",
       r"$c_n\ne0$ 이라 함수가 $0$ 이 되지도 않아요. 정규화($c_n=\frac{1}{\|\phi_n\|}$)도 이 성질의 한 경우예요."],
  check=_c)


def _c():
    m = symbols('m', integer=True, positive=True)
    bm = (integrate(-sin(m*x), (x, -pi, 0)) + integrate(sin(m*x), (x, 0, pi)))/pi
    assert EQ(bm - 2*(1 - (-1)**m)/(m*pi), 0)
    assert (1 + (-1))/2 == 0                      # x = 0, ±π 에서 좌·우극한의 평균
    assert all(sin(j*0) == 0 and sin(j*pi) == 0 for j in range(1, 8))   # 급수의 각 항도 0
P(id="F3-02", old="b12-3", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 · 옛 기말 문제 은행 b12-3",
  q=r"주기 $2\pi$ 인 함수 $f(x)$ 가 $-\pi < x < 0$ 에서 $-1$, $0 < x < \pi$ 에서 $1$ 일 때, 푸리에 급수가 $x = 0, \pm\pi$ 에서 수렴하는 값을 각각 구하시오.",
  hint=r"디리클레 정리: 불연속점에서는 좌극한과 우극한의 평균으로 수렴해요. $x=\pm\pi$ 는 주기 확장한 그림에서 봐요.",
  ans=r"$x=0$ 에서 $0$, $x=\pm\pi$ 에서 $0$",
  sol=[r"디리클레 정리에 따라 각 점에서의 급수 합은 좌·우극한의 평균 $\frac{f(x^+)+f(x^-)}{2}$ 입니다.",
       r"• $x = 0$: $\frac{1 + (-1)}{2} = 0$.",
       r"• $x = \pm\pi$ (주기 $2\pi$이므로 $x=-\pi^-$ 는 $x=\pi^-$ 와 같고, $x=\pi^+$ 는 $x=-\pi^+$ 와 같음): $\frac{1 + (-1)}{2} = 0$."],
  check=_c)


def _c():
    for a0, x0 in ((2, mp.mpf('1.5')), (1, mp.mpf('0.7'))):
        val = mp.quadosc(lambda A: mp.cos(A*x0)/(a0**2 + A**2), [0, mp.inf], omega=x0)
        assert abs(val - mp.pi/(2*a0)*mp.e**(-a0*x0)) < 1e-10
P(id="F3-03", old="b15-2", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 · 옛 기말 문제 은행 b15-2 (개념 정리 예상 문제 15-1)",
  q=r"앞 문항의 결과를 바탕으로 $x > 0, a > 0$ 일 때 이상적분 $\int_0^{\infty} \frac{\cos(\alpha x)}{a^2+\alpha^2}\,d\alpha$ 를 구하시오.",
  hint=r"코사인 역변환 $f(x)=\frac2\pi\int_0^\infty\mathcal F_c\{f\}\cos\alpha x\,d\alpha$ 에 $\mathcal F_c\{e^{-ax}\}=\frac{a}{a^2+\alpha^2}$ 를 넣어요.",
  ans=r"$\dfrac{\pi}{2a}e^{-ax}$",
  sol=[r"코사인 역변환 공식 $e^{-ax} = \frac{2}{\pi}\int_0^{\infty} \mathcal{F}_c\{f\}\cos(\alpha x)\,d\alpha = \frac{2}{\pi}\int_0^{\infty} \frac{a}{a^2+\alpha^2}\cos(\alpha x)\,d\alpha$ 에서 양변을 $a$ 로 나누면",
       r"$$\int_0^{\infty} \frac{\cos(\alpha x)}{a^2+\alpha^2}\,d\alpha = \frac{\pi}{2a}e^{-ax}$$"],
  check=_c)


def _c():
    u, v = xr**2 + yr**2, sympify(0)                      # 반례 |z|^2: 원점에서만 C-R 성립
    assert solve([diff(u, xr) - diff(v, yr), diff(u, yr) + diff(v, xr)], [xr, yr]) == {xr: 0, yr: 0}
P(id="F3-04", old="TF-1", ch=17, sec="17.4", type="17-cr",
  src=r"Zill 17.4 · 해석성의 정의 · 숫자 바꾼 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>함수 $f$ 가 한 점 $z_0$ 에서 미분가능하면 $f$ 는 $z_0$ 에서 해석적(analytic)이다.",
  hint=r"해석성의 정의(그 점의 근방 전체에서 미분가능)와 비교하고, 한 점에서만 미분가능한 함수를 떠올려 봐요.",
  ans=r"거짓 (F)",
  sol=[r"$z_0$ 에서 해석적이려면 $z_0$ 의 어떤 근방의 모든 점에서 미분가능해야 해요. 한 점에서의 미분가능성만으로는 부족해요.",
       r"반례: $f(z)=|z|^2$ 은 $u=x^2+y^2$, $v=0$ 이라 C-R 방정식이 원점에서만 성립해요. $z=0$ 에서 미분가능하지만 해석적인 점은 없어요."],
  check=_c)


def _c():
    u = exp(xr)*(xr*cos(yr) - yr*sin(yr))
    v = exp(xr)*(yr*cos(yr) + xr*sin(yr))
    assert EQ(diff(u, xr, 2) + diff(u, yr, 2), 0)
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
    w = (xr + I*yr)*exp(xr + I*yr)
    assert EQ(expand(w, complex=True) - (u + I*v), 0) and (u + I*v).subs({xr: 0, yr: 0}) == 0
P(id="F3-05", old="b17-3", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 · 옛 기말 문제 은행 b17-3 (개념 정리 실전 3번과 같은 문제)",
  q=r"$u(x,y) = e^x(x\cos y - y\sin y)$ 가 조화함수임을 보이고, $f(0)=0$ 인 해석함수 $f(z) = u+iv$ 를 구하시오.",
  hint=r"$u_{xx}+u_{yy}=0$ 을 확인한 뒤, $v_y=u_x$ 를 $y$ 로 적분하고 $v_x=-u_y$ 로 $h(x)$ 를 정해요.",
  ans=r"$f(z)=ze^z$",
  sol=[r"$u_x = e^x(x\cos y - y\sin y + \cos y)$, $u_y = e^x(-x\sin y - \sin y - y\cos y)$.",
       r"C-R 방정식 $v_y = u_x$ 를 $y$ 로 적분하면 $v(x,y) = e^x(y\cos y + x\sin y) + h(x)$.",
       r"$v_x = e^x(y\cos y + x\sin y + \sin y) + h'(x) = -u_y$ 에서 $h'(x) = 0$, $f(0)=0$ 이므로 $h(x)=0$.",
       r"정리하면 $f(z) = e^x[(x+iy)(\cos y + i\sin y)] = z e^z$ 입니다."],
  check=_c)


def _c():
    u = exp(-yr)*sin(xr)
    assert EQ(diff(u, xr, 2) + diff(u, yr, 2), 0)
P(id="F3-06", old="TF-3", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 · 조화함수의 정의 · 숫자 바꾼 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>실함수 $u(x,y) = e^{-y}\sin x$ 는 모든 점에서 조화함수(harmonic function)이다.",
  hint=r"$u_{xx}+u_{yy}$ 를 직접 계산하거나, 전해석함수 $e^{iz}$ 의 허수부와 비교해요.",
  ans=r"참 (T)",
  sol=[r"$u_{xx}=-e^{-y}\sin x$, $u_{yy}=e^{-y}\sin x$ → $u_{xx}+u_{yy}=0$ 이고 2계 편도함수가 연속이에요.",
       r"실제로 $e^{iz}=e^{-y}(\cos x+i\sin x)$ 의 허수부라서 조화함수예요."],
  check=_c)


def _c():
    assert log(-1) == pi*I and (log(-1)).conjugate() == -pi*I     # 반례 z=-1
    assert EQ(log(1 - I) - (log(1 + I)).conjugate(), 0)            # 음의 실수축 밖에서는 성립
P(id="F3-07", old="TF-2", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 · 로그의 주값 · 숫자 바꾼 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$0$이 아닌 임의의 복소수 $z$에 대해 $\operatorname{Ln}\bar z = \overline{\operatorname{Ln}z}$ 가 항상 성립한다.",
  hint=r"$z=-1$ 처럼 $\operatorname{Arg}z=\pi$ 인 음의 실수를 넣어 봐요. 주편각의 범위는 $-\pi<\operatorname{Arg}z\le\pi$ 예요.",
  ans=r"거짓 (F)",
  sol=[r"$\operatorname{Ln}z=\ln|z|+i\operatorname{Arg}z$ 이고 $|\bar z|=|z|$ 이므로, 성립하려면 $\operatorname{Arg}\bar z=-\operatorname{Arg}z$ 여야 해요.",
       r"음의 실수에서는 깨져요. 반례 $z=-1$: $\operatorname{Ln}\bar z=\operatorname{Ln}(-1)=\pi i$ 이지만 $\overline{\operatorname{Ln}(-1)}=-\pi i$. (음의 실수축 밖에서는 성립해요.)"],
  check=_c)


def _c():
    T = 5 + 2*sqrt(6)
    assert EQ(T*(5 - 2*sqrt(6)), 1)
    for sg in (1, -1):
        for nn in (-1, 0, 2):
            assert EQ(cos(2*nn*pi + sg*I*log(T)), 5)
P(id="F3-08", old="b17-4", ch=17, sec="17.7", type="17-trans",
  src=r"Zill 17.7 · 옛 기말 문제 은행 b17-4 · 숫자 바꾼 문제",
  q=r"방정식 $\cos z = 5$ 를 만족하는 모든 복소수 $z$ 를 구하시오.",
  hint=r"$\cos z=\frac{e^{iz}+e^{-iz}}{2}$ 에서 $t=e^{iz}$ 로 두면 $t^2-10t+1=0$ 이에요.",
  ans=r"$z=2n\pi\pm i\ln(5+2\sqrt{6})\ (n\in\mathbb Z)$",
  sol=[r"$\frac{e^{iz}+e^{-iz}}{2} = 5 \implies (e^{iz})^2 - 10(e^{iz}) + 1 = 0$.",
       r"$e^{iz} = 5 \pm 2\sqrt{6}$ (두 근의 곱이 $1$ 이므로 서로 역수 관계).",
       r"$iz = \ln(5 \pm 2\sqrt{6}) + 2n\pi i \implies z = 2n\pi \mp i\ln(5 + 2\sqrt{6})$ ($n \in \mathbb{Z}$), 부호 정리 시 $z = 2n\pi \pm i\ln(5 + 2\sqrt{6})$ 입니다."],
  check=_c)


P(id="F3-09", old="TF-4", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 · 옛 개념 정리 참·거짓 TF-4",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>영역 $D$에서 연속인 함수 $f$가 역도함수 $F$를 가지면, $D$가 단순연결영역이 아니더라도 $\int_C f(z)\,dz$는 경로에 무관하다.",
  hint=r"복소 선적분의 기본정리가 쓰는 조건(연속 · 역도함수 존재)에 단순연결이 들어가는지 확인해요.",
  ans=r"참 (T)",
  sol=[r"복소 선적분의 기본정리는 일반 영역 + 연속 + 역도함수 존재만으로 성립함."],
  check=SKIP("정리의 조건을 묻는 판별 문제라 기호 계산으로 확인할 것이 없어요"))


def _c():
    f = exp(2*z)/(z - 5)
    assert EQ(diff(f, z, 2) - exp(2*z)*(4*z**2 - 44*z + 122)/(z - 5)**3, 0)
    val = pi*I*diff(f, z, 2).subs(z, 1)
    assert EQ(val, -R(41, 32)*pi*E**2*I)
    assert NEAR(contour(lambda w: mp.exp(2*w)/((w - 1)**3*(w - 5)), 0, 2), complex(val))
P(id="F3-10", old="b18-3", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 · 옛 기말 문제 은행 b18-3 (개념 정리 예상 문제 18-1(b)와 같은 문제)",
  q=r"반시계 방향 원 $|z| = 2$ 위에서 $\oint_{|z|=2} \frac{e^{2z}}{(z-1)^3(z-5)}\,dz$ 를 계산하시오.",
  hint=r"원 밖의 특이점 $z=5$ 는 $f(z)=\frac{e^{2z}}{z-5}$ 로 분자에 올리고, $(z-1)^3$ 이므로 $n=2$ 인 고계 도함수 공식을 써요.",
  ans=r"$-\dfrac{41}{32}\pi e^2 i$",
  sol=[r"$z=5$ 는 $|z|=2$ 외부이므로 $f(z) = \frac{e^{2z}}{z-5}$ 로 두면 $|z|=2$ 내부에서 해석적입니다. $z_0 = 1$ ($n=2$, 분모 $(z-1)^{2+1}$)에 고계 도함수 공식을 적용하면",
       r"$$\oint_{|z|=2} \frac{f(z)}{(z-1)^3}\,dz = \frac{2\pi i}{2!} f''(1) = \pi i f''(1)$$",
       r"$f'(z) = \frac{e^{2z}(2z-11)}{(z-5)^2}$, $f''(z) = \frac{e^{2z}(4z^2 - 44z + 122)}{(z-5)^3}$ 이므로 $f''(1) = \frac{e^2(4 - 44 + 122)}{(-4)^3} = -\frac{41}{32}e^2$.",
       r"따라서 적분값은 $\pi i\cdot\left(-\frac{41}{32}e^2\right) = -\frac{41}{32}\pi e^2 i$ 예요."],
  check=_c)


def _c():
    f = exp(z)/(z**2*(z - 1))
    s = series(f, z, 0, 1).removeO()
    assert EQ(s.coeff(z, -2), -1) and EQ(s.coeff(z, -1), -2) and EQ(s.coeff(z, -3), 0)
    assert EQ(s.coeff(z, 0), -R(5, 2))
P(id="F3-11", old="TF-6", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 · 로랑 급수의 주부 · 숫자 바꾼 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>함수 $f(z) = \dfrac{e^z}{z^2(z-1)}$를 $0 < |z| < 1$에서 로랑 급수로 전개하면 주부(principal part)는 항이 정확히 두 개다.",
  hint=r"$\frac{e^z}{z-1}=-e^z\cdot\frac{1}{1-z}$ 의 매클로린 급수를 처음 몇 항만 구한 뒤 $z^2$ 으로 나눠요.",
  ans=r"참 (T)",
  sol=[r"$\frac{e^z}{1-z}=\left(1+z+\frac{z^2}{2}+\cdots\right)(1+z+z^2+\cdots)=1+2z+\frac52z^2+\cdots$",
       r"$f(z)=-\frac{1}{z^2}\cdot\frac{e^z}{1-z}=-\frac{1}{z^2}-\frac{2}{z}-\frac52-\cdots$ → 주부는 $-\frac1{z^2}-\frac2z$ 두 항이고, 해석부도 있어요."],
  check=_c)


def _c():
    g = (z**2 - 1)/(z - 1)**2
    assert EQ(g - (z + 1)/(z - 1), 0)
    assert residue(g, z, 1) == 2 and limit((z - 1)*g, z, 1) == 2
P(id="F3-12", old="b19-2", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 · 옛 기말 문제 은행 b19-2",
  q=r"$g(z) = \frac{z^2 - 1}{(z - 1)^2}$ 의 $z = 1$ 에서 특이점 종류와 유수 $\text{Res}(g, 1)$ 를 구하시오.",
  hint=r"분자도 $z=1$ 에서 $0$ 이에요. 공통 인수 $(z-1)$ 을 먼저 약분하고 극점의 차수를 정해요.",
  ans=r"1차 극점, $\operatorname{Res}(g,1)=2$",
  sol=[r"$g(z) = \frac{(z-1)(z+1)}{(z-1)^2} = \frac{z+1}{z-1}$ 로 분자·분모의 $(z-1)$ 인수가 1차씩 상쇄됩니다.",
       r"따라서 $z=1$ 은 <b>1차 극점(simple pole)</b>이며, $\text{Res}(g, 1) = \lim_{z\to 1}(z-1)\frac{z+1}{z-1} = 2$ 입니다."],
  check=_c)


def _c():
    f = sin(z)**2/z**3
    assert limit(z*f, z, 0) == 1                           # 1차 극점 (3차가 아님)
    assert limit(z**2*f, z, 0) == 0
P(id="F3-13", old="TF-5", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 · 극점의 차수 · 숫자 바꾼 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>함수 $f(z) = \dfrac{\sin^2 z}{z^3}$에 대하여 $z = 0$는 차수(order)가 $3$인 극점(pole)이다.",
  hint=r"분자 $\sin^2z$ 가 $z=0$ 에서 몇 차 영점인지 먼저 세요.",
  ans=r"거짓 (F)",
  sol=[r"분자 $\sin^2 z$가 $z=0$에서 2차 영점이므로 분모의 3차 영점과 약분되어 <b>1차 극점(simple pole)</b>이 됨.",
       r"실제로 $\frac{\sin^2z}{z^3}=\frac{z^2-\frac{z^4}{3}+\cdots}{z^3}=\frac1z-\frac z3+\cdots$"],
  check=_c)


P(id="F3-14", old="TF-7", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 · 우회 경로 · 숫자 바꾼 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>코시 주값 $\displaystyle\text{P.V.}\int_{-\infty}^{\infty} \frac{x \sin 2x}{(x-1)(x+3)}\,dx$ 는 우회 경로와 유수 정리를 이용해 계산할 수 있다.",
  hint=r"분모와 분자의 차수 차이($e^{i\alpha z}$ 꼴은 분모 차수가 $1$ 만 높아도 큰 반원 위 적분이 $0$ 으로 가요)와, 실축 위 극점이 단순극점인지 봐요.",
  ans=r"참 (T)",
  sol=[r"$f(z)=\frac{ze^{2iz}}{(z-1)(z+3)}$ 로 두면 분모 차수(2) $-$ 분자 차수(1) $=1$ 이고 $\alpha=2>0$ 이라 큰 반원 위 적분이 $0$ 으로 가요.",
       r"실축 위의 $z=1,\ -3$ 은 단순극점이라 작은 반원으로 우회하면 각각 $\pi i\operatorname{Res}$ 만큼 더해져요. 마지막에 허수부를 취하면 돼요."],
  check=SKIP("계산 방법을 쓸 수 있는지 묻는 판별 문제라 기호 계산으로 확인할 것이 없어요"))


# ════════════════════════════════════════════════════════════════════
# 3단계 추가 문제 (F3-15 ~ F3-30) — 교재(Zill) 연습문제 수준의 여러 단계 문제
# ════════════════════════════════════════════════════════════════════

def _c():
    c = symbols('c')
    assert solve(integrate(x + c, (x, 0, 2)), c) == [-1]
    assert EQ(sqrt(integrate((x - 1)**2, (x, 0, 2))), sqrt(6)/3)
P(id="F3-15", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 연습문제 유형 · 새 문제",
  q=r"구간 $[0,2]$ 에서 $f_1(x)=1$ 과 $f_2(x)=x+c$ 가 직교하도록 상수 $c$ 를 정하고, 그때 $\|f_2\|$ 를 구하시오.",
  hint=r"$(f_1,f_2)=\int_0^2(x+c)\,dx=0$ 을 풀어요. 노름은 $\sqrt{\int_0^2f_2^2\,dx}$.",
  ans=r"$c=-1$, $\ \|f_2\|=\dfrac{\sqrt6}{3}$",
  sol=[r"$\int_0^2(x+c)\,dx=2+2c=0$ → $c=-1$",
       r"$\|x-1\|^2=\int_0^2(x-1)^2dx=\left[\frac{(x-1)^3}3\right]_0^2=\frac23$ → $\|f_2\|=\sqrt{\frac23}=\frac{\sqrt6}3$"],
  check=_c)


def _c():
    assert EQ(integrate(pi - 2*x, (x, -pi, pi))/pi, 2*pi)
    assert integrate((pi - 2*x)*cos(nn*x), (x, -pi, pi)) == 0
    assert EQ(integrate((pi - 2*x)*sin(nn*x), (x, -pi, pi))/pi, 4*(-1)**nn/nn)
    assert EQ(Sum((-1)**k/(2*k + 1), (k, 0, oo)).doit(), pi/4)
P(id="F3-16", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 연습문제 유형 · 숫자 바꾼 문제",
  q=r"$f(x)=\pi-2x\ (-\pi<x<\pi)$ 의 푸리에 급수를 구하시오. 또 (a) 급수가 $x=\pi$ 에서 수렴하는 값과 (b) $x=\frac\pi2$ 를 대입해 얻는 $\displaystyle\sum_{k=0}^\infty\frac{(-1)^k}{2k+1}$ 의 값을 구하시오.",
  hint=r"$\pi-2x$ 에서 $\pi$ 는 상수항, $-2x$ 는 기함수 부분이에요. $x=\pi$ 는 주기 확장의 불연속점이에요.",
  ans=r"$\pi-2x\sim\pi+4\sum_{n=1}^\infty\dfrac{(-1)^{n}}{n}\sin nx$, $\ $ (a) $\pi$ $\ $ (b) $\dfrac\pi4$",
  sol=[r"$a_0=\frac1\pi\int_{-\pi}^\pi(\pi-2x)dx=2\pi$ → 상수항 $\pi$, $\ a_n=0$, $\ b_n=\frac1\pi\int_{-\pi}^\pi(-2x)\sin nx\,dx=-2\cdot\frac{2(-1)^{n+1}}{n}=\frac{4(-1)^n}{n}$",
       r"(a) $x=\pi$: $\frac{f(\pi^-)+f(-\pi^+)}{2}=\frac{-\pi+3\pi}{2}=\pi$",
       r"(b) $x=\frac\pi2$: $f=0$, $n=2k+1$ 에서 $(-1)^n\sin\frac{n\pi}{2}=-(-1)^k$ 이므로 $0=\pi-4\left(1-\frac13+\frac15-\cdots\right)$ → $\sum_{k=0}^\infty\frac{(-1)^k}{2k+1}=\frac\pi4$"],
  check=_c)


def _c():
    assert EQ(2/pi*integrate(x*(pi - x), (x, 0, pi)), pi**2/3)
    assert EQ(2/pi*integrate(x*(pi - x)*cos(nn*x), (x, 0, pi)), -2*(1 + (-1)**nn)/nn**2)
    assert EQ(Sum(1/k**2, (k, 1, oo)).doit(), pi**2/6)
P(id="F3-17", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=x(\pi-x)\ (0<x<\pi)$ 를 푸리에 코사인 급수로 전개하고, $x=0$ 을 대입해 $\displaystyle\sum_{k=1}^\infty\frac{1}{k^2}$ 을 구하시오.",
  hint=r"$a_n=\frac2\pi\int_0^\pi x(\pi-x)\cos nx\,dx$ 는 홀수 $n$ 에서 $0$ 이에요. 우함수 확장은 $x=0$ 에서 연속이에요.",
  ans=r"$x(\pi-x)\sim\dfrac{\pi^2}6-\sum_{k=1}^\infty\dfrac{\cos2kx}{k^2}$, $\ \sum\dfrac1{k^2}=\dfrac{\pi^2}6$",
  sol=[r"$a_0=\frac2\pi\int_0^\pi x(\pi-x)dx=\frac{\pi^2}3$ → 상수항 $\frac{\pi^2}6$",
       r"$a_n=-\frac{2(1+(-1)^n)}{n^2}$: 홀수 $n$ 은 $0$, $n=2k$ 이면 $-\frac{4}{4k^2}=-\frac1{k^2}$",
       r"$x=0$: $0=\frac{\pi^2}6-\sum\frac1{k^2}$ → $\sum_{k=1}^\infty\frac1{k^2}=\frac{\pi^2}6$"],
  check=_c)


def _c():
    assert integrate(cos(x)*sin(x), (x, 0, pi)) == 0
    for m in range(2, 8):
        assert EQ(2/pi*integrate(cos(x)*sin(m*x), (x, 0, pi)), 2*m*(1 + (-1)**m)/(pi*(m**2 - 1)))
P(id="F3-18", ch=12, sec="12.3", type="12-half",
  src=r"Zill 12.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\cos x\ (0<x<\pi)$ 를 푸리에 사인 급수로 전개하시오.",
  hint=r"$b_n=\frac2\pi\int_0^\pi\cos x\sin nx\,dx$, 곱을 합으로: $\cos x\sin nx=\frac12[\sin(n+1)x+\sin(n-1)x]$. $n=1$ 은 따로 계산해요.",
  ans=r"$\cos x\sim\dfrac8\pi\sum_{k=1}^\infty\dfrac{k\sin2kx}{4k^2-1}$",
  sol=[r"$n=1$: $b_1=\frac2\pi\int_0^\pi\cos x\sin x\,dx=0$",
       r"$n\ge2$: $b_n=\frac1\pi\left[\frac{1-\cos(n+1)\pi}{n+1}+\frac{1-\cos(n-1)\pi}{n-1}\right]=\frac{2n(1+(-1)^n)}{\pi(n^2-1)}$",
       r"홀수 $n$ 은 $0$, $n=2k$ 이면 $b_{2k}=\frac{8k}{\pi(4k^2-1)}$"],
  check=_c)


def _c():
    assert EQ(2*integrate(sin(A*x), (x, 0, 1)), 2*(1 - cos(A))/A)
    v = mp.quadosc(lambda a: (1 - mp.cos(a))*mp.sin(a)/a, [0, mp.inf], period=2*mp.pi)
    assert abs(v - mp.pi/4) < 1e-9
P(id="F3-19", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}-1,&-1<x<0\\1,&0<x<1\\0,&|x|>1\end{cases}$ 의 푸리에 적분 표현을 구하고, $x=1$ 에서의 수렴값을 이용해 $\displaystyle\int_0^\infty\frac{(1-\cos\alpha)\sin\alpha}{\alpha}\,d\alpha$ 를 구하시오.",
  hint=r"기함수라 $A(\alpha)=0$, $B(\alpha)=2\int_0^1\sin\alpha x\,dx$. $x=1$ 은 불연속점이라 평균 $\frac{1+0}{2}$ 으로 수렴해요.",
  ans=r"$f(x)=\dfrac2\pi\displaystyle\int_0^\infty\frac{1-\cos\alpha}{\alpha}\sin\alpha x\,d\alpha$, $\ $ 적분값 $\dfrac\pi4$",
  sol=[r"$B(\alpha)=2\int_0^1\sin\alpha x\,dx=\frac{2(1-\cos\alpha)}{\alpha}$ → $f(x)=\frac1\pi\int_0^\infty B(\alpha)\sin\alpha x\,d\alpha$",
       r"$x=1$: $\frac12=\frac2\pi\int_0^\infty\frac{(1-\cos\alpha)\sin\alpha}{\alpha}d\alpha$ → $\frac\pi4$"],
  check=_c)


def _c():
    assert EQ(integrate((1 - x**2)*cos(A*x), (x, -1, 1)), 4*(sin(A) - A*cos(A))/A**3)
    g = lambda a: mp.mpf(1)/3 - a*a/30 if a < mp.mpf('1e-3') else (mp.sin(a) - a*mp.cos(a))/a**3
    v = mp.quad(g, [0, 1, 4]) + mp.quadosc(g, [4, mp.inf], period=2*mp.pi)
    assert abs(v - mp.pi/4) < 1e-8
P(id="F3-20", ch=15, sec="15.3", type="15-fint",
  src=r"Zill 15.3 연습문제 유형 · 새 문제",
  q=r"$f(x)=\begin{cases}1-x^2,&|x|<1\\0,&|x|>1\end{cases}$ 의 푸리에 적분 표현을 구하고, 이를 이용해 $\displaystyle\int_0^\infty\frac{\sin\alpha-\alpha\cos\alpha}{\alpha^3}\,d\alpha$ 를 구하시오.",
  hint=r"우함수라 $A(\alpha)=\int_{-1}^1(1-x^2)\cos\alpha x\,dx$ (부분적분 두 번). $f$ 는 $x=0$ 에서 연속이고 $f(0)=1$ 이에요.",
  ans=r"$f(x)=\dfrac4\pi\displaystyle\int_0^\infty\frac{\sin\alpha-\alpha\cos\alpha}{\alpha^3}\cos\alpha x\,d\alpha$, $\ $ 적분값 $\dfrac\pi4$",
  sol=[r"$A(\alpha)=2\int_0^1(1-x^2)\cos\alpha x\,dx=\frac{4(\sin\alpha-\alpha\cos\alpha)}{\alpha^3}$, $\ B(\alpha)=0$",
       r"$f(x)=\frac1\pi\int_0^\infty A(\alpha)\cos\alpha x\,d\alpha$",
       r"$x=0$: $1=\frac4\pi\int_0^\infty\frac{\sin\alpha-\alpha\cos\alpha}{\alpha^3}d\alpha$ → $\frac\pi4$"],
  check=_c)


def _c():
    assert EQ(integrate(cos(A*x)/(1 + x**2), (x, 0, oo)), pi*exp(-A)/2)
    assert EQ(integrate(exp(-x)*cos(A*x), (x, 0, oo), conds='none'), 1/(1 + A**2))
P(id="F3-21", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연습문제 유형 · 새 문제",
  q=r"$\mathcal F_c\{e^{-x}\}=\dfrac{1}{1+\alpha^2}$ 과 코사인 역변환 식을 이용해 $\mathcal F_c\left\{\dfrac{1}{1+x^2}\right\}$ 를 구하시오. ($\alpha>0$)",
  hint=r"역변환 $e^{-x}=\frac2\pi\int_0^\infty\frac{\cos\alpha x}{1+\alpha^2}d\alpha$ 에서 문자 $x$ 와 $\alpha$ 의 역할을 바꿔 읽어요.",
  ans=r"$\mathcal F_c\left\{\dfrac1{1+x^2}\right\}=\dfrac\pi2e^{-\alpha}$",
  sol=[r"$e^{-x}=\frac2\pi\int_0^\infty\frac{\cos\alpha x}{1+\alpha^2}d\alpha$ → $\int_0^\infty\frac{\cos\alpha x}{1+\alpha^2}d\alpha=\frac\pi2e^{-x}\ (x>0)$",
       r"적분 변수와 매개변수의 이름을 바꾸면 $\int_0^\infty\frac{\cos\alpha x}{1+x^2}dx=\frac\pi2e^{-\alpha}$, 즉 $\mathcal F_c\left\{\frac1{1+x^2}\right\}=\frac\pi2e^{-\alpha}$"],
  check=_c)


def _c():
    a = symbols('a', positive=True)
    Fv = symbols('Fv')
    sol = solve(a**2*Fv - (-A**2*Fv - (-a)), Fv)       # Fc{f''} = a²F,  f'(0) = -a
    assert len(sol) == 1 and EQ(sol[0], a/(a**2 + A**2))
    assert EQ(integrate(exp(-a*x)*cos(A*x), (x, 0, oo), conds='none'), a/(a**2 + A**2))
P(id="F3-22", ch=15, sec="15.4", type="15-ftrans",
  src=r"Zill 15.4 연습문제 유형 · 새 문제",
  q=r"성질 $\mathcal F_c\{f''(x)\}=-\alpha^2F(\alpha)-f'(0)$ ($F=\mathcal F_c\{f\}$) 를 이용해 $f(x)=e^{-ax}\ (a>0)$ 의 푸리에 코사인 변환을 구하시오.",
  hint=r"$f''=a^2f$ 이므로 왼쪽은 $a^2F(\alpha)$, $f'(0)=-a$ 예요. $F$ 에 관한 일차방정식을 풀어요.",
  ans=r"$\mathcal F_c\{e^{-ax}\}=\dfrac{a}{a^2+\alpha^2}$",
  sol=[r"$f''(x)=a^2e^{-ax}$ → $\mathcal F_c\{f''\}=a^2F(\alpha)$, $\ f'(0)=-a$",
       r"$a^2F=-\alpha^2F+a$ → $F(\alpha)=\frac{a}{a^2+\alpha^2}$ (직접 적분한 값과 같아요)"],
  check=_c)


def _c():
    roots = [sqrt(3) + I, 2*I, -sqrt(3) + I, -sqrt(3) - I, -2*I, sqrt(3) - I]
    assert all(EQ(expand(w**6), -64) for w in roots) and len(set(roots)) == 6
P(id="F3-23", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 연습문제 유형 · 새 문제",
  q=r"방정식 $z^6+64=0$ 의 근을 모두 직교형식으로 구하시오.",
  hint=r"$-64=64(\cos\pi+i\sin\pi)$, 근은 $2\left[\cos\frac{\pi+2k\pi}6+i\sin\frac{\pi+2k\pi}6\right]\ (k=0,\dots,5)$.",
  ans=r"$\pm\sqrt3\pm i$ (네 개), $\ \pm2i$",
  sol=[r"$|z|=64^{1/6}=2$, 편각 $\frac\pi6,\ \frac\pi2,\ \frac{5\pi}6,\ \frac{7\pi}6,\ \frac{3\pi}2,\ \frac{11\pi}6$",
       r"$\sqrt3+i,\ 2i,\ -\sqrt3+i,\ -\sqrt3-i,\ -2i,\ \sqrt3-i$"],
  check=_c)


def _c():
    f = exp(z)/(z*(z - 2))
    assert EQ(2*pi*I*(residue(f, z, 0) + residue(f, z, 2)), pi*I*(E**2 - 1))
    assert NEAR(contour(lambda w: mp.exp(w)/(w*(w - 2)), 0, 3), complex(N(pi*I*(E**2 - 1), 30)))
P(id="F3-24", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=3$ 에 대하여 $\displaystyle\oint\frac{e^z}{z(z-2)}\,dz$ 를 구하시오.",
  hint=r"두 특이점 $0,\ 2$ 가 모두 원 안이에요. $\frac1{z(z-2)}=\frac12\left(\frac1{z-2}-\frac1z\right)$ 로 나눠 코시 적분 공식을 두 번 써요.",
  ans=r"$\pi i(e^2-1)$",
  sol=[r"$\oint\frac{e^z}{z(z-2)}dz=\frac12\oint\frac{e^z}{z-2}dz-\frac12\oint\frac{e^z}{z}dz$",
       r"$=\frac12\cdot2\pi ie^2-\frac12\cdot2\pi i=\pi i(e^2-1)$"],
  check=_c)


def _c():
    assert EQ(2*pi*I*diff((z + I)**-2, z).subs(z, I), pi/2)
    assert NEAR(contour(lambda w: 1/(w*w + 1)**2, 1j, 1), complex(pi/2))
P(id="F3-25", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z-i|=1$ 에 대하여 $\displaystyle\oint\frac{dz}{(z^2+1)^2}$ 을 구하시오.",
  hint=r"원 안의 특이점은 $z=i$ 뿐이에요. $\frac{1}{(z^2+1)^2}=\frac{(z+i)^{-2}}{(z-i)^2}$ 로 보고 $n=1$ 인 도함수 공식을 써요.",
  ans=r"$\dfrac\pi2$",
  sol=[r"$f(z)=(z+i)^{-2}$ 는 원 안에서 해석적, $\oint\frac{f(z)}{(z-i)^2}dz=2\pi if'(i)$",
       r"$f'(z)=-2(z+i)^{-3}$, $\ f'(i)=-\frac{2}{(2i)^3}=\frac{1}{4i}$ → $2\pi i\cdot\frac1{4i}=\frac\pi2$"],
  check=_c)


def _c():
    tt = symbols('tt', real=True)
    assert EQ(integrate(sin(tt)*I*exp(I*tt), (tt, 0, 2*pi)), -pi)
    assert NEAR(contour(lambda w: w.imag, 0, 1), -float(pi))
P(id="F3-26", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 연습문제 유형 · 새 문제",
  q=r"양의 방향 단위원 $C:\ |z|=1$ 에 대하여 $\displaystyle\oint_C\operatorname{Im}(z)\,dz$ 를 구하시오.",
  hint=r"$z=e^{it}$, $\operatorname{Im}z=\sin t$, $dz=ie^{it}dt=i(\cos t+i\sin t)dt$.",
  ans=r"$-\pi$",
  sol=[r"$\oint\operatorname{Im}z\,dz=\int_0^{2\pi}\sin t\cdot i(\cos t+i\sin t)\,dt=i\int_0^{2\pi}\sin t\cos t\,dt-\int_0^{2\pi}\sin^2t\,dt$",
       r"$=0-\pi=-\pi$ ($\operatorname{Im}z$ 는 해석적이 아니라 닫힌 경로 적분이 $0$ 이 아니에요)"],
  check=_c)


def _c():
    Fz = sin(z) - z*cos(z)
    assert EQ(diff(Fz, z) - z*sin(z), 0)
    val = Fz.subs(z, pi*I)
    assert EQ(val, I*(sinh(pi) - pi*cosh(pi)))
    assert NEAR(seg(lambda w: w*mp.sin(w), 0, mp.pi*1j), complex(N(val, 30)))
P(id="F3-27", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 연습문제 유형 · 새 문제",
  q=r"$0$ 에서 $\pi i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\displaystyle\int_C z\sin z\,dz$ 를 구하시오.",
  hint=r"전해석함수라 경로에 무관해요. 부분적분으로 역도함수 $\sin z-z\cos z$ 를 구하고, $\sin(iy)=i\sinh y$, $\cos(iy)=\cosh y$.",
  ans=r"$i(\sinh\pi-\pi\cosh\pi)$",
  sol=[r"$\int z\sin z\,dz=-z\cos z+\int\cos z\,dz=\sin z-z\cos z$",
       r"$[\sin z-z\cos z]_0^{\pi i}=\sin(\pi i)-\pi i\cos(\pi i)=i\sinh\pi-\pi i\cosh\pi$"],
  check=_c)


def _c():
    z0 = mp.mpf('1.5')
    ser = -mp.nsum(lambda kk: (z0 - 1)**kk, [-1, mp.inf])
    assert abs(ser - 1/((z0 - 1)*(z0 - 2))) < 1e-12
P(id="F3-28", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{(z-1)(z-2)}$ 을 $0<|z-1|<1$ 에서 로랑 급수로 전개하시오.",
  hint=r"$w=z-1$ 로 두면 $f=\frac{1}{w(w-1)}=-\frac1w\cdot\frac1{1-w}$, $|w|<1$.",
  ans=r"$-\sum_{k=-1}^\infty(z-1)^k=-\dfrac{1}{z-1}-1-(z-1)-(z-1)^2-\cdots$",
  sol=[r"$w=z-1$: $\frac{1}{w(w-1)}=-\frac1w\sum_{k=0}^\infty w^k=-\sum_{k=0}^\infty w^{k-1}$",
       r"$=-\frac{1}{z-1}-1-(z-1)-(z-1)^2-\cdots$"],
  check=_c)


def _c():
    for c in (pi/2, -pi/2, 3*pi/2, -3*pi/2):
        assert residue(tan(z), z, c) == -1
    assert 3*mp.pi/2 < 5 < 5*mp.pi/2
    assert NEAR(contour(lambda w: mp.tan(w), 0, 5), complex(-8*pi*I))
P(id="F3-29", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 연습문제 유형 · 숫자 바꾼 문제",
  q=r"양의 방향 원 $|z|=5$ 에 대하여 $\displaystyle\oint\tan z\,dz$ 를 구하시오.",
  hint=r"$\tan z=\frac{\sin z}{\cos z}$ 의 극점은 $\cos z=0$ 인 $\frac\pi2+n\pi$. $\frac{3\pi}2\approx4.71<5<\frac{5\pi}{2}$ 예요. 단순극점 유수는 $\frac{g(z_0)}{h'(z_0)}$.",
  ans=r"$-8\pi i$",
  sol=[r"원 안의 극점 $\pm\frac\pi2,\ \pm\frac{3\pi}2$ (네 개, $\frac{5\pi}2>5$ 는 밖), 모두 단순극점",
       r"$\operatorname{Res}=\frac{\sin z_0}{-\sin z_0}=-1$ (네 점 모두)",
       r"$\oint\tan z\,dz=2\pi i\cdot4\cdot(-1)=-8\pi i$"],
  check=_c)


def _c():
    assert EQ(integrate(cos(x)/(x**2 + 1), (x, -oo, oo)), pi/E)
    assert EQ(re(expand(2*pi*I*residue(exp(I*z)/(z**2 + 1), z, I), complex=True)), pi/E)
P(id="F3-30", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 연습문제 유형 · 새 문제",
  q=r"유수 정리를 이용해 $\displaystyle\int_{-\infty}^{\infty}\frac{\cos x}{x^2+1}\,dx$ 를 구하시오.",
  hint=r"$\cos x$ 대신 $e^{iz}$ 를 써서 $\oint\frac{e^{iz}}{z^2+1}dz$ 를 계산하고 실수부를 취해요. 상반평면 극점은 $z=i$.",
  ans=r"$\dfrac\pi e$",
  sol=[r"$\operatorname{Res}\left(\frac{e^{iz}}{z^2+1},i\right)=\frac{e^{-1}}{2i}$",
       r"$\int_{-\infty}^\infty\frac{e^{ix}}{x^2+1}dx=2\pi i\cdot\frac{e^{-1}}{2i}=\frac\pi e$ (분모 차수가 분자보다 $1$ 이상 높아 $R\to\infty$ 에서 반원 위 적분은 $0$)",
       r"실수부: $\int_{-\infty}^\infty\frac{\cos x}{x^2+1}dx=\frac\pi e$"],
  check=_c)
