"""기말 1단계 · 기본 추가분 — Ch.19 급수와 유수: F1-100 ~ F1-120"""
from lib import *  # noqa: F401,F403


# ───────── 19.1 수열과 급수 ─────────
def _c():
    assert EQ(1/(1 - I/2), (4 + 2*I)/5)
    assert abs(mp.nsum(lambda kk: (0.5j)**kk, [0, mp.inf]) - complex((4 + 2*I)/5)) < 1e-12
P(id="F1-100", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 기본 공식 · 새 문제",
  q=r"기하급수 $\displaystyle\sum_{k=0}^\infty\left(\frac i2\right)^k$ 의 합을 구하시오.",
  hint=r"$|z|<1$ 이면 $\sum_{k=0}^\infty z^k=\frac{1}{1-z}$. 여기서 $z=\frac i2$, $|z|=\frac12$.",
  ans=r"$\dfrac{4+2i}{5}$",
  sol=[r"$\left|\frac i2\right|=\frac12<1$ → 수렴, 합은 $\frac{1}{1-i/2}=\frac{2}{2-i}$",
       r"$\frac{2(2+i)}{(2-i)(2+i)}=\frac{4+2i}{5}$"],
  check=_c)


def _c():
    m = symbols('m', positive=True)
    assert EQ(limit((3*m + I)/(m + 2*I*m), m, oo), (3 - 6*I)/5)
P(id="F1-101", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 기본 공식 · 새 문제",
  q=r"수열 $z_n=\dfrac{3n+i}{n+2ni}$ 의 극한을 구하시오.",
  hint=r"분자·분모를 $n$ 으로 나눈 뒤 $n\to\infty$. 결과는 $a+bi$ 꼴로 정리해요.",
  ans=r"$\dfrac{3-6i}{5}$",
  sol=[r"$z_n=\frac{3+i/n}{1+2i}\to\frac{3}{1+2i}$",
       r"$\frac{3(1-2i)}{(1+2i)(1-2i)}=\frac{3-6i}{5}$"],
  check=_c)


def _c():
    m = symbols('m', positive=True)
    assert limit((1/3**(m + 1))/(1/3**m), m, oo) == R(1, 3)
P(id="F1-102", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 기본 공식 · 새 문제",
  q=r"멱급수 $\displaystyle\sum_{k=0}^\infty\frac{z^k}{3^k}$ 의 수렴 반지름을 구하고, 수렴원 안에서의 합을 구하시오.",
  hint=r"비판정법 $\lim\left|\frac{a_{k+1}}{a_k}\right|=\frac1R$, 또는 공비 $\frac z3$ 인 기하급수로 봐요.",
  ans=r"$R=3$, 합 $\dfrac{3}{3-z}\ (|z|<3)$",
  sol=[r"공비 $\frac z3$ 인 기하급수 → $\left|\frac z3\right|<1$, 곧 $|z|<3$ 에서 수렴 ($R=3$)",
       r"합: $\frac{1}{1-z/3}=\frac{3}{3-z}$"],
  check=_c)


def _c():
    m = symbols('m', positive=True)
    assert limit((1/((m + 1)*2**(m + 1)))/(1/(m*2**m)), m, oo) == R(1, 2)
P(id="F1-103", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 기본 공식 · 새 문제",
  q=r"멱급수 $\displaystyle\sum_{k=1}^\infty\frac{(z-1-i)^k}{k\,2^k}$ 의 수렴원과 수렴 반지름을 구하시오.",
  hint=r"중심은 $z_0=1+i$. 비판정법으로 $\lim\left|\frac{a_{k+1}}{a_k}\right|=\frac1R$ 을 구해요.",
  ans=r"수렴원 $|z-1-i|=2$, 수렴 반지름 $R=2$",
  sol=[r"$a_k=\frac{1}{k2^k}$ → $\left|\frac{a_{k+1}}{a_k}\right|=\frac{k}{2(k+1)}\to\frac12$",
       r"$R=2$, 중심 $1+i$ → $|z-1-i|<2$ 에서 절대수렴"],
  check=_c)


# ───────── 19.2 테일러 급수 ─────────
def _c():
    ser = series(1/(1 + z), z, 0, 6).removeO()
    assert all(ser.coeff(z, kk) == (-1)**kk for kk in range(6))
