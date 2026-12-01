"""기말 2단계 · 표준 추가분 — Ch.18 복소 적분: F2-82 ~ F2-99"""
from lib import *  # noqa: F401,F403


# ───────── 18.1 복소 선적분 ─────────
def _c():
    assert integrate(expand((t - I*t**2)*(1 + 2*I*t)), (t, 0, 1)) == 1 + I/3
P(id="F2-82", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 예제 1 유형 · 새 문제",
  q=r"$C$ 가 포물선 $y=x^2$ 을 따라 $0$ 에서 $1+i$ 까지 가는 곡선일 때 $\displaystyle\int_C\bar z\,dz$ 를 구하시오.",
  hint=r"$z(t)=t+it^2\ (0\le t\le1)$ → $\bar z=t-it^2$, $dz=(1+2it)\,dt$.",
  ans=r"$1+\dfrac i3$",
  sol=[r"$\bar z\,dz=(t-it^2)(1+2it)\,dt=\left[(t+2t^3)+it^2\right]dt$",
       r"$\int_0^1(t+2t^3)\,dt+i\int_0^1t^2\,dt=\left(\frac12+\frac12\right)+\frac i3=1+\frac i3$",
       r"(선분을 따라가면 $1$ 이었어요. $\bar z$ 는 해석적이 아니라 경로에 따라 값이 달라요.)"],
  check=_c)


def _c():
    assert integrate(expand(((1 - t)**2 + I*t**3)*(-1 + I)), (t, 0, 1)) == -R(7, 12) + I/12
P(id="F2-83", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 예제 유형 · 새 문제",
  q=r"$C$ 가 $1$ 에서 $i$ 까지의 선분일 때 $\displaystyle\int_C(x^2+iy^3)\,dz$ 를 구하시오.",
  hint=r"$z(t)=(1-t)+it\ (0\le t\le1)$ → $x=1-t$, $y=t$, $dz=(-1+i)\,dt$.",
  ans=r"$-\dfrac7{12}+\dfrac{i}{12}$",
  sol=[r"$\int_0^1\left[(1-t)^2+it^3\right](-1+i)\,dt=(-1+i)\left(\frac13+\frac i4\right)$",
       r"$=-\frac13-\frac i4+\frac i3+\frac{i^2}{4}=-\frac7{12}+\frac i{12}$"],
  check=_c)


def _c():
    v = mp.quad(lambda th: mp.conj(2*mp.expj(th))*2j*mp.expj(th), [0, mp.pi])
    assert NEAR(v, complex(4*pi*I))
P(id="F2-84", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 예제 유형 · 새 문제",
  q=r"$C$ 가 원 $|z|=2$ 의 위쪽 반($2$ 에서 $-2$ 까지, 반시계 방향)일 때 $\displaystyle\int_C\bar z\,dz$ 를 구하시오.",
  hint=r"$z=2e^{i\theta}\ (0\le\theta\le\pi)$ → $\bar z=2e^{-i\theta}$, $dz=2ie^{i\theta}\,d\theta$.",
  ans=r"$4\pi i$",
  sol=[r"$\bar z\,dz=2e^{-i\theta}\cdot2ie^{i\theta}\,d\theta=4i\,d\theta$",
       r"$\int_0^\pi4i\,d\theta=4\pi i$"],
  check=_c)


def _c():
    mx = max(abs(mp.exp(3*mp.expj(th))/(3*mp.expj(th) + 1)) for th in mp.linspace(0, 2*mp.pi, 721))
    assert mx <= mp.e**3/2 + 1e-9
    actual = abs(contour(lambda w: mp.exp(w)/(w + 1), 0, 3))
    assert abs(actual - 2*mp.pi/mp.e) < 1e-9 and actual <= 3*mp.pi*mp.e**3
P(id="F2-85", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 예제 (ML 부등식) 유형 · 새 문제",
  q=r"$C$ 가 원 $|z|=3$ 일 때 ML 부등식으로 $\left|\displaystyle\oint_C\frac{e^z}{z+1}\,dz\right|$ 의 상계를 구하시오.",
  hint=r"$|e^z|=e^x\le e^3$, 삼각부등식 $|z+1|\ge|z|-1$, 길이 $L=2\pi\cdot3$.",
  ans=r"$\left|\displaystyle\oint_C\frac{e^z}{z+1}\,dz\right|\le3\pi e^3$",
  sol=[r"원 위에서 $|e^z|=e^{x}\le e^3$, $\ |z+1|\ge|z|-1=2$ → $\left|\frac{e^z}{z+1}\right|\le\frac{e^3}{2}=M$",
       r"$L=6\pi$ → $ML=\frac{e^3}{2}\cdot6\pi=3\pi e^3$",
       r"(실제 값은 코시 적분 공식으로 $2\pi ie^{-1}$, 크기 $\frac{2\pi}{e}$ 로 상계보다 훨씬 작아요.)"],
  check=_c)


