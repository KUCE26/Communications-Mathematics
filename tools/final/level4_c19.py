"""기말 4단계 · 심화 추가분 — Ch.19 급수와 유수: F4-100 ~ F4-120"""
from lib import *  # noqa: F401,F403

w = symbols('w')
m = symbols('m', positive=True)
th = symbols('theta', real=True)


def _osc(f, a, omega):
    """∫_a^∞ f(x) dx (진동 적분)"""
    return mp.quadosc(f, [a, mp.inf], omega=omega)


# ───────── 19.1 수열과 급수 ─────────
def _c():
    for t0 in (0.4, 1.3, 2.9):
        s = mp.nsum(lambda kk: mp.expj(kk*t0)/2**kk, [0, mp.inf])
        assert abs(s.real - (4 - 2*mp.cos(t0))/(5 - 4*mp.cos(t0))) < 1e-12
        assert abs(s.imag - 2*mp.sin(t0)/(5 - 4*mp.cos(t0))) < 1e-12
P(id="F4-100", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 연습문제 유형 · 새 문제",
  q=r"기하급수 $\displaystyle\sum_{k=0}^\infty\left(\frac{e^{i\theta}}{2}\right)^k$ 의 합을 구하고, 실수부와 허수부를 비교해 $\displaystyle\sum_{k=0}^\infty\frac{\cos k\theta}{2^k}$ 와 $\displaystyle\sum_{k=0}^\infty\frac{\sin k\theta}{2^k}$ 를 구하시오.",
  hint=r"공비 $z=\frac{e^{i\theta}}{2}$, $|z|=\frac12$. $\frac{1}{1-z}=\frac{2}{2-\cos\theta-i\sin\theta}$ 의 분모를 실수로 만들어요. $(2-\cos\theta)^2+\sin^2\theta=5-4\cos\theta$.",
  ans=r"$\displaystyle\sum_{k=0}^\infty\frac{\cos k\theta}{2^k}=\frac{4-2\cos\theta}{5-4\cos\theta}$, $\ \displaystyle\sum_{k=0}^\infty\frac{\sin k\theta}{2^k}=\frac{2\sin\theta}{5-4\cos\theta}$",
  sol=[r"$\sum_{k=0}^\infty z^k=\frac{1}{1-\frac12e^{i\theta}}=\frac{2}{(2-\cos\theta)-i\sin\theta}=\frac{2\left[(2-\cos\theta)+i\sin\theta\right]}{5-4\cos\theta}$",
       r"$z^k=\frac{\cos k\theta+i\sin k\theta}{2^k}$ 이므로 실수부·허수부를 비교하면",
       r"$\sum\frac{\cos k\theta}{2^k}=\frac{4-2\cos\theta}{5-4\cos\theta}$, $\ \sum\frac{\sin k\theta}{2^k}=\frac{2\sin\theta}{5-4\cos\theta}$"],
  check=_c)


def _c():
    assert limit(((m + 1)/m)**m, m, oo) == E
P(id="F4-101", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 연습문제 유형 · 새 문제",
  q=r"멱급수 $\displaystyle\sum_{k=1}^\infty\frac{k^k}{k!}z^k$ 의 수렴 반지름을 구하시오.",
  hint=r"비판정법: $\frac{a_{k+1}}{a_k}=\frac{(k+1)^{k+1}}{(k+1)!}\cdot\frac{k!}{k^k}=\left(1+\frac1k\right)^k$.",
  ans=r"$R=\dfrac1e$",
  sol=[r"$\frac{a_{k+1}}{a_k}=\frac{(k+1)^{k+1}}{(k+1)\,k^k}=\left(\frac{k+1}{k}\right)^k=\left(1+\frac1k\right)^k\to e$",
       r"$\frac1R=e$ → $R=\frac1e$"],
  check=_c)


# ───────── 19.2 테일러 급수 ─────────
def _c():
    ser = series(1/((z - 2)*(z - 3)), z, 0, 6).removeO()
    assert all(ser.coeff(z, kk) == R(1, 2**(kk + 1)) - R(1, 3**(kk + 1)) for kk in range(6))