P(id="F1-104", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{1}{1+z}$ 의 매클로린 급수와 수렴 반지름을 구하시오.",
  hint=r"$\frac{1}{1-w}=\sum w^k$ 에 $w=-z$ 를 넣어요.",
  ans=r"$\sum_{k=0}^\infty(-1)^kz^k$, 수렴 반지름 $1$",
  sol=[r"$\frac{1}{1+z}=\frac{1}{1-(-z)}=\sum_{k=0}^\infty(-z)^k=\sum_{k=0}^\infty(-1)^kz^k$",
       r"$|-z|<1$ → $|z|<1$ (특이점 $z=-1$ 까지의 거리)"],
  check=_c)


def _c():
    assert EQ(series(cos(2*z), z, 0, 6).removeO(), 1 - 2*z**2 + R(2, 3)*z**4)
P(id="F1-105", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 기본 공식 · 새 문제",
  q=r"$f(z)=\cos2z$ 의 매클로린 급수에서 $0$ 이 아닌 처음 세 항을 구하시오.",
  hint=r"$\cos w=1-\frac{w^2}{2!}+\frac{w^4}{4!}-\cdots$ 에 $w=2z$ 를 넣어요.",
  ans=r"$1-2z^2+\dfrac23z^4-\cdots$",
  sol=[r"$\cos2z=1-\frac{(2z)^2}{2}+\frac{(2z)^4}{24}-\cdots$",
       r"$=1-2z^2+\frac{16}{24}z^4-\cdots=1-2z^2+\frac23z^4-\cdots$"],
  check=_c)


def _c():
    ser = series(1/z, z, 1, 6).removeO()
    w = symbols('w')
    pol = expand(ser.subs(z, w + 1))
    assert all(pol.coeff(w, kk) == (-1)**kk for kk in range(6))
P(id="F1-106", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac1z$ 을 $z_0=1$ 중심의 테일러 급수로 전개하고 수렴 반지름을 구하시오.",
  hint=r"$\frac1z=\frac{1}{1+(z-1)}$ 로 쓰고 기하급수로 펼쳐요.",
  ans=r"$\sum_{k=0}^\infty(-1)^k(z-1)^k$, 수렴 반지름 $1$",
  sol=[r"$\frac1z=\frac{1}{1+(z-1)}=\sum_{k=0}^\infty(-1)^k(z-1)^k$",
       r"$|z-1|<1$ 에서 수렴 (중심 $1$ 에서 특이점 $0$ 까지의 거리가 $1$)"],
  check=_c)


def _c():
    assert abs(2 - I) == sqrt(5) and abs(2 + I) == sqrt(5)
P(id="F1-107", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z^2+1}$ 을 $z_0=2$ 중심의 테일러 급수로 전개할 때의 수렴 반지름을 (급수를 구하지 않고) 구하시오.",
  hint=r"수렴 반지름은 중심에서 가장 가까운 특이점까지의 거리예요.",
  ans=r"$R=\sqrt5$",
  sol=[r"특이점은 $z=\pm i$",
       r"$|2-i|=|2+i|=\sqrt{4+1}=\sqrt5$ → $R=\sqrt5$"],
  check=_c)


# ───────── 19.3 로랑 급수 ─────────
def _c():
    s2 = series(exp(z)/z**2, z, 0, 2).removeO()
    assert EQ(s2 - (1/z**2 + 1/z + R(1, 2) + z/6), 0)
P(id="F1-108", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{e^z}{z^2}$ 의 $0<|z|$ 에서의 로랑 급수의 처음 네 항을 쓰고, 주부(principal part)를 말하시오.",
  hint=r"$e^z=1+z+\frac{z^2}{2!}+\frac{z^3}{3!}+\cdots$ 를 $z^2$ 으로 나눠요.",
  ans=r"$\dfrac{1}{z^2}+\dfrac1z+\dfrac12+\dfrac z6+\cdots$, 주부는 $\dfrac1{z^2}+\dfrac1z$",
  sol=[r"$\frac{e^z}{z^2}=\frac{1}{z^2}\left(1+z+\frac{z^2}{2}+\frac{z^3}{6}+\cdots\right)=\frac1{z^2}+\frac1z+\frac12+\frac z6+\cdots$",
       r"음의 거듭제곱 항 $\frac{1}{z^2}+\frac1z$ 가 주부예요 (2차 극점)."],
  check=_c)


