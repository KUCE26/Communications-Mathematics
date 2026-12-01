"""기말 4단계 · 심화 추가분 — Ch.18 복소 적분: F4-82 ~ F4-99"""
from lib import *  # noqa: F401,F403


def _ellipse(f, a, b):
    """양의 방향 타원 x²/a² + y²/b² = 1 위의 선적분 (수치)"""
    zt = lambda th: a*mp.cos(th) + 1j*b*mp.sin(th)
    dz = lambda th: -a*mp.sin(th) + 1j*b*mp.cos(th)
    return complex(mp.quad(lambda th: f(zt(th))*dz(th), [0, mp.pi/2, mp.pi, 3*mp.pi/2, 2*mp.pi]))


# ───────── 18.1 복소 선적분 ─────────
def _c():
    assert NEAR(_ellipse(lambda w: mp.conj(w) + w*w, 2, 1), complex(4*pi*I))
P(id="F4-82", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 연습문제 유형 · 새 문제",
  q=r"$C$ 가 타원 $\dfrac{x^2}{4}+y^2=1$ (양의 방향)일 때 $\displaystyle\oint_C\left(\bar z+z^2\right)dz$ 를 구하시오.",
  hint=r"$z^2$ 부분은 코시-구르사 정리로 $0$. $\bar z$ 부분은 $\oint(x-iy)(dx+i\,dy)$ 에 그린 정리를 쓰면 $2i\times$(넓이) 가 돼요.",
  ans=r"$4\pi i$",
  sol=[r"$\oint_Cz^2\,dz=0$ (전해석함수)",
       r"$\oint_C\bar z\,dz=\oint(x\,dx+y\,dy)+i\oint(x\,dy-y\,dx)=0+i\cdot2A=2iA$ (그린 정리)",
       r"타원의 넓이 $A=\pi\cdot2\cdot1=2\pi$ → $2i\cdot2\pi=4\pi i$"],
  check=_c)


def _c():
    Rr = 5
    v = mp.quad(lambda th: mp.exp(1j*Rr*mp.expj(th))/((Rr*mp.expj(th))**2 + 1)*1j*Rr*mp.expj(th), [0, mp.pi/2, mp.pi])
    assert abs(v) <= mp.pi*Rr/(Rr**2 - 1)
    m = symbols('m', positive=True)
    assert limit(pi*m/(m**2 - 1), m, oo) == 0
P(id="F4-83", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1·19.6 (ML 부등식) 유형 · 새 문제",
  q=r"$C_R$ 가 상반평면의 반원 $z=Re^{i\theta}\ (0\le\theta\le\pi,\ R>1)$ 일 때 ML 부등식으로 $\left|\displaystyle\int_{C_R}\frac{e^{iz}}{z^2+1}\,dz\right|\le\dfrac{\pi R}{R^2-1}$ 임을 보이고, $R\to\infty$ 일 때의 극한을 구하시오.",
  hint=r"$|e^{iz}|=e^{-y}\le1$ ($y\ge0$), $\ |z^2+1|\ge|z|^2-1=R^2-1$, $\ L=\pi R$.",
  ans=r"$M=\dfrac{1}{R^2-1}$, $L=\pi R$ → 상계 $\dfrac{\pi R}{R^2-1}\to0$",
  sol=[r"$z=x+iy$, $y\ge0$: $|e^{iz}|=|e^{ix}e^{-y}|=e^{-y}\le1$",
       r"$|z^2+1|\ge|z|^2-1=R^2-1$ → $\left|\frac{e^{iz}}{z^2+1}\right|\le\frac{1}{R^2-1}$",
       r"$L=\pi R$ → $\left|\int_{C_R}\right|\le\frac{\pi R}{R^2-1}\to0$. 이것이 $\int_{-\infty}^\infty\frac{\cos x}{x^2+1}dx$ 를 유수로 구할 때 반원 부분을 버리는 근거예요."],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: mp.conj(w), 1, 2), complex(8*pi*I))
    assert NEAR(contour(lambda w: 1 + 4/(w - 1), 1, 2), complex(8*pi*I))