P(id="F4-102", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z^2-5z+6}$ 의 매클로린 급수의 일반항과 수렴 반지름을 구하시오.",
  hint=r"$\frac{1}{(z-2)(z-3)}=\frac{1}{z-3}-\frac{1}{z-2}$ 로 나누고 각각 기하급수로 펼쳐요.",
  ans=r"$\sum_{k=0}^\infty\left(\dfrac{1}{2^{k+1}}-\dfrac{1}{3^{k+1}}\right)z^k$, 수렴 반지름 $2$",
  sol=[r"$-\frac{1}{z-2}=\frac12\cdot\frac{1}{1-z/2}=\sum\frac{z^k}{2^{k+1}}$ ($|z|<2$)",
       r"$\frac{1}{z-3}=-\frac13\cdot\frac{1}{1-z/3}=-\sum\frac{z^k}{3^{k+1}}$ ($|z|<3$)",
       r"합: $\sum\left(\frac{1}{2^{k+1}}-\frac{1}{3^{k+1}}\right)z^k$, 두 조건을 모두 만족하는 $|z|<2$ (가까운 특이점 $z=2$)"],
  check=_c)


def _c():
    assert EQ(series(exp(z)*cos(z), z, 0, 5).removeO(), 1 + z - z**3/3 - z**4/6)
    for kk in range(5):
        assert EQ(re(expand((1 + I)**kk))/factorial(kk), [1, 1, 0, -R(1, 3), -R(1, 6)][kk])
P(id="F4-103", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 연습문제 유형 · 새 문제",
  q=r"실수 $z$ 에서 $e^z\cos z=\operatorname{Re}\,e^{(1+i)z}$ 임을 이용해 $f(z)=e^z\cos z$ 의 매클로린 급수를 $z^4$ 항까지 구하시오.",
  hint=r"$e^{(1+i)z}=\sum\frac{(1+i)^k}{k!}z^k$ 의 계수의 실수부를 구해요. $(1+i)^2=2i$, $(1+i)^3=-2+2i$, $(1+i)^4=-4$.",
  ans=r"$1+z-\dfrac{z^3}{3}-\dfrac{z^4}{6}+\cdots$ $\ \left(\text{일반항 }\dfrac{2^{k/2}\cos\frac{k\pi}{4}}{k!}z^k\right)$",
  sol=[r"$z^k$ 의 계수: $\frac{\operatorname{Re}(1+i)^k}{k!}=\frac{(\sqrt2)^k\cos\frac{k\pi}{4}}{k!}$",
       r"$k=0,1,2,3,4$: $1,\ 1,\ \frac{0}{2},\ \frac{-2}{6},\ \frac{-4}{24}$",
       r"$e^z\cos z=1+z-\frac{z^3}{3}-\frac{z^4}{6}+\cdots$ (두 급수가 실수축에서 같으므로 복소수 $z$ 에서도 성립)"],
  check=_c)


def _c():
    assert diff(1/(1 - z), z, 10).subs(z, -1) == factorial(10)/2**11
    assert factorial(10)/2**11 == R(14175, 8)
P(id="F4-104", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{1-z}$ 을 $z_0=-1$ 중심의 테일러 급수로 전개하고, 계수를 이용해 $f^{(10)}(-1)$ 을 구하시오.",
  hint=r"$1-z=2-(z+1)$. 테일러 계수는 $a_k=\frac{f^{(k)}(z_0)}{k!}$ 이에요.",
  ans=r"$\sum_{k=0}^\infty\dfrac{(z+1)^k}{2^{k+1}}\ (|z+1|<2)$, $\ f^{(10)}(-1)=\dfrac{10!}{2^{11}}=\dfrac{14175}{8}$",
  sol=[r"$\frac{1}{1-z}=\frac{1}{2-(z+1)}=\frac12\sum_{k=0}^\infty\left(\frac{z+1}{2}\right)^k=\sum_{k=0}^\infty\frac{(z+1)^k}{2^{k+1}}$",
       r"$a_{10}=\frac{1}{2^{11}}=\frac{f^{(10)}(-1)}{10!}$ → $f^{(10)}(-1)=\frac{10!}{2^{11}}=\frac{3628800}{2048}=\frac{14175}{8}$"],
  check=_c)


# ───────── 19.3 로랑 급수 ─────────
def _c():
    z0 = mp.mpc(1.2, 0.9)
    val = (1/(2*z0) - mp.nsum(lambda kk: 1/z0**(kk + 1), [0, mp.inf])
           - mp.nsum(lambda kk: z0**kk/2**(kk + 2), [0, mp.inf]))
    assert abs(val - 1/(z0*(z0 - 1)*(z0 - 2))) < 1e-12
    assert NEAR(contour(lambda q: 1/(q*(q - 1)*(q - 2)), 0, 1.5), complex(-pi*I))
