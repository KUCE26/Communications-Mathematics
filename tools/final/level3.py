"""기말고사 문제 은행 3단계 · 응용 — 옛 final/bank.html·final/concepts.html 에서 옮긴 문제.

문제 문장과 풀이는 옮기기만 했고, 정답 검산에서 틀린 곳만 고쳤어요(PR 설명의 「고친 내용」 표).
"""
from lib import *  # noqa: F401,F403


P(id="F3-01", old="TF-8", ch=12, sec="12.1", type="12-ortho",
  src=r"Zill 12.1 · 옛 개념 정리 참·거짓 TF-8",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$\{f_1, f_2, \dots, f_n\}$ ($f_i \ne 0$)이 구간 $[a,b]$에서 직교집합(orthogonal set)이면 정규직교집합(orthonormal set)을 항상 만들 수 있다.",
  hint=r"직교집합의 각 함수를 자기 노름으로 나누면 되는지, 노름이 $0$ 이 될 수 있는지 생각해요.",
  ans=r"참 (T)",
  sol=[r"$f_i \ne 0$이고 연속이면 노름 $\|f_i\| > 0$이므로 $\phi_i = f_i / \|f_i\|$로 정규화 가능함."],
  check=SKIP("정의를 묻는 판별 문제라 기호 계산으로 확인할 것이 없어요"))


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


P(id="F3-04", old="TF-1", ch=17, sec="17.4", type="17-cr",
  src=r"Zill 17.4 · 옛 개념 정리 참·거짓 TF-1",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>함수 $f$가 영역(domain) $D$의 모든 점에서 미분가능(differentiable)하면 $D$에서 해석적(analytic)이다.",
  hint=r"영역(domain)은 열린 연결집합이라는 점과 해석성의 정의(한 점의 근방 전체에서 미분가능)를 비교해요.",
  ans=r"참 (T)",
  sol=[r"Domain은 열린 연결집합이므로 모든 점의 근방에서도 미분가능함. (한 점이나 직선 위에서만 미분가능하면 F)"],
  check=SKIP("정의를 비교하는 판별 문제라 기호 계산으로 확인할 것이 없어요"))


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
    u = atan(yr/xr)
    assert EQ(diff(u, xr, 2) + diff(u, yr, 2), 0)
P(id="F3-06", old="TF-3", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 · 옛 개념 정리 참·거짓 TF-3",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>실함수 $u(x,y) = \tan^{-1}(y/x)$ ($x>0$)는 조화함수(harmonic function)이다.",
  hint=r"$u_{xx}+u_{yy}$ 를 직접 계산하거나, $\operatorname{Ln}z$ 의 허수부와 비교해요.",
  ans=r"참 (T)",
  sol=[r"$x>0$에서 해석적인 $\text{Ln}\,z = \ln r + i\theta$의 허수부 $\theta = \tan^{-1}(y/x)$이므로 $u_{xx}+u_{yy}=0$ 성립."],
  check=_c)


def _c():
    assert log(-1) == pi*I and log((-1)*(-1)) == 0
    assert log(-1) + log(-1) - log(1) == 2*pi*I         # 반례: 2πi 만큼 차이
P(id="F3-07", old="TF-2", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 · 옛 개념 정리 참·거짓 TF-2",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$0$이 아닌 임의의 복소수 $z_1, z_2$에 대해 $\text{Ln}(z_1 z_2) = \text{Ln}(z_1) + \text{Ln}(z_2)$가 항상 성립한다.",
  hint=r"$z_1=z_2=-1$ 처럼 편각의 합이 $(-\pi,\pi]$ 를 벗어나는 예를 넣어 봐요.",
  ans=r"거짓 (F)",
  sol=[r"주분지 편각 $\text{Arg} \in (-\pi, \pi]$ 제한 때문에 $2\pi i$만큼 차이가 날 수 있음. (예: $z_1 = z_2 = -1$)"],
  check=_c)


def _c():
    T = 10 + 3*sqrt(11)
    assert EQ(T*(10 - 3*sqrt(11)), 1)
    for sg in (1, -1):
        for nn in (-1, 0, 2):
            assert EQ(cos(2*nn*pi + sg*I*log(T)), 10)