def _c():
    z0 = mp.mpc(3, 1)
    assert abs(mp.nsum(lambda kk: 2**kk/z0**(kk + 1), [0, mp.inf]) - 1/(z0 - 2)) < 1e-12
P(id="F1-109", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z-2}$ 을 $|z|>2$ 에서 로랑 급수로 전개하시오.",
  hint=r"$|z|>2$ 에서는 $\left|\frac2z\right|<1$ 이에요. $\frac{1}{z-2}=\frac1z\cdot\frac{1}{1-2/z}$ 로 묶어요.",
  ans=r"$\sum_{k=0}^\infty\dfrac{2^k}{z^{k+1}}=\dfrac1z+\dfrac{2}{z^2}+\dfrac{4}{z^3}+\cdots$",
  sol=[r"$\frac{1}{z-2}=\frac1z\cdot\frac{1}{1-\frac2z}=\frac1z\sum_{k=0}^\infty\left(\frac2z\right)^k$",
       r"$=\sum_{k=0}^\infty\frac{2^k}{z^{k+1}}$ ($|z|>2$)"],
  check=_c)


def _c():
    s4 = series((1 - cos(z))/z**4, z, 0, 4).removeO()
    assert EQ(s4 - (1/(2*z**2) - R(1, 24) + z**2/720), 0)
P(id="F1-110", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{1-\cos z}{z^4}$ 의 $0<|z|$ 에서의 로랑 급수의 처음 세 항을 쓰고, $z=0$ 이 몇 차 극점인지 쓰시오.",
  hint=r"$1-\cos z=\frac{z^2}{2!}-\frac{z^4}{4!}+\frac{z^6}{6!}-\cdots$ 를 $z^4$ 으로 나눠요.",
  ans=r"$\dfrac{1}{2z^2}-\dfrac1{24}+\dfrac{z^2}{720}-\cdots$, $\ z=0$ 은 2차 극점",
  sol=[r"$\frac{1-\cos z}{z^4}=\frac{1}{z^4}\left(\frac{z^2}{2}-\frac{z^4}{24}+\frac{z^6}{720}-\cdots\right)=\frac{1}{2z^2}-\frac1{24}+\frac{z^2}{720}-\cdots$",
       r"분모는 $z^4$ 이지만 분자의 2차 영점과 상쇄되어 2차 극점이에요."],
  check=_c)


def _c():
    w = symbols('w')
    s = series(1/((w + 4)*w), w, 0, 4).removeO()
    assert EQ(s - (1/(4*w) - R(1, 16) + w/64 - w**2/256 + w**3/1024), 0)
P(id="F1-111", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 기본 공식 · 숫자 바꾼 문제",
  q=r"$f(z)=\dfrac{1}{z(z-4)}$ 을 $0<|z-4|<4$ 에서 로랑 급수로 전개하시오.",
  hint=r"중심이 $z=4$ 예요. $\frac1z=\frac{1}{4+(z-4)}=\frac14\cdot\frac{1}{1+\frac{z-4}{4}}$ 을 $|z-4|<4$ 에서 기하급수로 펼쳐요.",
  ans=r"$\dfrac{1}{4(z-4)}-\dfrac1{16}+\dfrac{z-4}{64}-\cdots=\sum_{k=0}^\infty\dfrac{(-1)^k(z-4)^{k-1}}{4^{k+1}}$",
  sol=[r"$\frac{1}{z(z-4)}=\frac{1}{z-4}\cdot\frac{1}{4}\cdot\frac{1}{1+\frac{z-4}{4}}=\frac{1}{4(z-4)}\sum_{k=0}^\infty\frac{(-1)^k(z-4)^k}{4^k}$",
       r"$=\frac{1}{4(z-4)}-\frac1{16}+\frac{z-4}{64}-\frac{(z-4)^2}{256}+\cdots$"],
  check=_c)


# ───────── 19.4 영점과 극점 ─────────
def _c():
    f = z**2*sin(z)
    assert [diff(f, z, kk).subs(z, 0) for kk in range(4)] == [0, 0, 0, 6]