P(id="F4-105", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z(z-1)(z-2)}$ 을 환형 영역 $1<|z|<2$ 에서 로랑 급수로 전개하고, $\dfrac1z$ 의 계수 $a_{-1}$ 을 이용해 양의 방향 원 $|z|=\dfrac32$ 위의 $\displaystyle\oint f(z)\,dz$ 를 구하시오.",
  hint=r"$f=\frac{1}{2z}-\frac{1}{z-1}+\frac{1}{2(z-2)}$. $|z|>1$ 이라 가운데 항은 $\frac1z$ 의 거듭제곱, $|z|<2$ 라 마지막 항은 $z$ 의 거듭제곱으로 펼쳐요.",
  ans=r"$f(z)=-\dfrac{1}{2z}-\displaystyle\sum_{k=2}^\infty\frac{1}{z^k}-\sum_{k=0}^\infty\frac{z^k}{2^{k+2}}$, $\ a_{-1}=-\dfrac12$, $\ \displaystyle\oint f\,dz=-\pi i$",
  sol=[r"$-\frac{1}{z-1}=-\sum_{k=0}^\infty\frac{1}{z^{k+1}}$ ($|z|>1$), $\ \frac{1}{2(z-2)}=-\sum_{k=0}^\infty\frac{z^k}{2^{k+2}}$ ($|z|<2$)",
       r"$\frac1z$ 의 계수: $\frac12-1=-\frac12$",
       r"환형 영역 안의 닫힌 경로에서 $\oint f\,dz=2\pi ia_{-1}=-\pi i$ (경로 안의 유수 $\operatorname{Res}(0)+\operatorname{Res}(1)=\frac12-1$ 과 일치)"],
  check=_c)


def _c():
    s = series(exp(w + 1)/w**2, w, 0, 2).removeO()
    assert EQ(s - (E/w**2 + E/w + E/2 + E*w/6), 0)
    assert EQ(residue(exp(z)/(z - 1)**2, z, 1), E)
P(id="F4-106", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{e^z}{(z-1)^2}$ 을 $0<|z-1|$ 에서 로랑 급수로 전개하고 $\operatorname{Res}(f,1)$ 을 구하시오.",
  hint=r"$e^z=e\cdot e^{z-1}=e\sum\frac{(z-1)^k}{k!}$ 로 $z=1$ 중심 급수를 만들어요.",
  ans=r"$e\displaystyle\sum_{k=0}^\infty\frac{(z-1)^{k-2}}{k!}=\frac{e}{(z-1)^2}+\frac{e}{z-1}+\frac e2+\cdots$, $\ \operatorname{Res}(f,1)=e$",
  sol=[r"$e^z=e\,e^{z-1}=e\left[1+(z-1)+\frac{(z-1)^2}{2!}+\cdots\right]$",
       r"$(z-1)^2$ 으로 나누면 $\frac{e}{(z-1)^2}+\frac{e}{z-1}+\frac{e}{2}+\frac{e(z-1)}{6}+\cdots$",
       r"$\frac{1}{z-1}$ 의 계수 → $\operatorname{Res}(f,1)=e$"],
  check=_c)


def _c():
    s = expand((1/w + 1)*series(sin(w), w, 0, 6).removeO())      # w = 1/z
    assert s.coeff(w, 1) == 1 and s.coeff(w, 0) == 1 and s.coeff(w, 2) == -R(1, 6) and s.coeff(w, 3) == -R(1, 6)
    assert NEAR(contour(lambda q: (q + 1)*mp.sin(1/q), 0, 1), complex(2*pi*I))