def _c():
    v = seg(lambda w: w.real, 0, 1) + seg(lambda w: w.real, 1, 1 + 1j)
    assert NEAR(v, 0.5 + 1j)
P(id="F2-86", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 예제 유형 · 새 문제",
  q=r"$C$ 가 $0$ 에서 $1$ 까지, 이어서 $1$ 에서 $1+i$ 까지 가는 꺾은선일 때 $\displaystyle\int_C\operatorname{Re}(z)\,dz$ 를 구하고, 선분 $0\to1+i$ 를 따라간 값 $\dfrac{1+i}2$ 와 비교하시오.",
  hint=r"두 선분을 따로 매개화해요: $z=t$ 와 $z=1+it$ ($0\le t\le1$).",
  ans=r"$\dfrac12+i$ — 선분을 따라간 값 $\dfrac{1+i}{2}$ 와 달라요 (경로 의존).",
  sol=[r"$C_1$: $z=t$, $\operatorname{Re}z=t$, $dz=dt$ → $\int_0^1t\,dt=\frac12$",
       r"$C_2$: $z=1+it$, $\operatorname{Re}z=1$, $dz=i\,dt$ → $\int_0^1i\,dt=i$",
       r"합 $\frac12+i\ne\frac{1+i}{2}$: $\operatorname{Re}z$ 는 해석적이 아니라 적분이 경로에 따라 달라요."],
  check=_c)


# ───────── 18.2 코시-구르사 정리 ─────────
def _c():
    assert NEAR(contour(lambda w: 1/(w*w + w), 0, 2), 0)
    assert EQ(apart(1/(z**2 + z), z) - (1/z - 1/(z + 1)), 0)
P(id="F2-87", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 예제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{dz}{z^2+z}$ 를 부분분수와 $\displaystyle\oint\frac{dz}{z-z_0}=2\pi i$ ($z_0$ 가 경로 안)를 이용해 구하시오.",
  hint=r"$\frac{1}{z(z+1)}=\frac1z-\frac{1}{z+1}$. 두 특이점 $0$, $-1$ 이 모두 원 안에 있어요.",
  ans=r"$0$",
  sol=[r"$\frac{1}{z^2+z}=\frac1z-\frac{1}{z+1}$",
       r"$z=0$, $z=-1$ 모두 $|z|=2$ 안 → $\oint\frac{dz}{z}-\oint\frac{dz}{z+1}=2\pi i-2\pi i=0$",
       r"특이점이 안에 있어도 적분이 $0$ 일 수 있어요 (코시-구르사의 역은 성립하지 않음)."],
  check=_c)


def _c():
    f = lambda w: (4*w - 2)/(w*w - w - 2)
    assert EQ(apart((4*z - 2)/(z**2 - z - 2), z) - (2/(z - 2) + 2/(z + 1)), 0)
    assert NEAR(contour(f, 2, 1), complex(4*pi*I)) and NEAR(contour(f, 0, 3), complex(8*pi*I))