P(id="F4-84", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $C:\ |z-1|=2$ 위에서는 $(z-1)(\bar z-1)=4$ 임을 이용해 $\bar z$ 를 $z$ 의 식으로 바꾸고, $\displaystyle\oint_C\bar z\,dz$ 를 구하시오.",
  hint=r"$\bar z=1+\frac{4}{z-1}$ ($C$ 위에서만 성립). 이제 $z$ 만의 식이라 $\oint\frac{dz}{z-1}=2\pi i$ 를 쓸 수 있어요.",
  ans=r"$8\pi i$",
  sol=[r"$|z-1|^2=(z-1)\overline{(z-1)}=4$ → $\bar z-1=\frac{4}{z-1}$ → $\bar z=1+\frac{4}{z-1}$",
       r"$\oint_C\bar z\,dz=\oint_C1\,dz+4\oint_C\frac{dz}{z-1}=0+4\cdot2\pi i=8\pi i$",
       r"($2i\times$넓이 $=2i\cdot4\pi=8\pi i$ 와 일치)"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: w.real**3, 0, 1), complex(3*pi*I/4))
    assert integrate(cos(t)**4, (t, 0, 2*pi)) == 3*pi/4
P(id="F4-85", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 연습문제 유형 · 새 문제",
  q=r"양의 방향 단위원 $C:\ |z|=1$ 에 대하여 $\displaystyle\oint_C(\operatorname{Re}z)^3\,dz$ 를 구하시오.",
  hint=r"단위원 위에서 $\bar z=\frac1z$ 이므로 $\operatorname{Re}z=\frac12\left(z+\frac1z\right)$. 세제곱을 전개해 $\frac1z$ 항의 계수만 보면 돼요.",
  ans=r"$\dfrac{3\pi i}{4}$",
  sol=[r"$(\operatorname{Re}z)^3=\frac18\left(z+\frac1z\right)^3=\frac18\left(z^3+3z+\frac3z+\frac{1}{z^3}\right)$",
       r"$\oint z^n\,dz$ 는 $n=-1$ 일 때만 $2\pi i$ → $\frac18\cdot3\cdot2\pi i=\frac{3\pi i}{4}$",
       r"(매개화로 확인: $\int_0^{2\pi}\cos^3\theta\cdot ie^{i\theta}d\theta=i\int_0^{2\pi}\cos^4\theta\,d\theta=\frac{3\pi}{4}i$)"],
  check=_c)


# ───────── 18.2 코시-구르사 정리 ─────────
def _c():
    f = lambda w: 1/(w**3 - w)
    assert EQ(apart(1/(z**3 - z), z) - (-1/z + 1/(2*(z - 1)) + 1/(2*(z + 1))), 0)
    assert NEAR(contour(f, 0, 2), 0) and NEAR(contour(f, 1, 0.5), complex(pi*I)) and NEAR(contour(f, 0, 0.5), complex(-2*pi*I))
P(id="F4-86", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 연습문제 유형 · 새 문제",
  q=r"$\displaystyle\oint_C\frac{dz}{z^3-z}$ 를 (a) $C:\ |z|=2$, (b) $C:\ |z-1|=\frac12$, (c) $C:\ |z|=\frac12$ (모두 양의 방향)에 대하여 구하시오.",
  hint=r"$\frac{1}{z(z-1)(z+1)}=-\frac1z+\frac{1/2}{z-1}+\frac{1/2}{z+1}$. 경로 안에 있는 특이점의 항만 $2\pi i$ 씩 기여해요.",
  ans=r"(a) $0$ $\quad$ (b) $\pi i$ $\quad$ (c) $-2\pi i$",
  sol=[r"부분분수: $-\frac1z+\frac{1}{2(z-1)}+\frac{1}{2(z+1)}$",
       r"(a) 세 점 모두 안: $2\pi i\left(-1+\frac12+\frac12\right)=0$",
       r"(b) $z=1$ 만 안: $2\pi i\cdot\frac12=\pi i$.  (c) $z=0$ 만 안: $2\pi i\cdot(-1)=-2\pi i$"],
  check=_c)