P(id="F4-107", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3·19.5 연습문제 유형 · 새 문제",
  q=r"$f(z)=(z+1)\sin\dfrac1z$ 의 $0<|z|$ 에서의 로랑 급수를 $\dfrac{1}{z^3}$ 항까지 쓰고, $z=0$ 의 특이점 종류와 양의 방향 원 $|z|=1$ 위의 $\displaystyle\oint f(z)\,dz$ 를 구하시오.",
  hint=r"$\sin\frac1z=\frac1z-\frac{1}{3!z^3}+\cdots$ 에 $(z+1)$ 을 곱해 같은 차수끼리 모아요.",
  ans=r"$1+\dfrac1z-\dfrac{1}{6z^2}-\dfrac{1}{6z^3}+\cdots$, 본질적 특이점, $\displaystyle\oint f\,dz=2\pi i$",
  sol=[r"$(z+1)\left(\frac1z-\frac{1}{6z^3}+\frac{1}{120z^5}-\cdots\right)=1+\frac1z-\frac{1}{6z^2}-\frac{1}{6z^3}+\cdots$",
       r"음의 거듭제곱 항이 무한히 많아 본질적 특이점 (유수 공식은 못 쓰고 급수에서 읽어요)",
       r"$\operatorname{Res}(f,0)=1$ → $\oint f\,dz=2\pi i$"],
  check=_c)


def _c():
    s = series(1/(w*(w + 2*I)), w, 0, 2).removeO()
    assert EQ(s - (1/(2*I*w) + R(1, 4) + I*w/8), 0)
P(id="F4-108", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z^2+1}$ 을 $0<|z-i|<2$ 에서 로랑 급수로 전개하시오. (처음 세 항과 일반항)",
  hint=r"$z^2+1=(z-i)(z+i)$, $\ z+i=2i+(z-i)$. $\frac{1}{z+i}=\frac{1}{2i}\cdot\frac{1}{1+\frac{z-i}{2i}}$ 을 기하급수로 펼쳐요.",
  ans=r"$\displaystyle\sum_{k=0}^\infty\frac{(-1)^k}{(2i)^{k+1}}(z-i)^{k-1}=-\frac{i}{2(z-i)}+\frac14+\frac{i}{8}(z-i)-\cdots$",
  sol=[r"$\frac{1}{z+i}=\frac{1}{2i}\sum_{k=0}^\infty\left(-\frac{z-i}{2i}\right)^k=\sum_{k=0}^\infty\frac{(-1)^k(z-i)^k}{(2i)^{k+1}}$ ($|z-i|<2$)",
       r"$\frac{1}{z-i}$ 을 곱해 $\sum\frac{(-1)^k}{(2i)^{k+1}}(z-i)^{k-1}$",
       r"$k=0$: $\frac{1}{2i}=-\frac i2$, $\ k=1$: $-\frac{1}{(2i)^2}=\frac14$, $\ k=2$: $\frac{1}{(2i)^3}=\frac i8$. 수렴 범위 $2$ 는 다른 특이점 $-i$ 까지의 거리"],
  check=_c)


# ───────── 19.4 영점과 극점 ─────────
def _c():
    f = z/sin(z)
    assert limit(f, z, 0) == 1
    for n0 in (1, 2, -1, 3):
        assert EQ(residue(f, z, n0*pi), (-1)**n0*n0*pi)
P(id="F4-109", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4–19.5 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{z}{\sin z}$ 의 특이점을 모두 분류하고, 극점에서의 유수를 구하시오.",
  hint=r"$\sin z=0$ 인 점은 $z=n\pi$. $n=0$ 일 때는 분자도 $0$ 이라 따로 봐야 해요.",
  ans=r"$z=0$: 제거가능 특이점,  $z=n\pi\ (n\ne0)$: 1차 극점, $\operatorname{Res}(f,n\pi)=(-1)^nn\pi$",
  sol=[r"$z=0$: 분자·분모 모두 1차 영점 → 상쇄, $\lim_{z\to0}\frac{z}{\sin z}=1$ → 제거가능",
       r"$z=n\pi\ (n\ne0)$: 분모는 1차 영점, 분자 $n\pi\ne0$ → 1차 극점",
       r"$\operatorname{Res}(f,n\pi)=\frac{z}{\cos z}\Big|_{z=n\pi}=\frac{n\pi}{(-1)^n}=(-1)^nn\pi$"],
  check=_c)


def _c():
    f = z*(exp(z) - 1)**2/sin(z)**3
    assert limit(f, z, 0) == 1
    L = limit((z - pi)**3*f, z, pi)
    assert EQ(L, -pi*(exp(pi) - 1)**2)