P(id="F2-88", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 예제 4 유형 · 새 문제",
  q=r"$\displaystyle\oint_C\frac{4z-2}{z^2-z-2}\,dz$ 를 (a) $C:\ |z-2|=1$, (b) $C:\ |z|=3$ (모두 양의 방향)에 대하여 구하시오.",
  hint=r"$\frac{4z-2}{(z-2)(z+1)}=\frac{2}{z-2}+\frac{2}{z+1}$. 경로마다 안에 들어오는 특이점이 달라요.",
  ans=r"(a) $4\pi i$ $\quad$ (b) $8\pi i$",
  sol=[r"부분분수: $\frac{4z-2}{(z-2)(z+1)}=\frac{2}{z-2}+\frac{2}{z+1}$",
       r"(a) $|z-2|=1$ 안에는 $z=2$ 만 → $2\cdot2\pi i+0=4\pi i$",
       r"(b) $|z|=3$ 안에는 $z=2,\ -1$ 모두 → $2\cdot2\pi i+2\cdot2\pi i=8\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: mp.exp(w) + 2/w - 3/w**2, 0, 2), complex(4*pi*I))
P(id="F2-89", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 예제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\left(e^z+\frac2z-\frac{3}{z^2}\right)dz$ 를 구하시오.",
  hint=r"항별로 나눠요. $\oint\frac{dz}{z^n}$ 은 $n=1$ 일 때만 $2\pi i$, 그 밖의 정수 $n$ 은 $0$.",
  ans=r"$4\pi i$",
  sol=[r"$\oint e^z\,dz=0$ (전해석함수)",
       r"$\oint\frac{2}{z}\,dz=2\cdot2\pi i=4\pi i$, $\ \oint\frac{3}{z^2}\,dz=0$",
       r"합: $4\pi i$"],
  check=_c)


# ───────── 18.3 경로 무관성 ─────────
def _c():
    assert NEAR(seg(lambda w: w*mp.exp(w*w), 0, 1 + 1j), complex((exp(2*I) - 1)/2))
P(id="F2-90", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 예제 유형 · 새 문제",
  q=r"$0$ 에서 $1+i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\displaystyle\int_Cze^{z^2}\,dz$ 를 구하시오.",
  hint=r"$\left(\frac12e^{z^2}\right)'=ze^{z^2}$. $(1+i)^2=2i$.",
  ans=r"$\dfrac{e^{2i}-1}{2}=\dfrac{\cos2-1}{2}+\dfrac{\sin2}{2}i$",
  sol=[r"$ze^{z^2}$ 은 전해석함수, 역도함수 $\frac12e^{z^2}$",
       r"$\left[\frac12e^{z^2}\right]_0^{1+i}=\frac12\left(e^{2i}-1\right)$"],
  check=_c)


def _c():
    assert expand(((1 + I)**4 - 1)/4) == -R(5, 4)
    assert NEAR(seg(lambda w: w**3, 1, 1 + 1j), -1.25)
P(id="F2-91", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 예제 유형 · 새 문제",
  q=r"$1$ 에서 $1+i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\displaystyle\int_Cz^3\,dz$ 를 구하시오.",
  hint=r"역도함수 $\frac{z^4}{4}$. $(1+i)^2=2i$ 이므로 $(1+i)^4=-4$.",
  ans=r"$-\dfrac54$",
  sol=[r"$\int_Cz^3\,dz=\left[\frac{z^4}{4}\right]_1^{1+i}=\frac{(1+i)^4-1}{4}$",
       r"$(1+i)^4=(2i)^2=-4$ → $\frac{-4-1}{4}=-\frac54$"],
  check=_c)


def _c():
    val = (I - 1)*exp(I) + 1
    assert EQ(val, 1 - cos(1) - sin(1) + I*(cos(1) - sin(1)))
    assert NEAR(seg(lambda w: w*mp.exp(w), 0, 1j), complex(val))
P(id="F2-92", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 예제 유형 · 새 문제",
  q=r"$0$ 에서 $i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\displaystyle\int_Cze^z\,dz$ 를 구하시오.",
  hint=r"부분적분으로 역도함수 $(z-1)e^z$ 를 구해요.",
  ans=r"$(i-1)e^i+1=(1-\cos1-\sin1)+i(\cos1-\sin1)$",
  sol=[r"$\int ze^z\,dz=ze^z-e^z=(z-1)e^z$",
       r"$\left[(z-1)e^z\right]_0^i=(i-1)e^i-(-1)=(i-1)e^i+1$",
       r"$e^i=\cos1+i\sin1$ 을 넣으면 $(1-\cos1-\sin1)+i(\cos1-\sin1)$"],
  check=_c)


def _c():
    assert EQ(log(1 + I), log(2)/2 + I*pi/4)
    assert NEAR(seg(lambda w: 1/w, 1, 1 + 1j), complex(log(2)/2 + I*pi/4))
P(id="F2-93", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 예제 유형 · 새 문제",
  q=r"$C$ 가 오른쪽 반평면 $\operatorname{Re}z>0$ 안에서 $1$ 부터 $1+i$ 까지 가는 곡선일 때 $\displaystyle\int_C\frac{dz}{z}$ 를 구하시오.",
  hint=r"$\operatorname{Re}z>0$ 에서 $\operatorname{Ln}z$ 는 해석적이고 $\frac1z$ 의 역도함수예요.",
  ans=r"$\dfrac12\ln2+\dfrac\pi4i$",
  sol=[r"오른쪽 반평면은 주가지의 절단(음의 실수축)을 만나지 않아요 → $\int_C\frac{dz}{z}=\operatorname{Ln}(1+i)-\operatorname{Ln}1$",
       r"$\operatorname{Ln}(1+i)=\ln\sqrt2+\frac\pi4i=\frac12\ln2+\frac\pi4i$"],
  check=_c)


# ───────── 18.4 코시 적분 공식 ─────────
def _c():
    assert NEAR(contour(lambda w: mp.exp(w)/(w - 2), 1, 2), complex(2*pi*I*exp(2)))
P(id="F2-94", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 예제 유형 · 새 문제",
  q=r"양의 방향 원 $|z-1|=2$ 에 대하여 $\displaystyle\oint\frac{e^z}{z-2}\,dz$ 를 구하시오.",
  hint=r"중심이 $1$ 인 원이에요. $|2-1|=1<2$ 인지 확인해요.",
  ans=r"$2\pi e^2i$",
  sol=[r"$|2-1|=1<2$ → $z_0=2$ 는 원 안, $f(z)=e^z$",
       r"$\oint\frac{e^z}{z-2}\,dz=2\pi if(2)=2\pi e^2i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: (w + 1)/(w*w + 1), -1j, 1), complex(pi*(-1 + I)))
P(id="F2-95", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 예제 유형 · 새 문제",
  q=r"양의 방향 원 $|z+i|=1$ 에 대하여 $\displaystyle\oint\frac{z+1}{z^2+1}\,dz$ 를 구하시오.",
  hint=r"원 안의 특이점은 $z=-i$ 뿐이에요. $f(z)=\frac{z+1}{z-i}$ 로 두고 $2\pi if(-i)$.",
  ans=r"$-\pi+\pi i$",
  sol=[r"$z^2+1=(z-i)(z+i)$, 원 $|z+i|=1$ 안에는 $z=-i$ 만 있어요.",
       r"$f(z)=\frac{z+1}{z-i}$ → $f(-i)=\frac{1-i}{-2i}=\frac{(1-i)i}{2}=\frac{1+i}{2}$",
       r"$2\pi i\cdot\frac{1+i}{2}=\pi i(1+i)=-\pi+\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: (w + 1)/(w**3*(w - 2)), 0, 1), complex(-3*pi*I/4))
    assert diff((z + 1)/(z - 2), z, 2).subs(z, 0) == -R(3, 4)
P(id="F2-96", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 예제 (도함수 공식) 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=1$ 에 대하여 $\displaystyle\oint\frac{z+1}{z^4-2z^3}\,dz$ 를 구하시오.",
  hint=r"$z^4-2z^3=z^3(z-2)$. $f(z)=\frac{z+1}{z-2}$ 로 두면 $\oint\frac{f(z)}{z^3}\,dz=\frac{2\pi i}{2!}f''(0)$.",
  ans=r"$-\dfrac{3\pi i}{4}$",
  sol=[r"원 안의 특이점은 $z=0$ (3중), $z=2$ 는 원 밖. $f(z)=\frac{z+1}{z-2}$",
       r"$f'(z)=\frac{-3}{(z-2)^2}$, $\ f''(z)=\frac{6}{(z-2)^3}$ → $f''(0)=-\frac34$",
       r"$\frac{2\pi i}{2!}\cdot\left(-\frac34\right)=-\frac{3\pi i}{4}$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: mp.exp(2*w)/(w - 1)**2, 0, 2), complex(4*pi*I*exp(2)))
P(id="F2-97", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 예제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{e^{2z}}{(z-1)^2}\,dz$ 를 구하시오.",
  hint=r"$\oint\frac{f(z)}{(z-z_0)^2}\,dz=2\pi if'(z_0)$. $f(z)=e^{2z}$.",
  ans=r"$4\pi e^2i$",
  sol=[r"$f(z)=e^{2z}$, $f'(z)=2e^{2z}$, $z_0=1$ (원 안)",
       r"$2\pi if'(1)=2\pi i\cdot2e^2=4\pi e^2i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: w/(w*w - 1), 0, 2), complex(2*pi*I))
P(id="F2-98", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 예제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{z}{z^2-1}\,dz$ 를 구하시오.",
  hint=r"특이점 $z=1$, $z=-1$ 이 모두 원 안에 있어요. 각 점을 도는 작은 원으로 나눠 코시 적분 공식을 두 번 써요.",
  ans=r"$2\pi i$",
  sol=[r"$z=1$ 둘레: $f(z)=\frac{z}{z+1}$, $2\pi if(1)=2\pi i\cdot\frac12=\pi i$",
       r"$z=-1$ 둘레: $f(z)=\frac{z}{z-1}$, $2\pi if(-1)=2\pi i\cdot\frac{-1}{-2}=\pi i$",
       r"합: $\pi i+\pi i=2\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: (w**3 + 2)/(w - 1)**3, 1, 1), complex(6*pi*I))
P(id="F2-99", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 예제 유형 · 새 문제",
  q=r"양의 방향 원 $|z-1|=1$ 에 대하여 $\displaystyle\oint\frac{z^3+2}{(z-1)^3}\,dz$ 를 구하시오.",
  hint=r"$n=2$: $\oint\frac{f(z)}{(z-z_0)^3}\,dz=\frac{2\pi i}{2!}f''(z_0)$.",
  ans=r"$6\pi i$",
  sol=[r"$f(z)=z^3+2$, $f''(z)=6z$, $z_0=1$",
       r"$\frac{2\pi i}{2!}f''(1)=\pi i\cdot6=6\pi i$"],
  check=_c)
