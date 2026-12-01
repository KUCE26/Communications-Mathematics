"""기말 1단계 · 기본 추가분 — Ch.18 복소 적분: F1-82 ~ F1-99"""
from lib import *  # noqa: F401,F403


# ───────── 18.1 복소 선적분 ─────────
def _c():
    assert integrate((1 - I)*t*(1 + I), (t, 0, 1)) == 1
    assert NEAR(seg(lambda w: mp.conj(w), 0, 1 + 1j), 1)
P(id="F1-82", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 기본 공식 · 새 문제",
  q=r"$C$ 가 $0$ 에서 $1+i$ 까지의 선분일 때 $\displaystyle\int_C\bar z\,dz$ 를 구하시오.",
  hint=r"$z(t)=(1+i)t\ (0\le t\le1)$ 로 매개화하면 $\bar z=(1-i)t$, $dz=(1+i)\,dt$ 예요.",
  ans=r"$1$",
  sol=[r"$z(t)=(1+i)t$, $\ \bar z=(1-i)t$, $\ dz=(1+i)\,dt$",
       r"$\int_C\bar z\,dz=\int_0^1(1-i)(1+i)t\,dt=\int_0^12t\,dt=1$"],
  check=_c)


def _c():
    assert integrate(t*(2 + I), (t, 0, 1)) == (2 + I)/2
    assert NEAR(seg(lambda w: w.imag, 0, 2 + 1j), complex((2 + I)/2))
