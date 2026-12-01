"""기말 3단계 · 응용 추가분 — Ch.18 복소 적분: F3-82 ~ F3-99"""
from lib import *  # noqa: F401,F403


# ───────── 18.1 복소 선적분 ─────────
def _c():
    v = polygon(lambda w: mp.conj(w), [0, 1, 1 + 1j])
    assert NEAR(v, 1j)
P(id="F3-82", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 연습문제 유형 · 새 문제",
  q=r"$C$ 가 꼭짓점 $0,\ 1,\ 1+i$ 인 삼각형의 둘레(양의 방향)일 때 $\displaystyle\oint_C\bar z\,dz$ 를 구하고, 값이 $2i\times(\text{삼각형의 넓이})$ 와 같음을 확인하시오.",
  hint=r"세 변을 $z=t$, $z=1+it$, $z=(1+i)(1-t)$ ($0\le t\le1$) 로 매개화해 더해요.",
  ans=r"$i$ $\ \left(=2i\cdot\dfrac12\right)$",
  sol=[r"$0\to1$: $z=t$, $\int_0^1t\,dt=\frac12$",
       r"$1\to1+i$: $z=1+it$, $\int_0^1(1-it)\,i\,dt=i+\frac12$",
       r"$1+i\to0$: $\int\bar z\,dz=-\int_0^1(1-i)(1+i)t\,dt=-1$",
       r"합: $\frac12+i+\frac12-1=i=2i\cdot\frac12$ (일반적으로 $\oint_C\bar z\,dz=2i\cdot$넓이)"],
  check=_c)


def _c():
    v = mp.quad(lambda th: mp.conj(mp.expj(th))**2*1j*mp.expj(th), [0, mp.pi])
    assert NEAR(v, 2)
P(id="F3-83", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 연습문제 유형 · 새 문제",
  q=r"$C$ 가 단위원의 위쪽 반($1$ 에서 $-1$ 까지, 반시계 방향)일 때 $\displaystyle\int_C\bar z^{\,2}\,dz$ 를 구하시오.",
  hint=r"$z=e^{i\theta}$ ($0\le\theta\le\pi$): $\bar z^2=e^{-2i\theta}$, $dz=ie^{i\theta}d\theta$.",
  ans=r"$2$",
  sol=[r"$\int_0^\pi e^{-2i\theta}\cdot ie^{i\theta}\,d\theta=i\int_0^\pi e^{-i\theta}\,d\theta$",
       r"$=i\left[\frac{e^{-i\theta}}{-i}\right]_0^\pi=-(e^{-i\pi}-1)=2$"],
  check=_c)


def _c():
    mn = min(abs(mp.mpc(tt, 1 - tt)) for tt in mp.linspace(0, 1, 2001))
    assert abs(mn - 1/mp.sqrt(2)) < 1e-6
    actual = abs(seg(lambda w: 1/w**4, 1j, 1))
    assert abs(actual - mp.sqrt(2)/3) < 1e-9 and actual <= 4*mp.sqrt(2)
P(id="F3-84", ch=18, sec="18.1", type="18-path",
  src=r"Zill 18.1 연습문제 (ML 부등식) 유형 · 새 문제",
  q=r"$C$ 가 $i$ 에서 $1$ 까지의 선분일 때 ML 부등식으로 $\left|\displaystyle\int_C\frac{dz}{z^4}\right|\le4\sqrt2$ 임을 보이시오.",
  hint=r"선분 위에서 원점까지의 거리 $|z|$ 가 가장 작은 점은 중점 $\frac{1+i}{2}$ 예요.",
  ans=r"선분 위에서 $|z|\ge\dfrac{1}{\sqrt2}$ → $\left|\dfrac1{z^4}\right|\le4=M$, $L=\sqrt2$ → $ML=4\sqrt2$",
  sol=[r"선분 $z=t+i(1-t)$: $|z|^2=t^2+(1-t)^2\ge\frac12$ ($t=\frac12$ 에서 최소)",
       r"$\left|\frac{1}{z^4}\right|=\frac{1}{|z|^4}\le\frac{1}{(1/2)^2}=4$",
       r"길이 $L=|1-i|=\sqrt2$ → $\left|\int_C\frac{dz}{z^4}\right|\le4\sqrt2$ (실제 값의 크기는 $\frac{\sqrt2}{3}$)"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: mp.conj(w)**2, 0, 1), 0)