def _c():
    f = lambda w: 1/w + 3/(w - 2)
    v = contour(f, 0, 0.5) - contour(f, 2, 0.5)       # z=0 둘레는 반시계, z=2 둘레는 시계 방향
    assert NEAR(v, complex(-4*pi*I))
P(id="F4-87", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 연습문제 (8자 경로) 유형 · 새 문제",
  q=r"$C$ 는 $z=0$ 둘레를 반시계 방향으로 한 번, 이어서 $z=2$ 둘레를 시계 방향으로 한 번 도는 8자 모양의 닫힌 경로이다 (두 고리는 $z=1$ 에서 만난다). $\displaystyle\oint_C\left(\frac1z+\frac{3}{z-2}\right)dz$ 를 구하시오.",
  hint=r"8자 경로를 두 개의 단순닫힌경로로 나눠요. 시계 방향 고리는 부호가 반대예요.",
  ans=r"$-4\pi i$",
  sol=[r"왼쪽 고리($z=0$ 을 반시계로): $\oint\frac{dz}{z}=2\pi i$, $\frac{3}{z-2}$ 는 이 안에서 해석적이라 $0$",
       r"오른쪽 고리($z=2$ 를 시계로): $\oint\frac{3\,dz}{z-2}=-3\cdot2\pi i=-6\pi i$, $\frac1z$ 은 $0$",
       r"합: $2\pi i-6\pi i=-4\pi i$"],
  check=_c)


def _c():
    v1 = mp.quad(lambda th: mp.exp(mp.cos(th))*mp.cos(th + mp.sin(th)), [0, mp.pi, 2*mp.pi])
    v2 = mp.quad(lambda th: mp.exp(mp.cos(th))*mp.sin(th + mp.sin(th)), [0, mp.pi, 2*mp.pi])
    assert abs(v1) < 1e-12 and abs(v2) < 1e-12
P(id="F4-88", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 연습문제 유형 · 새 문제",
  q=r"$\displaystyle\oint_{|z|=1}e^z\,dz=0$ 에 $z=e^{i\theta}$ 를 대입해 실수부와 허수부를 비교함으로써 $\displaystyle\int_0^{2\pi}e^{\cos\theta}\cos(\theta+\sin\theta)\,d\theta$ 와 $\displaystyle\int_0^{2\pi}e^{\cos\theta}\sin(\theta+\sin\theta)\,d\theta$ 의 값을 구하시오.",
  hint=r"$e^z=e^{\cos\theta}e^{i\sin\theta}$, $dz=ie^{i\theta}d\theta$ → $e^z\,dz=ie^{\cos\theta}e^{i(\theta+\sin\theta)}d\theta$.",
  ans=r"두 적분 모두 $0$",
  sol=[r"$\oint e^zdz=i\int_0^{2\pi}e^{\cos\theta}\left[\cos(\theta+\sin\theta)+i\sin(\theta+\sin\theta)\right]d\theta=0$",
       r"실수부: $-\int_0^{2\pi}e^{\cos\theta}\sin(\theta+\sin\theta)\,d\theta=0$",
       r"허수부: $\int_0^{2\pi}e^{\cos\theta}\cos(\theta+\sin\theta)\,d\theta=0$ — 코시-구르사 정리 하나로 실적분 두 개를 얻어요."],
  check=_c)


# ───────── 18.3 경로 무관성 ─────────
def _c():
    v = mp.quad(lambda tt: 1/mp.expj(tt)*1j*mp.expj(tt), [0, mp.pi, 2*mp.pi, 3*mp.pi])
    assert NEAR(v, complex(3*pi*I))