P(id="F4-110", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{z\left(e^z-1\right)^2}{\sin^3z}$ 의 특이점 $z=0$ 과 $z=\pi$ 를 각각 분류하시오.",
  hint=r"각 점에서 분자의 영점 차수와 분모의 영점 차수를 세요. $e^z-1$ 과 $\sin z$ 는 $z=0$ 에서 1차 영점이에요.",
  ans=r"$z=0$: 제거가능 특이점 (극한 $1$),  $z=\pi$: 3차 극점",
  sol=[r"$z=0$: 분자 $z(e^z-1)^2$ 은 $1+2=3$ 차 영점, 분모 $\sin^3z$ 도 3차 영점 → 상쇄되어 제거가능, $\lim_{z\to0}f=1$",
       r"$z=\pi$: 분모는 3차 영점, 분자 $\pi(e^\pi-1)^2\ne0$ → 3차 극점"],
  check=_c)


# ───────── 19.5 유수와 유수 정리 ─────────
def _c():
    assert residue(cos(z)/(sin(z)*z**2), z, 0) == -R(1, 3)
    assert NEAR(contour(lambda q: mp.cot(q)/q**2, 0, 1), complex(-2*pi*I/3))
P(id="F4-111", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 연습문제 유형 · 새 문제",
  q=r"$\cot z=\dfrac1z-\dfrac z3-\dfrac{z^3}{45}-\cdots$ 를 이용해 $f(z)=\dfrac{\cot z}{z^2}$ 의 $z=0$ 에서의 유수를 구하고, 양의 방향 원 $|z|=1$ 위의 $\displaystyle\oint f(z)\,dz$ 를 구하시오.",
  hint=r"$z=0$ 은 3차 극점이라 미분 공식보다 급수가 편해요. $\frac{1}{z^2}$ 을 곱한 뒤 $\frac1z$ 의 계수를 읽어요.",
  ans=r"$\operatorname{Res}(f,0)=-\dfrac13$, $\ \displaystyle\oint f\,dz=-\dfrac{2\pi i}{3}$",
  sol=[r"$\frac{\cot z}{z^2}=\frac{1}{z^3}-\frac{1}{3z}-\frac{z}{45}-\cdots$",
       r"$\frac1z$ 의 계수: $-\frac13$",
       r"$|z|=1$ 안의 특이점은 $z=0$ 뿐($\pm\pi$ 는 밖) → $2\pi i\cdot\left(-\frac13\right)=-\frac{2\pi i}{3}$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda q: q**5/(q**6 - 1), 0, 2), complex(2*pi*I))
    z0 = symbols('z0')
    assert simplify(z0**5/diff(z0**6 - 1, z0)) == R(1, 6)
P(id="F4-112", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{z^5}{z^6-1}\,dz$ 를 구하시오.",
  hint=r"$z^6=1$ 의 여섯 근이 모두 원 안에 있어요. 각 근 $z_k$ 에서 $\operatorname{Res}=\frac{g(z_k)}{h'(z_k)}=\frac{z_k^5}{6z_k^5}$.",
  ans=r"$2\pi i$",
  sol=[r"$z^6-1=0$ 의 근 $z_k$ ($k=0,\dots,5$) 는 모두 $|z_k|=1<2$, 각각 1차 극점",
       r"$\operatorname{Res}(f,z_k)=\frac{z_k^5}{6z_k^5}=\frac16$ (근의 값과 무관)",
       r"$2\pi i\cdot6\cdot\frac16=2\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda q: 1/(q**4 + 1), 1, 1), complex(-sqrt(2)*pi*I/2))
    assert abs(mp.expj(mp.pi/4) - 1) < 1 < abs(mp.expj(3*mp.pi/4) - 1)
P(id="F4-113", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z-1|=1$ 에 대하여 $\displaystyle\oint\frac{dz}{z^4+1}$ 를 구하시오.",
  hint=r"$z^4=-1$ 의 근 $e^{\pm i\pi/4},\ e^{\pm3i\pi/4}$ 중 원 $|z-1|=1$ 안에 있는 것은 오른쪽 반평면의 두 개예요. $\operatorname{Res}=\frac{1}{4z_0^3}=-\frac{z_0}{4}$.",
  ans=r"$-\dfrac{\sqrt2}{2}\pi i$",
  sol=[r"$|e^{\pm i\pi/4}-1|=2\sin\frac\pi8<1$ (안), $\ |e^{\pm3i\pi/4}-1|=2\sin\frac{3\pi}8>1$ (밖)",
       r"$\operatorname{Res}(f,z_0)=\frac{1}{4z_0^3}=\frac{z_0}{4z_0^4}=-\frac{z_0}{4}$",
       r"합: $-\frac14\left(e^{i\pi/4}+e^{-i\pi/4}\right)=-\frac{\sqrt2}{4}$ → $2\pi i\cdot\left(-\frac{\sqrt2}{4}\right)=-\frac{\sqrt2}{2}\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda q: mp.exp(1/q)/(q - 1), 0, 2), complex(2*pi*I))
    s = expand(-series(1/(1 - z), z, 0, 12).removeO()*series(exp(w), w, 0, 12).removeO().subs(w, 1/z))
    assert abs(float(s.coeff(z, -1)) - (1 - float(E))) < 1e-6
P(id="F4-114", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{e^{1/z}}{z-1}\,dz$ 를 구하시오.",
  hint=r"원 안의 특이점은 1차 극점 $z=1$ 과 본질적 특이점 $z=0$. $z=0$ 근처($|z|<1$)에서는 $\frac{1}{z-1}=-\sum z^j$ 와 $e^{1/z}=\sum\frac{1}{k!z^k}$ 를 곱해 $\frac1z$ 의 계수를 모아요.",
  ans=r"$2\pi i$",
  sol=[r"$\operatorname{Res}(f,1)=e^{1/1}=e$",
       r"$z=0$: $-\left(\sum_{j\ge0}z^j\right)\left(\sum_{k\ge0}\frac{1}{k!z^k}\right)$ 에서 $\frac1z$ 항은 $k=j+1$ 일 때 → 계수 $-\sum_{k=1}^\infty\frac{1}{k!}=-(e-1)$",
       r"$2\pi i\left[e-(e-1)\right]=2\pi i$"],
  check=_c)


# ───────── 19.6 실수 적분의 계산 ─────────
def _c():
    v = mp.quad(lambda t0: 1/(5 + 4*mp.cos(t0))**2, [0, mp.pi, 2*mp.pi])
    assert abs(v - 10*mp.pi/27) < 1e-12
    f = z/(I*(2*z**2 + 5*z + 2)**2)
    assert EQ(2*pi*I*residue(f, z, -R(1, 2)), 10*pi/27)
P(id="F4-115", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 예제 유형 · 새 문제",
  q=r"복소적분을 이용해 $\displaystyle\int_0^{2\pi}\frac{d\theta}{(5+4\cos\theta)^2}$ 를 구하시오.",
  hint=r"$z=e^{i\theta}$: $5+4\cos\theta=\frac{2z^2+5z+2}{z}$ → $\oint\frac{z\,dz}{i(2z^2+5z+2)^2}=\oint\frac{z\,dz}{4i\left(z+\frac12\right)^2(z+2)^2}$. 단위원 안에는 2차 극점 $z=-\frac12$.",
  ans=r"$\dfrac{10\pi}{27}$",
  sol=[r"$\frac{1}{(5+4\cos\theta)^2}d\theta=\frac{z^2}{(2z^2+5z+2)^2}\cdot\frac{dz}{iz}=\frac{z\,dz}{4i\left(z+\frac12\right)^2(z+2)^2}$",
       r"$\frac{d}{dz}\frac{z}{(z+2)^2}=\frac{2-z}{(z+2)^3}$ → $z=-\frac12$ 에서 $\frac{5/2}{27/8}=\frac{20}{27}$ → $\operatorname{Res}=\frac{1}{4i}\cdot\frac{20}{27}=\frac{5}{27i}$",
       r"$2\pi i\cdot\frac{5}{27i}=\frac{10\pi}{27}$"],
  check=_c)


def _c():
    v = mp.quad(lambda t0: mp.cos(2*t0)/(5 - 4*mp.cos(t0)), [0, mp.pi, 2*mp.pi])
    assert abs(v - mp.pi/6) < 1e-12
    f = -(z**4 + 1)/(2*I*z**2*(2*z - 1)*(z - 2))
    assert EQ(residue(f, z, 0), -5/(8*I)) and EQ(residue(f, z, R(1, 2)), 17/(24*I))
P(id="F4-116", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 연습문제 유형 · 새 문제",
  q=r"복소적분을 이용해 $\displaystyle\int_0^{2\pi}\frac{\cos2\theta}{5-4\cos\theta}\,d\theta$ 를 구하시오.",
  hint=r"$\cos2\theta=\frac{z^2+z^{-2}}{2}$, $\cos\theta=\frac{z+z^{-1}}{2}$ → $\oint\frac{-(z^4+1)}{2iz^2(2z-1)(z-2)}dz$. 단위원 안의 극점은 $z=0$ (2차) 과 $z=\frac12$.",
  ans=r"$\dfrac\pi6$",
  sol=[r"$\frac{(z^4+1)/(2z^2)}{5-2(z+z^{-1})}\cdot\frac{dz}{iz}=\frac{z^4+1}{2iz^2(-2z^2+5z-2)}dz=\frac{-(z^4+1)}{2iz^2(2z-1)(z-2)}dz$",
       r"$\operatorname{Res}\left(\frac12\right)=\frac{-(17/16)}{2i\cdot\frac14\cdot2\cdot\left(-\frac32\right)}=\frac{17}{24i}$, $\ \operatorname{Res}(0)=-\frac{1}{2i}\cdot\frac{d}{dz}\frac{z^4+1}{2z^2-5z+2}\Big|_0=-\frac{1}{2i}\cdot\frac54=-\frac{5}{8i}$",
       r"$2\pi i\left(\frac{17}{24i}-\frac{15}{24i}\right)=2\pi\cdot\frac{1}{12}=\frac\pi6$"],
  check=_c)


def _c():
    assert EQ(2*pi*I*residue(exp(I*z)/(z**2 + 1)**2, z, I), pi/E)
    v = 2*mp.quadosc(lambda u: mp.cos(u)/(u*u + 1)**2, [0, mp.inf], omega=1)
    assert abs(v - mp.pi/mp.e) < 1e-10
P(id="F4-117", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 연습문제 유형 · 새 문제",
  q=r"유수 정리를 이용해 $\displaystyle\int_{-\infty}^{\infty}\frac{\cos x}{(x^2+1)^2}\,dx$ 를 구하시오.",
  hint=r"$\oint\frac{e^{iz}}{(z^2+1)^2}dz$ 를 상반평면 반원에서 계산하고 실수부를 취해요. $z=i$ 는 2차 극점: $\frac{d}{dz}\frac{e^{iz}}{(z+i)^2}$.",
  ans=r"$\dfrac\pi e$",
  sol=[r"$\frac{d}{dz}\frac{e^{iz}}{(z+i)^2}=\frac{e^{iz}\left[i(z+i)-2\right]}{(z+i)^3}$ → $z=i$: $\frac{e^{-1}(-4)}{(2i)^3}=\frac{e^{-1}}{2i}$",
       r"$\int_{-\infty}^\infty\frac{e^{ix}}{(x^2+1)^2}dx=2\pi i\cdot\frac{1}{2ie}=\frac\pi e$ (반원 위 적분은 $R\to\infty$ 에서 $0$)",
       r"실수부: $\int_{-\infty}^\infty\frac{\cos x}{(x^2+1)^2}dx=\frac\pi e$"],
  check=_c)


def _c():
    f = 1/(z**6 + 1)
    tot = sum(residue(f, z, p0) for p0 in (exp(I*pi/6), I, exp(5*I*pi/6)))
    assert EQ(2*pi*I*tot, 2*pi/3)
    assert abs(mp.quad(lambda u: 1/(u**6 + 1), [0, 1, mp.inf]) - mp.pi/3) < 1e-12
P(id="F4-118", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 연습문제 유형 · 새 문제",
  q=r"유수 정리를 이용해 $\displaystyle\int_0^\infty\frac{dx}{x^6+1}$ 을 구하시오.",
  hint=r"우함수라 $\frac12\int_{-\infty}^\infty$. 상반평면의 극점은 $e^{i\pi/6},\ i,\ e^{5i\pi/6}$ 이고 $\operatorname{Res}=\frac{1}{6z_0^5}=-\frac{z_0}{6}$.",
  ans=r"$\dfrac\pi3$",
  sol=[r"$z^6=-1$ → 상반평면의 근 $z_0=e^{i\pi/6},\ e^{i\pi/2},\ e^{5i\pi/6}$, $\ \operatorname{Res}=\frac{1}{6z_0^5}=\frac{z_0}{6z_0^6}=-\frac{z_0}{6}$",
       r"$z_0$ 의 합: $\left(\frac{\sqrt3}{2}+\frac i2\right)+i+\left(-\frac{\sqrt3}{2}+\frac i2\right)=2i$ → 유수의 합 $-\frac i3$",
       r"$\int_{-\infty}^\infty\frac{dx}{x^6+1}=2\pi i\cdot\left(-\frac i3\right)=\frac{2\pi}{3}$ → $\int_0^\infty=\frac\pi3$"],
  check=_c)


def _c():
    assert residue(exp(I*z)/z, z, 0) == 1
    v = 2*mp.quadosc(lambda u: mp.sin(u)/u, [0, mp.inf], omega=1)
    assert abs(v - mp.pi) < 1e-10
P(id="F4-119", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 예제 (우회 경로) 유형 · 새 문제",
  q=r"우회 경로(실수축 위의 극점 $z=0$ 을 작은 반원으로 피해 가는 상반평면 경로)를 이용해 $\text{P.V.}\displaystyle\int_{-\infty}^\infty\frac{e^{ix}}{x}\,dx$ 를 구하고, 이로부터 $\displaystyle\int_{-\infty}^\infty\frac{\sin x}{x}\,dx$ 를 구하시오.",
  hint=r"실수축 위의 1차 극점은 유수의 절반만 기여해요: $\text{P.V.}\int=\pi i\operatorname{Res}(f,0)$ (상반평면에 다른 극점이 없을 때).",
  ans=r"$\text{P.V.}\displaystyle\int_{-\infty}^\infty\frac{e^{ix}}{x}dx=\pi i$, $\ \displaystyle\int_{-\infty}^\infty\frac{\sin x}{x}dx=\pi$",
  sol=[r"$f(z)=\frac{e^{iz}}{z}$: 닫힌 경로 안에 극점이 없어 $\oint f=0$. 큰 반원 위 적분은 $R\to\infty$ 에서 $0$ (분모 차수 $\ge$ 분자 차수 $+1$)",
       r"작은 반원(시계 방향)의 기여는 $-\pi i\operatorname{Res}(f,0)=-\pi i$ → $\text{P.V.}\int_{-\infty}^\infty\frac{e^{ix}}{x}dx=\pi i$",
       r"허수부: $\int_{-\infty}^\infty\frac{\sin x}{x}dx=\pi$ (실수부 $\text{P.V.}\int\frac{\cos x}{x}dx=0$ 은 기함수라 당연)"],
  check=_c)


def _c():
    f = exp(I*z)/(z**2 - 1)
    val = pi*I*(residue(f, z, 1) + residue(f, z, -1))
    assert EQ(val, -pi*sin(1))
    g = lambda u: mp.cos(u)/(u + 1)
    pv02 = mp.quad(lambda u: (g(u) - g(1))/(u - 1) if abs(u - 1) > 1e-12 else mp.diff(g, 1), [0, 1, 2])
    tail = _osc(lambda u: mp.cos(u)/(u*u - 1), 2, 1)
    assert abs(2*(pv02 + tail) - (-mp.pi*mp.sin(1))) < 1e-8
P(id="F4-120", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 연습문제 (우회 경로) 유형 · 새 문제",
  q=r"우회 경로를 이용해 코시 주값 $\text{P.V.}\displaystyle\int_{-\infty}^\infty\frac{\cos x}{x^2-1}\,dx$ 를 구하시오.",
  hint=r"$f(z)=\frac{e^{iz}}{z^2-1}$ 의 극점 $z=\pm1$ 이 모두 실수축 위에 있어요. $\text{P.V.}\int f\,dx=\pi i\left[\operatorname{Res}(f,1)+\operatorname{Res}(f,-1)\right]$ 의 실수부를 취해요.",
  ans=r"$-\pi\sin1$",
  sol=[r"$\operatorname{Res}(f,1)=\frac{e^{i}}{2}$, $\ \operatorname{Res}(f,-1)=\frac{e^{-i}}{-2}$",
       r"$\text{P.V.}\int_{-\infty}^\infty\frac{e^{ix}}{x^2-1}dx=\pi i\cdot\frac{e^i-e^{-i}}{2}=\pi i\cdot i\sin1=-\pi\sin1$",
       r"이 값이 실수이므로 $\text{P.V.}\int\frac{\cos x}{x^2-1}dx=-\pi\sin1$ (사인 쪽은 기함수라 $0$)"],
  check=_c)