P(id="F3-85", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 개념 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f$ 가 단순닫힌경로 $C$ 의 내부에서 해석적이지 않으면 $\displaystyle\oint_Cf(z)\,dz\ne0$ 이다.",
  hint=r"코시-구르사 정리의 역이 성립하는지 묻는 문제예요. $f(z)=\bar z^{\,2}$ 또는 $\frac{1}{z^2}$ 을 단위원에서 적분해 봐요.",
  ans=r"거짓 (F)",
  sol=[r"반례: $f(z)=\bar z^{\,2}$ 는 어디서도 해석적이지 않지만 $\oint_{|z|=1}\bar z^{\,2}dz=\int_0^{2\pi}ie^{-i\theta}d\theta=0$",
       r"($\frac{1}{z^2}$ 도 $z=0$ 에서 해석적이지 않지만 단위원 적분은 $0$.) 해석성은 적분이 $0$ 이 되기 위한 충분조건이지 필요조건이 아니에요."],
  check=_c)


# ───────── 18.2 코시-구르사 정리 ─────────
def _c():
    assert set(solve(z**2 + 2*z + 2, z)) == {-1 + I, -1 - I}
    assert NEAR(contour(lambda w: 1/(w*w + 2*w + 2), 0, 1), 0)
P(id="F3-86", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=1$ 에 대하여 $\displaystyle\oint\frac{dz}{z^2+2z+2}$ 를 구하시오.",
  hint=r"분모의 근 $z=-1\pm i$ 의 크기를 구해 원 안에 있는지 판단해요.",
  ans=r"$0$",
  sol=[r"$z^2+2z+2=0$ → $z=-1\pm i$, $|-1\pm i|=\sqrt2>1$",
       r"두 특이점 모두 원 밖 → 코시-구르사 정리에 의해 $0$"],
  check=_c)


def _c():
    f = lambda w: (2*w + 1)/(w*w + w)
    assert NEAR(contour(f, 0, 0.5), complex(2*pi*I)) and NEAR(contour(f, -1, 0.5), complex(2*pi*I))
    assert NEAR(contour(f, 0, 2), complex(4*pi*I))
P(id="F3-87", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 연습문제 유형 · 새 문제",
  q=r"$\displaystyle\oint_C\frac{2z+1}{z^2+z}\,dz$ 를 (a) $C:\ |z|=\frac12$, (b) $C:\ |z+1|=\frac12$, (c) $C:\ |z|=2$ 에 대하여 각각 구하시오. (모두 양의 방향)",
  hint=r"$\frac{2z+1}{z(z+1)}=\frac1z+\frac{1}{z+1}$. (c) 는 (a)·(b) 의 두 작은 원으로 경로를 나눈 것과 같아요.",
  ans=r"(a) $2\pi i$ $\quad$ (b) $2\pi i$ $\quad$ (c) $4\pi i$",
  sol=[r"부분분수: $\frac1z+\frac1{z+1}$",
       r"(a) 안에 $z=0$ 만 → $2\pi i$.  (b) 안에 $z=-1$ 만 → $2\pi i$",
       r"(c) 두 특이점 모두 안 → 다중연결 영역의 코시-구르사 정리로 $\oint_C=\oint_{C_1}+\oint_{C_2}=4\pi i$"],
  check=_c)


def _c():
    f = lambda w: 3/(w - 2j) - 1/(w - 2j)**2 + w*w
    assert NEAR(polygon(f, [3 - 3j, 3 + 3j, -3 + 3j, -3 - 3j]), complex(6*pi*I))