P(id="F4-89", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 연습문제 유형 · 새 문제",
  q=r"$C$ 가 $z(t)=e^{it}\ (0\le t\le3\pi)$ 로 주어진, 단위원을 한 바퀴 반 도는 경로($1$ 에서 $-1$ 까지)일 때 $\displaystyle\int_C\frac{dz}{z}$ 를 구하고, 위쪽 반원만 따라간 값 $\pi i$ 와 비교하시오.",
  hint=r"매개화하면 $\frac{dz}{z}=i\,dt$. 시작점과 끝점이 같아도 원점을 몇 번 감았는지에 따라 값이 달라져요.",
  ans=r"$3\pi i$ — 위쪽 반원의 값 $\pi i$ 보다 $2\pi i$ (원점을 한 바퀴 더 감은 만큼) 커요.",
  sol=[r"$\int_C\frac{dz}{z}=\int_0^{3\pi}i\,dt=3\pi i$",
       r"시작점 $1$, 끝점 $-1$ 은 위쪽 반원과 같지만 원점을 한 번 더 돌아 $\oint\frac{dz}{z}=2\pi i$ 가 더해져요.",
       r"$\frac1z$ 의 적분은 $\ln z$ 의 가지를 따라 편각이 얼마나 변했는지를 잽니다: $i\cdot\Delta\arg z=3\pi i$"],
  check=_c)


def _c():
    v = mp.quad(lambda th: (mp.expj(th) + 1)/mp.expj(th)*1j*mp.expj(th), [0, mp.pi/2, mp.pi])
    assert NEAR(v, complex(-2 + pi*I))
P(id="F4-90", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 연습문제 유형 · 새 문제",
  q=r"$C$ 가 단위원의 위쪽 반($1$ 에서 $-1$ 까지)일 때 $\displaystyle\int_C\frac{z+1}{z}\,dz$ 를 구하시오.",
  hint=r"$\frac{z+1}{z}=1+\frac1z$ 로 나눠요. $1$ 은 역도함수 $z$, $\frac1z$ 은 위쪽 반평면에서 $\operatorname{Ln}z$ 를 쓸 수 있어요.",
  ans=r"$-2+\pi i$",
  sol=[r"$\int_C1\,dz=[z]_1^{-1}=-2$",
       r"$\int_C\frac{dz}{z}=\int_0^\pi i\,d\theta=\pi i$ (위쪽 반원에서 편각이 $0\to\pi$)",
       r"합: $-2+\pi i$"],
  check=_c)


def _c():
    val = I*log(I) - I - (0 - 1)
    assert EQ(val, 1 - pi/2 - I)
    assert NEAR(seg(lambda w: mp.log(w), 1, 1j), complex(1 - pi/2 - I))
P(id="F4-91", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 연습문제 유형 · 새 문제",
  q=r"$C$ 가 제1사분면 안에서 $1$ 부터 $i$ 까지 가는 곡선일 때 $\displaystyle\int_C\operatorname{Ln}z\,dz$ 를 구하시오.",
  hint=r"부분적분: $\int\operatorname{Ln}z\,dz=z\operatorname{Ln}z-z$. $\operatorname{Ln}i=\frac\pi2i$, $\operatorname{Ln}1=0$.",
  ans=r"$\left(1-\dfrac\pi2\right)-i$",
  sol=[r"절단(음의 실수축)을 만나지 않으므로 역도함수 $z\operatorname{Ln}z-z$ 를 써요.",
       r"$z=i$: $i\cdot\frac\pi2i-i=-\frac\pi2-i$.  $z=1$: $0-1=-1$",
       r"차: $-\frac\pi2-i+1=\left(1-\frac\pi2\right)-i$"],
  check=_c)


def _c():
    f = lambda w: 1/(1 + w*w)
    pts = [0, -1, -1 + 2j, 1 + 2j, 1]
    v = sum(seg(f, a, b) for a, b in zip(pts, pts[1:]))
    assert NEAR(v, complex(pi/4 - pi))
    assert NEAR(seg(f, 0, 1), complex(pi/4))
    assert EQ(residue(1/(1 + z**2), z, I), 1/(2*I))