P(id="F1-112", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 기본 공식 · 새 문제",
  q=r"$f(z)=z^2\sin z$ 에서 $z=0$ 은 몇 차 영점인가?",
  hint=r"$\sin z=z-\frac{z^3}{3!}+\cdots$ 를 넣어 가장 낮은 차수를 봐요.",
  ans=r"3차 영점",
  sol=[r"$z^2\sin z=z^2\left(z-\frac{z^3}{6}+\cdots\right)=z^3-\frac{z^5}{6}+\cdots$",
       r"가장 낮은 차수가 $z^3$ → 3차 영점 ($f(0)=f'(0)=f''(0)=0$, $f'''(0)=6\ne0$)"],
  check=_c)


def _c():
    assert limit((1 - cos(z))/z**2, z, 0) == R(1, 2)
    assert limit((z + 2)**4/(z + 2)**4, z, -2) == 1
    w = symbols('w')
    assert series(sin(w), w, 0, 8).removeO().coeff(w, 7) != 0   # sin(1/z) 의 주부는 끝없이 이어져요
P(id="F1-113", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 기본 공식 · 숫자 바꾼 문제",
  q=r"다음 함수의 고립 특이점의 종류를 각각 말하시오.<br>(a) $\dfrac{1-\cos z}{z^2}$ ($z=0$)  (b) $\dfrac{1}{(z+2)^4}$ ($z=-2$)  (c) $\sin\dfrac1z$ ($z=0$)",
  hint=r"로랑 급수의 주부를 봐요: 주부 없음 → 제거가능, 유한 개 → 극점, 무한 개 → 본질적 특이점.",
  ans=r"(a) 제거가능 특이점 $\quad$ (b) 4차 극점 $\quad$ (c) 본질적 특이점",
  sol=[r"(a) $\frac{1-\cos z}{z^2}=\frac12-\frac{z^2}{24}+\cdots$ → 주부 없음 → 제거가능",
       r"(b) 주부가 $\frac{1}{(z+2)^4}$ 한 항 → 4차 극점",
       r"(c) $\sin\frac1z=\frac1z-\frac{1}{3!z^3}+\frac{1}{5!z^5}-\cdots$ → 주부가 무한 개 → 본질적 특이점"],
  check=_c)


def _c():
    f = 1/(z**2 + 4)**2
    assert set(solve(z**2 + 4, z)) == {2*I, -2*I}
    assert EQ(limit((z - 2*I)**2*f, z, 2*I), -R(1, 16))
P(id="F1-114", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{1}{(z^2+4)^2}$ 의 극점과 그 차수를 모두 구하시오.",
  hint=r"$z^2+4=(z-2i)(z+2i)$ 로 인수분해해요.",
  ans=r"$z=2i$, $z=-2i$ 모두 2차 극점",
  sol=[r"$(z^2+4)^2=(z-2i)^2(z+2i)^2$",
       r"분자는 $1$ 이라 상쇄가 없어요 → $z=\pm2i$ 가 각각 2차 극점"],
  check=_c)


# ───────── 19.5 유수와 유수 정리 ─────────
def _c():
    f = 1/(z*(z - 2))
    assert residue(f, z, 0) == -R(1, 2) and residue(f, z, 2) == R(1, 2)
P(id="F1-115", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z(z-2)}$ 의 $z=0$ 과 $z=2$ 에서의 유수를 각각 구하시오.",
  hint=r"둘 다 1차 극점: $\operatorname{Res}(f,z_0)=\lim_{z\to z_0}(z-z_0)f(z)$.",
  ans=r"$\operatorname{Res}(f,0)=-\dfrac12$, $\ \operatorname{Res}(f,2)=\dfrac12$",
  sol=[r"$\operatorname{Res}(f,0)=\lim_{z\to0}\frac{1}{z-2}=-\frac12$",
       r"$\operatorname{Res}(f,2)=\lim_{z\to2}\frac1z=\frac12$"],
  check=_c)


def _c():
    assert residue(exp(2*z)/z**2, z, 0) == 2
P(id="F1-116", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{e^{2z}}{z^2}$ 의 $z=0$ 에서의 유수를 구하시오.",
  hint=r"2차 극점: $\operatorname{Res}(f,0)=\lim_{z\to0}\frac{d}{dz}\left[z^2f(z)\right]$.",
  ans=r"$2$",
  sol=[r"$z^2f(z)=e^{2z}$ → $\frac{d}{dz}e^{2z}=2e^{2z}$",
       r"$\operatorname{Res}(f,0)=2e^0=2$ (급수 $\frac{1+2z+\cdots}{z^2}$ 의 $\frac1z$ 계수와 같아요)"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: 1/(w*(w - 2)), 0, 1), complex(-pi*I))