P(id="F3-88", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 연습문제 유형 · 새 문제",
  q=r"$C$ 가 꼭짓점 $\pm3\pm3i$ 인 정사각형(양의 방향)일 때 $\displaystyle\oint_C\left[\frac{3}{z-2i}-\frac{1}{(z-2i)^2}+z^2\right]dz$ 를 구하시오.",
  hint=r"$z_0$ 가 $C$ 안에 있으면 $\oint_C\frac{dz}{(z-z_0)^n}$ 은 $n=1$ 일 때 $2\pi i$, $n\ne1$ 인 정수일 때 $0$ 이에요.",
  ans=r"$6\pi i$",
  sol=[r"$z_0=2i$ 는 정사각형 안. 경로를 원 $|z-2i|=\frac12$ 로 변형해도 값이 같아요.",
       r"$\oint\frac{3}{z-2i}\,dz=3\cdot2\pi i$, $\ \oint\frac{dz}{(z-2i)^2}=0$, $\ \oint z^2\,dz=0$",
       r"합: $6\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: 1/w, 0, 2), complex(2*pi*I))
P(id="F3-89", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 개념 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f(z)=\dfrac1z$ 은 환형 영역 $D:\ 1<|z|<3$ 에서 해석적이므로, 코시-구르사 정리에 의해 $D$ 안의 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{dz}{z}=0$ 이다.",
  hint=r"코시-구르사 정리의 가정에 영역의 모양에 대한 조건이 있어요.",
  ans=r"거짓 (F) — 실제 값은 $2\pi i$",
  sol=[r"코시-구르사 정리는 <b>단순연결</b>영역에서 성립해요. 환형 영역은 구멍이 있어 단순연결이 아니에요.",
       r"원 $|z|=2$ 의 내부에 $f$ 가 해석적이지 않은 점 $z=0$ 이 있고, 실제로 $\oint_{|z|=2}\frac{dz}{z}=2\pi i\ne0$"],
  check=_c)


# ───────── 18.3 경로 무관성 ─────────
def _c():
    v = mp.quad(lambda th: 1j, [3*mp.pi/2, mp.pi/2])
    assert NEAR(v, complex(-pi*I))
    v2 = mp.quad(lambda th: 1/mp.expj(th)*1j*mp.expj(th), [3*mp.pi/2, mp.pi, mp.pi/2])
    assert NEAR(v2, complex(-pi*I))
P(id="F3-90", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 연습문제 유형 · 새 문제",
  q=r"$C$ 는 단위원의 왼쪽 반($-i$ 에서 $-1$ 을 지나 $i$ 까지)이다. $\displaystyle\int_C\frac{dz}{z}$ 를 구하고, 오른쪽 반을 따라간 값 $\pi i$ 와 다른 이유를 쓰시오.",
  hint=r"$z=e^{i\theta}$ 로 두면 $\theta$ 가 $\frac{3\pi}2$ 에서 $\frac\pi2$ 로 줄어들어요. 주가지 $\operatorname{Ln}z$ 는 음의 실수축을 건널 수 없어요.",
  ans=r"$-\pi i$",
  sol=[r"$z=e^{i\theta}$, $\frac{dz}{z}=i\,d\theta$, $\theta:\frac{3\pi}2\to\frac\pi2$ → $\int=i\left(\frac\pi2-\frac{3\pi}2\right)=-\pi i$",
       r"오른쪽 반($\pi i$)과 다른 이유: 두 경로 사이에 특이점 $z=0$ 이 있어 경로 무관성이 깨져요. 차이는 $\pi i-(-\pi i)=2\pi i=\oint\frac{dz}{z}$"],
  check=_c)


def _c():
    val = R(2, 3)*(exp(3*I*pi/4) - 1)
    assert EQ(val, -(2 + sqrt(2))/3 + sqrt(2)*I/3)
    assert NEAR(seg(lambda w: mp.sqrt(w), 1, 1j), complex(val))
P(id="F3-91", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 연습문제 유형 · 새 문제",
  q=r"$C$ 가 제1사분면 안에서 $1$ 부터 $i$ 까지 가는 곡선일 때, 주가지 $z^{1/2}=\sqrt r\,e^{i\theta/2}$ ($-\pi<\theta<\pi$) 에 대하여 $\displaystyle\int_Cz^{1/2}\,dz$ 를 구하시오.",
  hint=r"절단(음의 실수축)을 만나지 않으므로 역도함수 $\frac23z^{3/2}$ 을 써요. $i^{3/2}=e^{3\pi i/4}$.",
  ans=r"$\dfrac23\left(e^{3\pi i/4}-1\right)=-\dfrac{2+\sqrt2}{3}+\dfrac{\sqrt2}{3}i$",
  sol=[r"$\int_Cz^{1/2}dz=\left[\frac23z^{3/2}\right]_1^i=\frac23\left(i^{3/2}-1\right)$",
       r"$i^{3/2}=e^{\frac32\cdot\frac{\pi}{2}i}=e^{3\pi i/4}=\frac{-1+i}{\sqrt2}$",
       r"$\frac23\left(-\frac{\sqrt2}{2}-1\right)+\frac23\cdot\frac{\sqrt2}{2}i=-\frac{2+\sqrt2}{3}+\frac{\sqrt2}{3}i$"],
  check=_c)


def _c():
    val = I*(pi/2 - sinh(2*pi)/4)
    assert NEAR(seg(lambda w: mp.sin(w)**2, 0, mp.pi*1j), complex(val), tol=1e-7)
P(id="F3-92", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 연습문제 유형 · 새 문제",
  q=r"$0$ 에서 $\pi i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\displaystyle\int_C\sin^2z\,dz$ 를 구하시오.",
  hint=r"$\sin^2z=\frac{1-\cos2z}{2}$ → 역도함수 $\frac z2-\frac{\sin2z}{4}$. $\sin(iy)=i\sinh y$.",
  ans=r"$i\left(\dfrac\pi2-\dfrac{\sinh2\pi}{4}\right)$",
  sol=[r"$\int\sin^2z\,dz=\frac z2-\frac{\sin2z}{4}$",
       r"$\left[\frac z2-\frac{\sin2z}{4}\right]_0^{\pi i}=\frac{\pi i}{2}-\frac{\sin(2\pi i)}{4}$",
       r"$\sin(2\pi i)=i\sinh2\pi$ → $i\left(\frac\pi2-\frac{\sinh2\pi}{4}\right)$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: 1/w**2, 0, 1), 0) and NEAR(contour(lambda w: 1/w, 0, 1), complex(2*pi*I))
P(id="F3-93", ch=18, sec="18.3", type="18-path",
  src=r"Zill 18.3 개념 · 새 문제",
  q=r"구멍 뚫린 평면 $D:\ z\ne0$ 에서 (a) $\dfrac{1}{z^2}$ 과 (b) $\dfrac1z$ 이 역도함수를 가지는지 각각 판별하고, 이를 이용해 양의 방향 단위원 위의 적분 $\displaystyle\oint\frac{dz}{z^2}$, $\displaystyle\oint\frac{dz}{z}$ 를 구하시오.",
  hint=r"$D$ 전체에서 역도함수가 있으면 모든 닫힌 경로의 적분이 $0$ 이에요. 거꾸로 닫힌 경로 적분이 $0$ 이 아니면 역도함수가 없어요.",
  ans=r"(a) 역도함수 $-\dfrac1z$ 가 있음 → $0$ $\quad$ (b) $D$ 전체에서의 역도함수 없음 → $2\pi i$",
  sol=[r"(a) $\left(-\frac1z\right)'=\frac{1}{z^2}$ 이 $D$ 전체에서 성립 → $\oint\frac{dz}{z^2}=0$",
       r"(b) $\oint_{|z|=1}\frac{dz}{z}=2\pi i\ne0$ → $D$ 전체에서 한 값으로 정해지는 역도함수는 없어요. ($\operatorname{Ln}z$ 는 절단을 뺀 영역에서만 역도함수)"],
  check=_c)


# ───────── 18.4 코시 적분 공식 ─────────
def _c():
    assert NEAR(contour(lambda w: mp.exp(w)/(w*w + mp.pi**2/4), 0, 2), 4j)
P(id="F3-94", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=2$ 에 대하여 $\displaystyle\oint\frac{e^z}{z^2+\frac{\pi^2}{4}}\,dz$ 를 구하시오.",
  hint=r"특이점 $z=\pm\frac\pi2i$ ($\frac\pi2\approx1.57<2$) 가 모두 원 안에 있어요. 각 점에 코시 적분 공식을 쓰고 $e^{\pm i\pi/2}=\pm i$.",
  ans=r"$4i$",
  sol=[r"$z=\frac\pi2i$ 둘레: $f(z)=\frac{e^z}{z+\frac\pi2i}$, $2\pi if\left(\frac\pi2i\right)=2\pi i\cdot\frac{i}{\pi i}=2i$",
       r"$z=-\frac\pi2i$ 둘레: $f(z)=\frac{e^z}{z-\frac\pi2i}$, $2\pi i\cdot\frac{-i}{-\pi i}=2i$",
       r"합: $4i$"],
  check=_c)


def _c():
    assert diff(exp(z)/(1 - z), z, 2).subs(z, 0) == 5
    assert NEAR(contour(lambda w: mp.exp(w)/(w**3*(1 - w)), 0, 0.5), complex(5*pi*I))
P(id="F3-95", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=\frac12$ 에 대하여 $\displaystyle\oint\frac{e^z}{z^3(1-z)}\,dz$ 를 구하시오.",
  hint=r"$f(z)=\frac{e^z}{1-z}$ 로 두면 $\oint\frac{f(z)}{z^3}dz=\frac{2\pi i}{2!}f''(0)$. $f''(0)$ 은 매클로린 급수의 $z^2$ 계수의 $2$ 배예요.",
  ans=r"$5\pi i$",
  sol=[r"원 안의 특이점은 $z=0$ 뿐 ($z=1$ 은 밖). $f(z)=\frac{e^z}{1-z}=1+2z+\frac52z^2+\cdots$",
       r"$f''(0)=2!\cdot\frac52=5$",
       r"$\frac{2\pi i}{2!}\cdot5=5\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: (3*w*w + 2)/((w - 1)*(w*w + 9)), 2, 2), complex(pi*I))
    assert abs(3*I - 2) > 2
P(id="F3-96", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z-2|=2$ 에 대하여 $\displaystyle\oint\frac{3z^2+2}{(z-1)(z^2+9)}\,dz$ 를 구하시오.",
  hint=r"특이점 $1,\ \pm3i$ 중 원 $|z-2|=2$ 안에 있는 것을 가려요: $|\pm3i-2|=\sqrt{13}$.",
  ans=r"$\pi i$",
  sol=[r"$|1-2|=1<2$ → $z=1$ 은 안.  $|\pm3i-2|=\sqrt{13}>2$ → 밖",
       r"$f(z)=\frac{3z^2+2}{z^2+9}$ → $f(1)=\frac{5}{10}=\frac12$",
       r"$2\pi if(1)=\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: mp.log(w)/(w - 2)**2, 2, 1), complex(pi*I))
P(id="F3-97", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z-2|=1$ 에 대하여 $\displaystyle\oint\frac{\operatorname{Ln}z}{(z-2)^2}\,dz$ 를 구하시오.",
  hint=r"원 $|z-2|=1$ 과 그 내부는 오른쪽 반평면에 있어 $\operatorname{Ln}z$ 가 해석적이에요. $\oint\frac{f(z)}{(z-z_0)^2}dz=2\pi if'(z_0)$.",
  ans=r"$\pi i$",
  sol=[r"$f(z)=\operatorname{Ln}z$ 는 $\operatorname{Re}z>0$ 에서 해석적이고 $f'(z)=\frac1z$",
       r"$2\pi if'(2)=2\pi i\cdot\frac12=\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda w: abs(w)**2/w, 0, 1), complex(2*pi*I))
P(id="F3-98", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 개념 · 새 문제",
  q=r"양의 방향 단위원 $C:\ |z|=1$ 에 대하여 $\displaystyle\oint_C\frac{|z|^2}{z}\,dz$ 를 구하고, 이 값이 $g(z)=|z|^2$ 에 코시 적분 공식을 형식적으로 적용한 $2\pi ig(0)=0$ 과 다른 이유를 쓰시오.",
  hint=r"원 위에서는 $|z|^2=1$ 이에요. 코시 적분 공식의 가정을 다시 확인해요.",
  ans=r"$2\pi i$ — $|z|^2$ 은 해석함수가 아니라 코시 적분 공식을 쓸 수 없어요.",
  sol=[r"$C$ 위에서 $|z|^2=1$ → $\oint_C\frac{dz}{z}=2\pi i$",
       r"코시 적분 공식은 $g$ 가 $C$ 와 그 내부에서 <b>해석적</b>일 때만 성립해요. $|z|^2$ 은 $z=0$ 에서만 미분가능하고 해석적인 점이 없어요."],
  check=_c)


def _c():
    assert abs(mp.sin(10j)) > 1e4
    assert EQ(sin(10*I), I*sinh(10))
P(id="F3-99", ch=18, sec="18.4", type="18-cif",
  src=r"Zill 18.4 리우빌 정리 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$\sin z$ 는 전해석함수이고 $|\sin z|\le1$ 이므로, 리우빌 정리(유계인 전해석함수는 상수)에 의해 상수함수여야 한다.",
  hint=r"$|\sin x|\le1$ 은 실수 $x$ 에서만 성립해요. $z=iy$ 를 넣어 봐요.",
  ans=r"거짓 (F)",
  sol=[r"$\sin(iy)=i\sinh y$ → $|\sin(iy)|=|\sinh y|\to\infty$ ($y\to\infty$)",
       r"복소평면에서 $\sin z$ 는 유계가 아니므로 리우빌 정리의 가정이 성립하지 않아요. (리우빌 정리 자체는 옳아요.)"],
  check=_c)