P(id="F4-92", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3·18.4 연습문제 유형 · 새 문제",
  q=r"$\displaystyle\int_C\frac{dz}{1+z^2}$ 를 (a) $C_1$: $0$ 에서 $1$ 까지의 선분, (b) $C_2$: 꺾은선 $0\to-1\to-1+2i\to1+2i\to1$ 에 대하여 각각 구하고, 두 값이 다른 이유를 쓰시오.",
  hint=r"(a) 역도함수 $\tan^{-1}z$. (b) $C_2$ 뒤에 선분 $1\to0$ 을 이으면 $z=i$ 를 <b>시계 방향</b>으로 한 번 도는 닫힌 경로가 돼요.",
  ans=r"(a) $\dfrac\pi4$ $\quad$ (b) $\dfrac\pi4-\pi=-\dfrac{3\pi}{4}$",
  sol=[r"(a) $\left[\tan^{-1}z\right]_0^1=\frac\pi4$",
       r"(b) $C_2-C_1$ 은 $z=i$ 를 시계 방향으로 한 번 감아요: $\int_{C_2}-\int_{C_1}=-2\pi i\cdot\frac{1}{2i}=-\pi$ ($z=i$ 둘레에서 $\frac{1}{1+z^2}=\frac{1/(z+i)}{z-i}$)",
       r"$\int_{C_2}=\frac\pi4-\pi=-\frac{3\pi}{4}$. 두 경로 사이에 특이점 $z=i$ 가 있어 경로 무관성이 성립하지 않아요."],
  check=_c)


# ───────── 18.4 코시 적분 공식 ─────────
def _c():
    assert NEAR(contour(lambda w: mp.sin(mp.pi*w/2)/(w*w - 1), 0, 3), complex(2*pi*I))
P(id="F4-93", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=3$ 에 대하여 $\displaystyle\oint\frac{\sin\frac{\pi z}{2}}{z^2-1}\,dz$ 를 구하시오.",
  hint=r"$z=\pm1$ 둘레로 나눠 코시 적분 공식을 두 번 써요. $\sin\left(-\frac\pi2\right)=-1$ 의 부호에 주의해요.",
  ans=r"$2\pi i$",
  sol=[r"$z=1$: $f(z)=\frac{\sin(\pi z/2)}{z+1}$ → $2\pi i\cdot\frac{1}{2}=\pi i$",
       r"$z=-1$: $f(z)=\frac{\sin(\pi z/2)}{z-1}$ → $2\pi i\cdot\frac{-1}{-2}=\pi i$",
       r"합: $2\pi i$"],
  check=_c)


def _c():
    val = pi*(exp(2) + 3*exp(-2))/16
    assert NEAR(contour(lambda w: mp.exp(1j*w)/(w*w + 4)**2, 0, 3), complex(val))
    f = exp(I*z)/(z**2 + 4)**2
    assert EQ(2*pi*I*(residue(f, z, 2*I) + residue(f, z, -2*I)), val)
P(id="F4-94", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=3$ 에 대하여 $\displaystyle\oint\frac{e^{iz}}{(z^2+4)^2}\,dz$ 를 구하시오.",
  hint=r"$(z^2+4)^2=(z-2i)^2(z+2i)^2$. 각 점에서 도함수 공식 $2\pi if'(z_0)$ 를 써요: $z=2i$ 둘레는 $f=\frac{e^{iz}}{(z+2i)^2}$, $z=-2i$ 둘레는 $f=\frac{e^{iz}}{(z-2i)^2}$.",
  ans=r"$\dfrac{\pi\left(e^2+3e^{-2}\right)}{16}$",
  sol=[r"$\frac{d}{dz}\frac{e^{iz}}{(z+2i)^2}=\frac{e^{iz}\left[i(z+2i)-2\right]}{(z+2i)^3}$ → $z=2i$: $\frac{e^{-2}(-6)}{(4i)^3}=\frac{3e^{-2}}{32i}$",
       r"$\frac{d}{dz}\frac{e^{iz}}{(z-2i)^2}=\frac{e^{iz}\left[i(z-2i)-2\right]}{(z-2i)^3}$ → $z=-2i$: $\frac{e^{2}(2)}{(-4i)^3}=\frac{e^2}{32i}$",
       r"$2\pi i\left(\frac{3e^{-2}}{32i}+\frac{e^2}{32i}\right)=\frac{\pi(e^2+3e^{-2})}{16}$"],
  check=_c)


def _c():
    g = lambda z0: contour(lambda w: (2*w*w - w - 2)/(w - z0), 0, 3)
    assert NEAR(g(2), complex(8*pi*I)) and NEAR(g(4), 0)
    assert NEAR(contour(lambda w: (2*w*w - w - 2)/(w - 1)**2, 0, 3), complex(6*pi*I))