P(id="F1-117", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 기본 공식 · 새 문제",
  q=r"양의 방향 원 $|z|=1$ 에 대하여 $\displaystyle\oint\frac{dz}{z(z-2)}$ 를 유수 정리로 구하시오.",
  hint=r"원 안의 특이점은 $z=0$ 뿐이에요. $\oint f\,dz=2\pi i\sum\operatorname{Res}$ (경로 안의 것만).",
  ans=r"$-\pi i$",
  sol=[r"$z=0$ 은 원 안, $z=2$ 는 원 밖",
       r"$\operatorname{Res}(f,0)=\frac{1}{0-2}=-\frac12$ → $2\pi i\cdot\left(-\frac12\right)=-\pi i$"],
  check=_c)


def _c():
    assert residue(1/sin(z), z, 0) == 1 and residue(1/sin(z), z, pi) == -1
P(id="F1-118", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 기본 공식 · 새 문제",
  q=r"$f(z)=\dfrac{1}{\sin z}$ 의 $z=0$ 과 $z=\pi$ 에서의 유수를 구하시오.",
  hint=r"$f=\frac{g}{h}$ 에서 $z_0$ 가 $h$ 의 1차 영점이면 $\operatorname{Res}(f,z_0)=\frac{g(z_0)}{h'(z_0)}$.",
  ans=r"$\operatorname{Res}(f,0)=1$, $\ \operatorname{Res}(f,\pi)=-1$",
  sol=[r"$g=1$, $h=\sin z$, $h'=\cos z$. $z=0,\ \pi$ 는 $\sin z$ 의 1차 영점",
       r"$\operatorname{Res}(f,0)=\frac{1}{\cos0}=1$, $\ \operatorname{Res}(f,\pi)=\frac{1}{\cos\pi}=-1$"],
  check=_c)


# ───────── 19.6 실수 적분의 계산 ─────────
def _c():
    assert EQ(integrate(1/(x**2 + 2*x + 2), (x, -oo, oo)), pi)
    assert EQ(2*pi*I*residue(1/(z**2 + 2*z + 2), z, -1 + I), pi)
P(id="F1-119", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 기본 공식 · 새 문제",
  q=r"유수 정리를 이용해 $\displaystyle\int_{-\infty}^{\infty}\frac{dx}{x^2+2x+2}$ 를 구하시오.",
  hint=r"$z^2+2z+2=0$ 의 근은 $z=-1\pm i$. 상반평면의 극점 $-1+i$ 만 써요.",
  ans=r"$\pi$",
  sol=[r"극점 $z=-1\pm i$ 중 상반평면에 있는 것은 $z_0=-1+i$",
       r"$\operatorname{Res}(f,z_0)=\frac{1}{2z_0+2}=\frac{1}{2i}$ (1차 극점, $\frac{1}{h'(z_0)}$)",
       r"$\int_{-\infty}^\infty f\,dx=2\pi i\cdot\frac{1}{2i}=\pi$ (분모 차수가 분자보다 2 이상 커서 반원 위 적분은 $0$)"],
  check=_c)


def _c():
    f = 1/((z**2 + 1)*(z**2 + 4))
    assert EQ(2*pi*I*(residue(f, z, I) + residue(f, z, 2*I)), pi/6)
    assert EQ(integrate(1/((x**2 + 1)*(x**2 + 4)), (x, -oo, oo)), pi/6)
P(id="F1-120", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 기본 공식 · 새 문제",
  q=r"유수 정리를 이용해 $\displaystyle\int_{-\infty}^{\infty}\frac{dx}{(x^2+1)(x^2+4)}$ 를 구하시오.",
  hint=r"상반평면의 극점은 $z=i$ 와 $z=2i$ 두 개예요. 두 유수를 더해 $2\pi i$ 를 곱해요.",
  ans=r"$\dfrac\pi6$",
  sol=[r"$\operatorname{Res}(f,i)=\frac{1}{(2i)(i^2+4)}=\frac{1}{6i}$",
       r"$\operatorname{Res}(f,2i)=\frac{1}{((2i)^2+1)(4i)}=-\frac{1}{12i}$",
       r"$2\pi i\left(\frac{1}{6i}-\frac{1}{12i}\right)=2\pi\cdot\frac1{12}=\frac\pi6$"],
  check=_c)