P(id="F3-08", old="b17-4", ch=17, sec="17.7", type="17-trans",
  src=r"Zill 17.7 · 옛 기말 문제 은행 b17-4 (개념 정리 예상 문제 17-3과 같은 문제)",
  q=r"방정식 $\cos z = 10$ 을 만족하는 모든 복소수 $z$ 를 구하시오.",
  hint=r"$\cos z=\frac{e^{iz}+e^{-iz}}{2}$ 에서 $t=e^{iz}$ 로 두면 $t^2-20t+1=0$ 이에요.",
  ans=r"$z=2n\pi\pm i\ln(10+3\sqrt{11})\ (n\in\mathbb Z)$",
  sol=[r"$\frac{e^{iz}+e^{-iz}}{2} = 10 \implies (e^{iz})^2 - 20(e^{iz}) + 1 = 0$.",
       r"$e^{iz} = 10 \pm 3\sqrt{11}$ (두 근의 곱이 $1$ 이므로 서로 역수 관계).",
       r"$iz = \ln(10 \pm 3\sqrt{11}) + 2n\pi i \implies z = 2n\pi \mp i\ln(10 + 3\sqrt{11})$ ($n \in \mathbb{Z}$), 부호 정리 시 $z = 2n\pi \pm i\ln(10 + 3\sqrt{11})$ 입니다."],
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
    f = exp(z)/((z - 1)*(z + I)**2)
    assert abs(complex(1 + I)) > 1                                  # z=-i 는 고리 밖
    assert EQ(residue(f, z, 1), E/(1 + I)**2)                        # 주부 a_{-1} ≠ 0
    g = exp(z)/(z + I)**2                                            # f = g/(z-1)
    assert abs(complex(N(diff(g, z).subs(z, 1)))) > 1e-6             # 해석부의 상수항 g'(1) ≠ 0
P(id="F3-11", old="TF-6", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 · 옛 개념 정리 참·거짓 TF-6",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>함수 $f(z) = \dfrac{e^z}{(z-1)(z+i)^2}$를 $0 < |z-1| < 1$에서 로랑 급수 전개하면 해석부와 주부가 모두 존재한다.",
  hint=r"$z=1$ 이 어떤 특이점인지, $0<|z-1|<1$ 안에 다른 특이점($z=-i$)이 들어오는지 확인해요.",
  ans=r"참 (T)",
  sol=[r"$z=1$이 단순극점이므로 주부 $\frac{a_{-1}}{z-1}$가 있고, 나머지 해석함수의 테일러 항들이 해석부를 구성함."],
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
    c = pi/2
    assert cos(c) == 0 and diff(cos(z), z).subs(z, c) != 0      # cos z 는 1차 영점 → cos²z 는 2차 영점
    f = cos(z)**2/(z - c)**3
    assert limit((z - c)*f, z, c) == 1                           # 1차 극점 (3차가 아님)
P(id="F3-13", old="TF-5", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 · 옛 개념 정리 참·거짓 TF-5",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>함수 $f(z) = \dfrac{\cos^2 z}{(z - \pi/2)^3}$에 대하여 $z = \dfrac{\pi}{2}$는 차수(order)가 $3$인 극점(pole)이다.",
  hint=r"분자 $\cos^2z$ 가 $z=\frac\pi2$ 에서 몇 차 영점인지 먼저 세요.",
  ans=r"거짓 (F)",
  sol=[r"분자 $\cos^2 z$가 $z=\pi/2$에서 2차 영점(zero)을 가지므로 약분되어 <b>1차 극점(simple pole)</b>이 됨."],
  check=_c)


P(id="F3-14", old="TF-7", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 · 옛 개념 정리 참·거짓 TF-7",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>이상적분 $\displaystyle\int_{-\infty}^{\infty} \frac{x^2 \cos 3x}{(x-1)(x-2)(x-3)}\,dx$는 복소적분(유수정리)을 이용해 계산할 수 있다.",
  hint=r"분모와 분자의 차수 차이(조르당 보조정리)와, 실축 위 극점을 우회 경로로 처리할 수 있는지 봐요.",
  ans=r"참 (T)",
  sol=[r"분모 차수(3) $-$ 분자 차수(2) $\ge 1$이므로 Jordan's Lemma가 성립하며, 실축 극점은 Indented contour로 계산 가능."],
  check=SKIP("계산 방법을 쓸 수 있는지 묻는 판별 문제라 기호 계산으로 확인할 것이 없어요"))