P(id="F4-95", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 유형 · 새 문제",
  q=r"$C$ 가 양의 방향 원 $|\zeta|=3$ 일 때 $g(z)=\displaystyle\oint_C\frac{2\zeta^2-\zeta-2}{\zeta-z}\,d\zeta$ 로 정의한다. $g(2)$, $g'(1)$, $g(4)$ 를 구하시오.",
  hint=r"$z$ 가 원 안이면 코시 적분 공식으로 $g(z)=2\pi i(2z^2-z-2)$. $z$ 가 원 밖이면 피적분함수가 원 안에서 해석적이에요.",
  ans=r"$g(2)=8\pi i$, $\ g'(1)=6\pi i$, $\ g(4)=0$",
  sol=[r"$|z|<3$: $g(z)=2\pi i\,(2z^2-z-2)$ → $g(2)=2\pi i(8-2-2)=8\pi i$",
       r"$g'(z)=2\pi i(4z-1)$ → $g'(1)=6\pi i$ (도함수 공식 $\oint\frac{f(\zeta)}{(\zeta-z)^2}d\zeta=2\pi if'(z)$ 와 같아요)",
       r"$|4|>3$: $\frac{2\zeta^2-\zeta-2}{\zeta-4}$ 는 $C$ 와 그 내부에서 해석적 → $g(4)=0$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: mp.exp(w)/w**3, 0, 1), complex(pi*I))
    v = mp.quad(lambda th: mp.exp(mp.cos(th))*mp.cos(mp.sin(th) - 2*th), [0, mp.pi, 2*mp.pi])
    assert abs(v - mp.pi) < 1e-12
P(id="F4-96", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 유형 · 새 문제",
  q=r"양의 방향 단위원 위에서 $\displaystyle\oint\frac{e^z}{z^3}\,dz$ 를 구하고, $z=e^{i\theta}$ 를 대입해 $\displaystyle\int_0^{2\pi}e^{\cos\theta}\cos(\sin\theta-2\theta)\,d\theta$ 의 값을 구하시오.",
  hint=r"도함수 공식 $\frac{2\pi i}{2!}f''(0)$. 매개화하면 $\frac{e^z}{z^3}dz=ie^{\cos\theta}e^{i(\sin\theta-2\theta)}d\theta$.",
  ans=r"$\displaystyle\oint\frac{e^z}{z^3}dz=\pi i$, $\ \displaystyle\int_0^{2\pi}e^{\cos\theta}\cos(\sin\theta-2\theta)\,d\theta=\pi$",
  sol=[r"$f(z)=e^z$, $f''(0)=1$ → $\oint\frac{e^z}{z^3}dz=\frac{2\pi i}{2!}=\pi i$",
       r"$z=e^{i\theta}$: $\frac{e^{\cos\theta+i\sin\theta}}{e^{3i\theta}}\cdot ie^{i\theta}d\theta=ie^{\cos\theta}e^{i(\sin\theta-2\theta)}d\theta$",
       r"허수부 비교: $\int_0^{2\pi}e^{\cos\theta}\cos(\sin\theta-2\theta)\,d\theta=\pi$ (실수부에서 사인 쪽 적분은 $0$)"],
  check=_c)


def _c():
    v = mp.quad(lambda th: mp.sin(mp.pi/6 + 2*mp.expj(th))**2, [0, mp.pi/2, mp.pi, 3*mp.pi/2, 2*mp.pi])
    assert abs(v - mp.pi/2) < 1e-10
P(id="F4-97", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 (평균값 성질) 유형 · 새 문제",
  q=r"코시 적분 공식에 $z=z_0+re^{i\theta}$ 를 대입해 평균값 성질 $f(z_0)=\dfrac{1}{2\pi}\displaystyle\int_0^{2\pi}f\left(z_0+re^{i\theta}\right)d\theta$ 를 유도하고, 이를 이용해 $\displaystyle\int_0^{2\pi}\sin^2\left(\frac\pi6+2e^{i\theta}\right)d\theta$ 를 구하시오.",
  hint=r"$\frac{f(z)}{z-z_0}dz=\frac{f(z_0+re^{i\theta})}{re^{i\theta}}\cdot ire^{i\theta}d\theta$. 적분에서는 $f(z)=\sin^2z$, $z_0=\frac\pi6$, $r=2$.",
  ans=r"$\dfrac\pi2$",
  sol=[r"$f(z_0)=\frac{1}{2\pi i}\oint\frac{f(z)}{z-z_0}dz=\frac{1}{2\pi i}\int_0^{2\pi}f(z_0+re^{i\theta})\,i\,d\theta=\frac{1}{2\pi}\int_0^{2\pi}f(z_0+re^{i\theta})\,d\theta$",
       r"$f(z)=\sin^2z$ 는 전해석함수 → $\int_0^{2\pi}\sin^2\left(\frac\pi6+2e^{i\theta}\right)d\theta=2\pi\sin^2\frac\pi6=2\pi\cdot\frac14=\frac\pi2$",
       r"해석함수의 원 위 평균은 중심에서의 값과 같아요."],
  check=_c)


def _c():
    f = z**3/((z**2 + 1)*(z - 1))
    assert EQ(residue(f, z, 1) + residue(f, z, I) + residue(f, z, -I), 1)
    assert NEAR(contour(lambda w: w**3/((w*w + 1)*(w - 1)), 0, 2), complex(2*pi*I))
P(id="F4-98", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{z^3}{(z^2+1)(z-1)}\,dz$ 를 구하시오.",
  hint=r"특이점 $1,\ i,\ -i$ 가 모두 원 안에 있어요. 세 점 둘레로 나눠 코시 적분 공식을 써요. $\frac{1}{i-1}=\frac{-1-i}{2}$.",
  ans=r"$2\pi i$",
  sol=[r"$z=1$: $\frac{z^3}{z^2+1}\Big|_{1}=\frac12$",
       r"$z=i$: $\frac{z^3}{(z+i)(z-1)}\Big|_{i}=\frac{-i}{2i(i-1)}=\frac{1+i}{4}$, $\ z=-i$: 켤레인 $\frac{1-i}{4}$",
       r"$2\pi i\left(\frac12+\frac{1+i}{4}+\frac{1-i}{4}\right)=2\pi i\cdot1=2\pi i$"],
  check=_c)


P(id="F4-99", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 (코시 부등식·리우빌 정리) 유형 · 새 문제",
  q=r"$f$ 가 전해석함수이고 모든 $z$ 에서 $|f(z)|\le2|z|+1$ 이면 $f(z)=az+b$ 꼴(일차 이하의 다항식)임을 코시 부등식 $\left|f^{(n)}(z_0)\right|\le\dfrac{n!\,M}{r^n}$ 으로 보이시오. ($M$ 은 원 $|z-z_0|=r$ 위에서 $|f|$ 의 상계)",
  hint=r"$n=2$ 로 놓고, 원 $|z-z_0|=r$ 위에서 $|z|\le|z_0|+r$ 임을 써서 $M$ 을 잡은 뒤 $r\to\infty$.",
  ans=r"임의의 $z_0$ 에서 $|f''(z_0)|\le\dfrac{2\left(2|z_0|+2r+1\right)}{r^2}\to0$ → $f''\equiv0$ → $f(z)=az+b$",
  sol=[r"원 $|z-z_0|=r$ 위: $|f(z)|\le2|z|+1\le2(|z_0|+r)+1=M$",
       r"코시 부등식($n=2$): $|f''(z_0)|\le\frac{2!\,M}{r^2}=\frac{2(2|z_0|+2r+1)}{r^2}$",
       r"$r\to\infty$ 이면 우변 $\to0$ → 모든 $z_0$ 에서 $f''(z_0)=0$ → $f'$ 는 상수 $a$, $f(z)=az+b$ (리우빌 정리 증명과 같은 방법)"],
  check=SKIP("코시 부등식으로 보이는 증명 문제라 기호 계산으로 확인할 것이 없어요"))