P(id="F1-83", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 기본 공식 · 새 문제",
  q=r"$C$ 가 $0$ 에서 $2+i$ 까지의 선분일 때 $\displaystyle\int_C\operatorname{Im}(z)\,dz$ 를 구하시오.",
  hint=r"$z(t)=(2+i)t$ 로 두면 $\operatorname{Im}z=t$, $dz=(2+i)\,dt$.",
  ans=r"$1+\dfrac i2$",
  sol=[r"$z(t)=(2+i)t\ (0\le t\le1)$ → $\operatorname{Im}z=t$, $dz=(2+i)\,dt$",
       r"$\int_0^1t(2+i)\,dt=\frac{2+i}{2}=1+\frac i2$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: 1/w, 0, 2), complex(2*pi*I))
P(id="F1-84", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 기본 공식 · 새 문제",
  q=r"양의 방향 원 $C:\ |z|=2$ 를 $z(t)=2e^{it}\ (0\le t\le2\pi)$ 로 매개화하여 $\displaystyle\oint_C\frac{dz}{z}$ 를 직접 계산하시오.",
  hint=r"$dz=2ie^{it}\,dt$ 를 넣으면 피적분함수가 상수가 돼요.",
  ans=r"$2\pi i$",
  sol=[r"$\frac{dz}{z}=\frac{2ie^{it}}{2e^{it}}\,dt=i\,dt$",
       r"$\oint_C\frac{dz}{z}=\int_0^{2\pi}i\,dt=2\pi i$ (반지름과 무관)"],
  check=_c)


def _c():
    assert integrate(t**2*I, (t, 0, 1)) == I/3
    assert NEAR(seg(lambda w: abs(w)**2, 0, 1j), complex(I/3))
P(id="F1-85", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 기본 공식 · 새 문제",
  q=r"$C$ 가 $0$ 에서 $i$ 까지의 선분일 때 $\displaystyle\int_C|z|^2\,dz$ 를 구하시오.",
  hint=r"$z(t)=it\ (0\le t\le1)$ 이면 $|z|^2=t^2$, $dz=i\,dt$.",
  ans=r"$\dfrac i3$",
  sol=[r"$z(t)=it$ → $|z|^2=t^2$, $dz=i\,dt$",
       r"$\int_0^1t^2\cdot i\,dt=\frac i3$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: w**2, 0, 1), 0) and NEAR(contour(lambda w: w**-2, 0, 1), 0)
    assert integrate(exp(3*I*t)*I, (t, 0, 2*pi)) == 0 and integrate(exp(-I*t)*I, (t, 0, 2*pi)) == 0
P(id="F1-86", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 기본 공식 · 새 문제",
  q=r"양의 방향 단위원 $C:\ |z|=1$ 에 대하여 (a) $\displaystyle\oint_Cz^2\,dz$ 와 (b) $\displaystyle\oint_C\frac{dz}{z^2}$ 를 $z=e^{it}$ 로 매개화하여 구하시오.",
  hint=r"$z^n\,dz=e^{int}\cdot ie^{it}\,dt=ie^{i(n+1)t}\,dt$. $n+1\ne0$ 이면 한 주기 적분은 $0$ 이에요.",
  ans=r"(a) $0$ $\quad$ (b) $0$",
  sol=[r"(a) $\int_0^{2\pi}ie^{3it}\,dt=\left[\frac{e^{3it}}{3}\right]_0^{2\pi}=0$",
       r"(b) $\int_0^{2\pi}ie^{-it}\,dt=\left[-e^{-it}\right]_0^{2\pi}=0$",
       r"$\oint_{|z|=1}z^n\,dz$ 는 $n=-1$ 일 때만 $2\pi i$, 나머지 정수 $n$ 에서는 $0$ 이에요."],
  check=_c)


# ───────── 18.2 코시-구르사 정리 ─────────
def _c():
    assert NEAR(contour(lambda w: mp.exp(w)/(w - 3), 0, 1), 0)
P(id="F1-87", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 기본 공식 · 새 문제",
  q=r"양의 방향 원 $|z|=1$ 에 대하여 $\displaystyle\oint\frac{e^z}{z-3}\,dz$ 를 구하시오.",
  hint=r"특이점 $z=3$ 이 원 안에 있는지 먼저 봐요.",
  ans=r"$0$",
  sol=[r"특이점은 $z=3$ 하나인데 $|3|>1$ 이라 원 밖이에요.",
       r"원과 그 내부에서 해석적 → 코시-구르사 정리에 의해 $0$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: w/(w*w + 4), 0, 1), 0)
P(id="F1-88", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 기본 공식 · 새 문제",
  q=r"양의 방향 원 $|z|=1$ 에 대하여 $\displaystyle\oint\frac{z}{z^2+4}\,dz$ 를 구하시오.",
  hint=r"분모가 $0$ 인 점은 $z=\pm2i$ 예요.",
  ans=r"$0$",
  sol=[r"$z^2+4=0$ → $z=\pm2i$, $|\pm2i|=2>1$ → 두 특이점 모두 원 밖",
       r"코시-구르사 정리에 의해 $0$"],
  check=_c)


def _c():
    v = polygon(lambda w: 1/(w - 1), [3 - 3j, 3 + 3j, -3 + 3j, -3 - 3j])
    assert NEAR(v, complex(2*pi*I))
P(id="F1-89", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 경로 변형 · 새 문제",
  q=r"$C$ 가 꼭짓점 $\pm3\pm3i$ 인 정사각형(양의 방향)일 때 $\displaystyle\oint_C\frac{dz}{z-1}$ 를 구하시오.",
  hint=r"$z=1$ 은 정사각형 안에 있어요. 경로를 $z=1$ 중심의 작은 원으로 바꿔도 값이 같아요(경로 변형 원리).",
  ans=r"$2\pi i$",
  sol=[r"$\frac{1}{z-1}$ 은 $z=1$ 을 뺀 곳에서 해석적 → $C$ 를 원 $|z-1|=1$ 로 변형해도 적분값이 같아요.",
       r"$\oint_{|z-1|=1}\frac{dz}{z-1}=2\pi i$"],
  check=_c)


def _c():
    f = lambda w: w**3 - 2*w + mp.exp(w)
    zt = lambda th: 2*mp.cos(th) + 1j*mp.sin(th)
    dz = lambda th: -2*mp.sin(th) + 1j*mp.cos(th)
    v = mp.quad(lambda th: f(zt(th))*dz(th), [0, mp.pi/2, mp.pi, 3*mp.pi/2, 2*mp.pi])
    assert abs(v) < 1e-10
P(id="F1-90", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 기본 공식 · 새 문제",
  q=r"$C$ 가 타원 $\dfrac{x^2}{4}+y^2=1$ (양의 방향)일 때 $\displaystyle\oint_C\left(z^3-2z+e^z\right)dz$ 를 구하시오.",
  hint=r"다항식과 $e^z$ 는 모든 점에서 해석적이에요. 경로 모양은 상관없어요.",
  ans=r"$0$",
  sol=[r"$z^3-2z+e^z$ 는 전해석함수 → 어떤 단순닫힌경로에서도 코시-구르사 정리에 의해 $0$"],
  check=_c)


# ───────── 18.3 경로 무관성 ─────────
def _c():
    assert expand(I**2 - 1) == -2
    assert NEAR(seg(lambda w: 2*w, 1, 1j), -2)
P(id="F1-91", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 기본 공식 · 새 문제",
  q=r"$1$ 에서 $i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\displaystyle\int_C2z\,dz$ 를 구하시오.",
  hint=r"$2z$ 의 역도함수는 $z^2$ 이에요.",
  ans=r"$-2$",
  sol=[r"$2z$ 는 전해석함수 → $\int_C2z\,dz=\left[z^2\right]_1^i$",
       r"$i^2-1^2=-1-1=-2$"],
  check=_c)


def _c():
    assert EQ(1 - cos(I), 1 - cosh(1))
    assert NEAR(seg(lambda w: mp.sin(w), 0, 1j), complex(1 - cosh(1)))
P(id="F1-92", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 기본 공식 · 새 문제",
  q=r"$0$ 에서 $i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\displaystyle\int_C\sin z\,dz$ 를 구하시오.",
  hint=r"역도함수는 $-\cos z$, $\ \cos i=\cosh1$ 이에요.",
  ans=r"$1-\cosh1$",
  sol=[r"$\int_C\sin z\,dz=\left[-\cos z\right]_0^i=-\cos i+\cos0$",
       r"$\cos i=\cosh1$ → $1-\cosh1$"],
  check=_c)


def _c():
    assert expand((1 + I)**2 + (1 + I)) == 1 + 3*I
    assert NEAR(seg(lambda w: 2*w + 1, 0, 1 + 1j), 1 + 3j)
P(id="F1-93", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 기본 공식 · 새 문제",
  q=r"$0$ 에서 $1+i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\displaystyle\int_C(2z+1)\,dz$ 를 구하시오.",
  hint=r"역도함수 $z^2+z$ 의 끝점 값을 계산해요. $(1+i)^2=2i$.",
  ans=r"$1+3i$",
  sol=[r"$\int_C(2z+1)\,dz=\left[z^2+z\right]_0^{1+i}$",
       r"$(1+i)^2+(1+i)=2i+1+i=1+3i$"],
  check=_c)


def _c():
    assert EQ(-1/I + 1, 1 + I)
    assert NEAR(seg(lambda w: 1/w**2, 1, 1j), 1 + 1j)
P(id="F1-94", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 기본 공식 · 새 문제",
  q=r"$C$ 가 $1$ 에서 $i$ 까지 가는, 원점을 지나지 않는 곡선일 때 $\displaystyle\int_C\frac{dz}{z^2}$ 를 구하시오.",
  hint=r"$\frac1{z^2}$ 은 $z\ne0$ 에서 역도함수 $-\frac1z$ 를 가져요. $\frac1i=-i$.",
  ans=r"$1+i$",
  sol=[r"$z\ne0$ 인 영역에서 $\left(-\frac1z\right)'=\frac1{z^2}$ → 원점을 피하는 한 경로에 무관",
       r"$\left[-\frac1z\right]_1^i=-\frac1i+1=i+1$"],
  check=_c)


# ───────── 18.4 코시 적분 공식 ─────────
def _c():
    assert NEAR(contour(lambda w: mp.cos(w)/w, 0, 2), complex(2*pi*I))
P(id="F1-95", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 기본 공식 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{\cos z}{z}\,dz$ 를 구하시오.",
  hint=r"$f(z)=\cos z$, $z_0=0$ 인 코시 적분 공식이에요.",
  ans=r"$2\pi i$",
  sol=[r"$z_0=0$ 은 원 안, $f(z)=\cos z$ 는 전해석함수",
       r"$\oint\frac{\cos z}{z}\,dz=2\pi i\cos0=2\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: w*w/(w - 1), 0, 2), complex(2*pi*I))
P(id="F1-96", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 기본 공식 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{z^2}{z-1}\,dz$ 를 구하시오.",
  hint=r"$f(z)=z^2$, $z_0=1$. $\oint\frac{f(z)}{z-z_0}\,dz=2\pi if(z_0)$.",
  ans=r"$2\pi i$",
  sol=[r"$|1|<2$ → $z_0=1$ 은 원 안, $f(z)=z^2$",
       r"$2\pi if(1)=2\pi i\cdot1=2\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: 1/(w*w + 1), 1j, 1), complex(pi))
P(id="F1-97", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 기본 공식 · 새 문제",
  q=r"양의 방향 원 $|z-i|=1$ 에 대하여 $\displaystyle\oint\frac{dz}{z^2+1}$ 를 구하시오.",
  hint=r"$\frac{1}{z^2+1}=\frac{1/(z+i)}{z-i}$. 원 안의 특이점은 $z=i$ 뿐이에요.",
  ans=r"$\pi$",
  sol=[r"특이점 $z=\pm i$ 중 원 $|z-i|=1$ 안에는 $z=i$ 만 있어요 ($|-i-i|=2>1$).",
       r"$f(z)=\frac{1}{z+i}$ 로 두면 $\oint\frac{f(z)}{z-i}\,dz=2\pi if(i)=2\pi i\cdot\frac{1}{2i}=\pi$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: mp.exp(w)/w**2, 0, 1), complex(2*pi*I))
P(id="F1-98", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 기본 공식 · 새 문제",
  q=r"양의 방향 원 $|z|=1$ 에 대하여 $\displaystyle\oint\frac{e^z}{z^2}\,dz$ 를 구하시오.",
  hint=r"도함수에 대한 코시 적분 공식: $\oint\frac{f(z)}{(z-z_0)^{n+1}}\,dz=\frac{2\pi i}{n!}f^{(n)}(z_0)$, 여기서 $n=1$.",
  ans=r"$2\pi i$",
  sol=[r"$f(z)=e^z$, $z_0=0$, $n=1$",
       r"$\oint\frac{e^z}{z^2}\,dz=\frac{2\pi i}{1!}f'(0)=2\pi i\cdot e^0=2\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: mp.sin(w)/(w - mp.pi/2), 0, 2), complex(2*pi*I))
P(id="F1-99", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 기본 공식 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{\sin z}{z-\frac\pi2}\,dz$ 를 구하시오.",
  hint=r"$\frac\pi2\approx1.57<2$ 라 $z_0=\frac\pi2$ 는 원 안에 있어요.",
  ans=r"$2\pi i$",
  sol=[r"$z_0=\frac\pi2$ 는 원 $|z|=2$ 안, $f(z)=\sin z$",
       r"$2\pi if\left(\frac\pi2\right)=2\pi i\sin\frac\pi2=2\pi i$"],
  check=_c)
