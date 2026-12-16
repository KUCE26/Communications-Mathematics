"""기말 2단계 · 표준 추가분 — Ch.19 급수와 유수: F2-100 ~ F2-120"""
from lib import *  # noqa: F401,F403

w = symbols('w')
m = symbols('m', positive=True)


# ───────── 19.1 수열과 급수 ─────────
def _c():
    r = (2 + I)/4
    assert EQ(r/(1 - r), (3 + 4*I)/5)
    assert abs(mp.nsum(lambda kk: (complex(r))**kk, [1, mp.inf]) - (0.6 + 0.8j)) < 1e-12
P(id="F2-100", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 예제 유형 · 숫자 바꾼 문제",
  q=r"급수 $\displaystyle\sum_{k=1}^\infty\frac{(2+i)^k}{4^k}$ 가 수렴함을 보이고 합을 구하시오.",
  hint=r"공비 $z=\frac{2+i}{4}$ 인 기하급수예요. $k=1$ 부터 시작하니 합은 $\frac{z}{1-z}$.",
  ans=r"$\dfrac{3+4i}{5}$",
  sol=[r"$|z|=\frac{\sqrt5}{4}<1$ → 수렴",
       r"$\frac{z}{1-z}=\frac{(2+i)/4}{(2-i)/4}=\frac{2+i}{2-i}=\frac{(2+i)^2}{5}=\frac{3+4i}{5}$"],
  check=_c)


def _c():
    assert abs(3 + 4*I) == 5
P(id="F2-101", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 예제 유형 · 새 문제",
  q=r"멱급수 $\displaystyle\sum_{k=0}^\infty(3+4i)^k(z-1+i)^k$ 의 수렴 중심과 수렴 반지름을 구하시오.",
  hint=r"근판정법 $\lim\sqrt[k]{|a_k|}=\frac1R$. $|3+4i|=5$.",
  ans=r"중심 $z_0=1-i$, 수렴 반지름 $R=\dfrac15$",
  sol=[r"$(z-1+i)^k=(z-(1-i))^k$ → 중심 $1-i$",
       r"$\sqrt[k]{|a_k|}=|3+4i|=5$ → $R=\frac15$, $\ |z-1+i|<\frac15$ 에서 수렴"],
  check=_c)


def _c():
    assert limit(((m + 1)/2**(m + 1))/(m/2**m), m, oo) == R(1, 2)
    assert limit((sqrt(2)**(m + 1)/(m + 1)**2)/(sqrt(2)**m/m**2), m, oo) == sqrt(2)
P(id="F2-102", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 예제 (비판정법) 유형 · 새 문제",
  q=r"비판정법으로 다음 급수의 수렴·발산을 판정하시오.<br>(a) $\displaystyle\sum_{k=1}^\infty k\left(\frac i2\right)^k$  (b) $\displaystyle\sum_{k=1}^\infty\frac{(1-i)^k}{k^2}$",
  hint=r"$L=\lim\left|\frac{z_{k+1}}{z_k}\right|$ 이 $1$ 보다 작으면 절대수렴, 크면 발산이에요.",
  ans=r"(a) $L=\dfrac12<1$ → 수렴 $\quad$ (b) $L=\sqrt2>1$ → 발산",
  sol=[r"(a) $\left|\frac{z_{k+1}}{z_k}\right|=\frac{k+1}{k}\cdot\frac12\to\frac12<1$ → 절대수렴",
       r"(b) $\left|\frac{z_{k+1}}{z_k}\right|=|1-i|\cdot\frac{k^2}{(k+1)^2}\to\sqrt2>1$ → 발산"],
  check=_c)


# ───────── 19.2 테일러 급수 ─────────
def _c():
    ser = series(1/(1 - z)**3, z, 0, 7).removeO()
    assert all(ser.coeff(z, kk) == R((kk + 1)*(kk + 2), 2) for kk in range(7))
P(id="F2-103", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 예제 유형 · 숫자 바꾼 문제",
  q=r"$\dfrac{1}{1-z}=\displaystyle\sum_{k=0}^\infty z^k$ 를 항별로 두 번 미분해 $f(z)=\dfrac{1}{(1-z)^3}$ 의 매클로린 급수를 구하시오.",
  hint=r"멱급수는 수렴원 안에서 항별 미분이 돼요. $\left(\frac{1}{1-z}\right)''=\frac{2}{(1-z)^3}$.",
  ans=r"$\dfrac{1}{(1-z)^3}=\sum_{k=0}^\infty\dfrac{(k+1)(k+2)}{2}z^k=1+3z+6z^2+\cdots\ \ (|z|<1)$",
  sol=[r"$\frac{d^2}{dz^2}\sum_{k=0}^\infty z^k=\sum_{k=2}^\infty k(k-1)z^{k-2}$ 이고 좌변은 $\frac{2}{(1-z)^3}$",
       r"지수를 맞추면($k\to k+2$) $\frac{2}{(1-z)^3}=\sum_{k=0}^\infty(k+2)(k+1)z^k$ → 양변을 $2$ 로 나눠요. 수렴 반지름은 그대로 $1$"],
  check=_c)


def _c():
    ser = series(1/(1 - z), z, I, 5).removeO()
    pol = expand(ser.subs(z, w + I))
    for kk in range(5):
        assert EQ(pol.coeff(w, kk), 1/(1 - I)**(kk + 1))
    assert abs(1 - I) == sqrt(2)
P(id="F2-104", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{1-z}$ 을 $z_0=i$ 중심의 테일러 급수로 전개하고 수렴 반지름을 구하시오.",
  hint=r"$1-z=(1-i)-(z-i)$ 로 쓰고 $(1-i)$ 로 묶어 기하급수를 만들어요.",
  ans=r"$\sum_{k=0}^\infty\dfrac{(z-i)^k}{(1-i)^{k+1}}$, 수렴 반지름 $\sqrt2$",
  sol=[r"$\frac{1}{1-z}=\frac{1}{(1-i)-(z-i)}=\frac{1}{1-i}\cdot\frac{1}{1-\frac{z-i}{1-i}}=\sum_{k=0}^\infty\frac{(z-i)^k}{(1-i)^{k+1}}$",
       r"$\left|\frac{z-i}{1-i}\right|<1$ → $|z-i|<\sqrt2$ (중심 $i$ 에서 특이점 $1$ 까지의 거리)"],
  check=_c)


def _c():
    assert EQ(series(sin(z)**2, z, 0, 8).removeO(), z**2 - z**4/3 + 2*z**6/45)
P(id="F2-105", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 예제 유형 · 새 문제",
  q=r"$f(z)=\sin^2z$ 의 매클로린 급수에서 $0$ 이 아닌 처음 세 항을 구하시오.",
  hint=r"$\sin^2z=\frac{1-\cos2z}{2}$ 로 바꾸고 $\cos2z$ 의 급수를 써요.",
  ans=r"$z^2-\dfrac{z^4}{3}+\dfrac{2z^6}{45}-\cdots$",
  sol=[r"$\cos2z=1-2z^2+\frac23z^4-\frac{4}{45}z^6+\cdots$",
       r"$\sin^2z=\frac{1-\cos2z}{2}=z^2-\frac{z^4}{3}+\frac{2z^6}{45}-\cdots$"],
  check=_c)


def _c():
    assert EQ(series(exp(z)/(1 - z), z, 0, 4).removeO(), 1 + 2*z + R(5, 2)*z**2 + R(8, 3)*z**3)
P(id="F2-106", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{e^z}{1-z}$ 의 매클로린 급수를 $z^3$ 항까지 구하시오.",
  hint=r"$e^z=1+z+\frac{z^2}{2}+\frac{z^3}{6}+\cdots$ 와 $\frac{1}{1-z}=1+z+z^2+z^3+\cdots$ 를 곱해 같은 차수끼리 모아요.",
  ans=r"$1+2z+\dfrac52z^2+\dfrac83z^3+\cdots$",
  sol=[r"$z^n$ 의 계수는 $e^z$ 의 계수를 $0$ 차부터 $n$ 차까지 더한 값: $c_n=\sum_{j=0}^n\frac1{j!}$",
       r"$c_0=1$, $c_1=2$, $c_2=\frac52$, $c_3=\frac52+\frac16=\frac83$"],
  check=_c)


# ───────── 19.3 로랑 급수 ─────────
def _c():
    s = series(1/(z*(z + 2)), z, 0, 3).removeO()
    assert EQ(s - (1/(2*z) - R(1, 4) + z/8 - z**2/16), 0)
P(id="F2-107", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z(z+2)}$ 을 $0<|z|<2$ 에서 로랑 급수로 전개하시오.",
  hint=r"$\frac{1}{z+2}=\frac12\cdot\frac{1}{1+z/2}$ 를 $|z|<2$ 에서 기하급수로 펼친 뒤 $\frac1z$ 을 곱해요.",
  ans=r"$\sum_{k=0}^\infty\dfrac{(-1)^k}{2^{k+1}}z^{k-1}=\dfrac{1}{2z}-\dfrac14+\dfrac z8-\dfrac{z^2}{16}+\cdots$",
  sol=[r"$\frac{1}{z+2}=\frac12\sum_{k=0}^\infty\left(-\frac z2\right)^k=\sum_{k=0}^\infty\frac{(-1)^kz^k}{2^{k+1}}$ ($|z|<2$)",
       r"$\frac1z$ 을 곱하면 $\frac{1}{2z}-\frac14+\frac z8-\cdots$"],
  check=_c)


def _c():
    z0 = mp.mpc(3, 2)
    assert abs(mp.nsum(lambda kk: (-1)**kk*2**kk/z0**(kk + 2), [0, mp.inf]) - 1/(z0*(z0 + 2))) < 1e-12
P(id="F2-108", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z(z+2)}$ 을 $|z|>2$ 에서 로랑 급수로 전개하시오.",
  hint=r"$|z|>2$ 에서는 $\left|\frac2z\right|<1$. $\frac{1}{z+2}=\frac1z\cdot\frac{1}{1+2/z}$ 로 묶어요.",
  ans=r"$\sum_{k=0}^\infty\dfrac{(-1)^k2^k}{z^{k+2}}=\dfrac{1}{z^2}-\dfrac{2}{z^3}+\dfrac{4}{z^4}-\cdots$",
  sol=[r"$\frac{1}{z+2}=\frac1z\sum_{k=0}^\infty\left(-\frac2z\right)^k=\sum_{k=0}^\infty\frac{(-1)^k2^k}{z^{k+1}}$",
       r"$\frac1z$ 을 곱하면 $\sum_{k=0}^\infty\frac{(-1)^k2^k}{z^{k+2}}$ (같은 함수라도 영역이 바뀌면 급수가 달라져요)"],
  check=_c)


def _c():
    z0 = mp.mpc(1.5, 1)
    val = -mp.nsum(lambda kk: 1/z0**(kk + 1), [0, mp.inf])/2 - mp.nsum(lambda kk: (z0/3)**kk, [0, mp.inf])/6
    assert abs(val - 1/((z0 - 1)*(z0 - 3))) < 1e-12
    assert EQ(apart(1/((z - 1)*(z - 3)), z) - (-1/(2*(z - 1)) + 1/(2*(z - 3))), 0)
P(id="F2-109", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{(z-1)(z-3)}$ 을 환형 영역 $1<|z|<3$ 에서 로랑 급수로 전개하시오.",
  hint=r"부분분수 $-\frac12\cdot\frac{1}{z-1}+\frac12\cdot\frac{1}{z-3}$. $|z|>1$ 이라 앞은 $\frac1z$ 의 거듭제곱, $|z|<3$ 이라 뒤는 $z$ 의 거듭제곱으로 펼쳐요.",
  ans=r"$-\dfrac12\sum_{k=0}^\infty\dfrac{1}{z^{k+1}}-\dfrac16\sum_{k=0}^\infty\dfrac{z^k}{3^k}$",
  sol=[r"$\frac{1}{z-1}=\frac1z\cdot\frac{1}{1-1/z}=\sum_{k=0}^\infty\frac{1}{z^{k+1}}$ ($|z|>1$)",
       r"$\frac{1}{z-3}=-\frac13\cdot\frac{1}{1-z/3}=-\frac13\sum_{k=0}^\infty\frac{z^k}{3^k}$ ($|z|<3$)",
       r"$f(z)=-\frac12\sum\frac{1}{z^{k+1}}-\frac16\sum\frac{z^k}{3^k}$"],
  check=_c)


def _c():
    s = series(exp(-w), w, 0, 4).removeO().subs(w, 1/z**3)
    assert EQ(s - (1 - 1/z**3 + 1/(2*z**6) - 1/(6*z**9)), 0)
    assert NEAR(contour(lambda q: mp.exp(-1/q**3), 0, 1), 0)
P(id="F2-110", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 예제 유형 · 숫자 바꾼 문제",
  q=r"$f(z)=e^{-1/z^3}$ 의 $0<|z|$ 에서의 로랑 급수를 구하고, $z=0$ 의 특이점 종류와 $\operatorname{Res}(f,0)$ 을 쓰시오.",
  hint=r"$e^w=\sum\frac{w^k}{k!}$ 에 $w=-\frac{1}{z^3}$ 을 넣어요.",
  ans=r"$\sum_{k=0}^\infty\dfrac{(-1)^k}{k!\,z^{3k}}=1-\dfrac{1}{z^3}+\dfrac{1}{2z^6}-\cdots$, 본질적 특이점, $\operatorname{Res}(f,0)=0$",
  sol=[r"$e^{-1/z^3}=1-\frac{1}{z^3}+\frac{1}{2!z^6}-\frac{1}{3!z^9}+\cdots$",
       r"음의 거듭제곱 항이 무한히 많아 본질적 특이점",
       r"$\frac1z$ 항이 없으므로(차수가 모두 $3$ 의 배수) 유수는 $0$"],
  check=_c)


def _c():
    s = series(1/((w + 1)**2*w), w, 0, 3).removeO()
    assert EQ(s - (1/w - 2 + 3*w - 4*w**2), 0)
P(id="F2-111", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z^2(z-1)}$ 을 $0<|z-1|<1$ 에서 로랑 급수로 전개하시오.",
  hint=r"$\frac{1}{z^2}=\frac{1}{(1+(z-1))^2}$. $\frac{1}{(1+w)^2}=\sum_{k=0}^\infty(-1)^k(k+1)w^k$ ($|w|<1$) 를 써요.",
  ans=r"$\sum_{k=0}^\infty(-1)^k(k+1)(z-1)^{k-1}=\dfrac{1}{z-1}-2+3(z-1)-4(z-1)^2+\cdots$",
  sol=[r"$w=z-1$: $\frac{1}{z^2}=\frac{1}{(1+w)^2}=1-2w+3w^2-4w^3+\cdots$",
       r"$\frac1w$ 을 곱하면 $\frac{1}{z-1}-2+3(z-1)-4(z-1)^2+\cdots$"],
  check=_c)


# ───────── 19.4 영점과 극점 ─────────
def _c():
    f1, f2 = exp(z) - 1 - z, (1 - cos(z))*sin(z)
    assert [diff(f1, z, kk).subs(z, 0) for kk in range(3)] == [0, 0, 1]
    assert [diff(f2, z, kk).subs(z, 0) for kk in range(4)] == [0, 0, 0, 3]
P(id="F2-112", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 예제 유형 · 숫자 바꾼 문제",
  q=r"$z=0$ 이 다음 함수의 몇 차 영점인지 구하시오.<br>(a) $f(z)=e^z-1-z$  (b) $g(z)=(1-\cos z)\sin z$",
  hint=r"매클로린 급수의 가장 낮은 차수 항을 찾아요. 곱이면 두 인수의 차수를 더해요.",
  ans=r"(a) 2차 영점 $\quad$ (b) 3차 영점",
  sol=[r"(a) $e^z-1-z=\frac{z^2}{2!}+\frac{z^3}{3!}+\cdots$ → 가장 낮은 차수 $z^2$ → 2차",
       r"(b) $1-\cos z=\frac{z^2}{2}-\cdots$ (2차), $\sin z=z-\cdots$ (1차) → 곱은 $\frac{z^3}{2}-\cdots$ → 3차"],
  check=_c)


def _c():
    f = sin(z)/(z**2*(z - pi))
    assert limit(z*f, z, 0) == -1/pi
    assert limit(f, z, pi) == -1/pi**2
P(id="F2-113", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{\sin z}{z^2(z-\pi)}$ 의 특이점 $z=0$ 과 $z=\pi$ 를 각각 분류하시오.",
  hint=r"분자 $\sin z$ 는 $z=0$ 과 $z=\pi$ 에서 1차 영점이에요. 분모의 영점 차수에서 분자의 영점 차수를 빼요.",
  ans=r"$z=0$: 1차 극점(단순극),  $z=\pi$: 제거가능 특이점",
  sol=[r"$z=0$: 분모 2차 영점, 분자 1차 영점 → $2-1=1$ 차 극점 ($\lim_{z\to0}zf(z)=-\frac1\pi\ne0$)",
       r"$z=\pi$: 분모 1차 영점, 분자 1차 영점 → 상쇄되어 제거가능 ($\lim_{z\to\pi}f(z)=-\frac{1}{\pi^2}$)"],
  check=_c)


def _c():
    f = (z - 1)/(z**2 - 1)**2
    assert limit((z - 1)*f, z, 1) == R(1, 4)
    assert limit((z + 1)**2*f, z, -1) == -R(1, 2)
P(id="F2-114", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{z-1}{(z^2-1)^2}$ 의 극점과 그 차수를 구하시오.",
  hint=r"$(z^2-1)^2=(z-1)^2(z+1)^2$. 분자와 약분되는 인수를 먼저 정리해요.",
  ans=r"$z=1$: 1차 극점,  $z=-1$: 2차 극점",
  sol=[r"$f(z)=\frac{z-1}{(z-1)^2(z+1)^2}=\frac{1}{(z-1)(z+1)^2}$",
       r"$z=1$ 은 1차 극점(분자의 영점과 한 번 상쇄), $z=-1$ 은 2차 극점"],
  check=_c)


# ───────── 19.5 유수와 유수 정리 ─────────
def _c():
    f = (2*z + 6)/(z**2 + 4)
    assert EQ(residue(f, z, 2*I), 1 - 3*I/2) and EQ(residue(f, z, -2*I), 1 + 3*I/2)
P(id="F2-115", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{2z+6}{z^2+4}$ 의 두 극점에서의 유수를 각각 구하시오.",
  hint=r"$f=\frac{g}{h}$, 1차 극점이면 $\operatorname{Res}=\frac{g(z_0)}{h'(z_0)}=\frac{2z_0+6}{2z_0}$.",
  ans=r"$\operatorname{Res}(f,2i)=1-\dfrac32i$, $\ \operatorname{Res}(f,-2i)=1+\dfrac32i$",
  sol=[r"극점 $z=\pm2i$ (1차), $\operatorname{Res}(f,z_0)=\frac{2z_0+6}{2z_0}=1+\frac{3}{z_0}$",
       r"$z_0=2i$: $1+\frac{3}{2i}=1-\frac32i$",
       r"$z_0=-2i$: $1-\frac{3}{2i}=1+\frac32i$"],
  check=_c)


def _c():
    f = 1/((z - 2)**2*(z + 1))
    assert residue(f, z, 2) == -R(1, 9) and residue(f, z, -1) == R(1, 9)
P(id="F2-116", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 예제 2 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{(z-2)^2(z+1)}$ 의 $z=2$ 와 $z=-1$ 에서의 유수를 구하시오.",
  hint=r"$z=2$ 는 2차 극점: $\operatorname{Res}=\lim_{z\to2}\frac{d}{dz}\left[(z-2)^2f(z)\right]$.",
  ans=r"$\operatorname{Res}(f,2)=-\dfrac19$, $\ \operatorname{Res}(f,-1)=\dfrac19$",
  sol=[r"$z=2$: $\frac{d}{dz}\frac{1}{z+1}=-\frac{1}{(z+1)^2}$ → $z=2$ 에서 $-\frac19$",
       r"$z=-1$ (1차): $\lim_{z\to-1}\frac{1}{(z-2)^2}=\frac19$"],
  check=_c)


def _c():
    assert abs(3j - 2j) < 2 < abs(-3j - 2j)
    assert NEAR(contour(lambda q: (3*q + 2)/(q*q + 9), 2j, 2), complex(2*pi/3 + 3*pi*I))
P(id="F2-117", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 예제 유형 · 숫자 바꾼 문제",
  q=r"양의 방향 원 $|z-2i|=2$ 에 대하여 $\displaystyle\oint\frac{3z+2}{z^2+9}\,dz$ 를 유수 정리로 구하시오.",
  hint=r"극점 $\pm3i$ 중 원 $|z-2i|=2$ 안에 있는 것만 써요: $|3i-2i|=1$, $|-3i-2i|=5$.",
  ans=r"$\dfrac{2\pi}{3}+3\pi i$",
  sol=[r"$z=3i$ 는 원 안($1<2$), $z=-3i$ 는 원 밖($5>2$)",
       r"$\operatorname{Res}(f,3i)=\frac{9i+2}{6i}=\frac32-\frac{i}{3}$",
       r"$2\pi i\left(\frac32-\frac i3\right)=3\pi i+\frac{2\pi}3$"],
  check=_c)


def _c():
    assert residue(exp(z)/(z**2*(z + 2)), z, 0) == R(1, 4)
    assert NEAR(contour(lambda q: mp.exp(q)/(q*q*(q + 2)), 0, 1), complex(pi*I/2))
P(id="F2-118", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 예제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=1$ 에 대하여 $\displaystyle\oint\frac{e^z}{z^3+2z^2}\,dz$ 를 유수 정리로 구하시오.",
  hint=r"$z^3+2z^2=z^2(z+2)$. 원 안의 특이점은 2차 극점 $z=0$ 뿐이에요.",
  ans=r"$\dfrac{\pi i}{2}$",
  sol=[r"$z=0$ (2차 극점)만 원 안, $z=-2$ 는 원 밖",
       r"$\operatorname{Res}(f,0)=\lim_{z\to0}\frac{d}{dz}\frac{e^z}{z+2}=\lim_{z\to0}\frac{e^z(z+1)}{(z+2)^2}=\frac14$",
       r"$2\pi i\cdot\frac14=\frac{\pi i}2$"],
  check=_c)


# ───────── 19.6 실수 적분의 계산 ─────────
def _c():
    v = mp.quad(lambda th: 1/(5 + 4*mp.sin(th)), [0, mp.pi, 2*mp.pi])
    assert abs(v - 2*mp.pi/3) < 1e-12
    assert set(solve(2*z**2 + 5*I*z - 2, z)) == {-I/2, -2*I}
    assert EQ(2*pi*I*residue(1/(2*z**2 + 5*I*z - 2), z, -I/2), 2*pi/3)
P(id="F2-119", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 예제 유형 · 새 문제",
  q=r"복소적분을 이용해 $\displaystyle\int_0^{2\pi}\frac{d\theta}{5+4\sin\theta}$ 를 구하시오.",
  hint=r"$z=e^{i\theta}$: $\sin\theta=\frac{z-z^{-1}}{2i}$, $d\theta=\frac{dz}{iz}$. 정리하면 $\oint_{|z|=1}\frac{dz}{2z^2+5iz-2}$.",
  ans=r"$\dfrac{2\pi}{3}$",
  sol=[r"$\frac{1}{5+\frac{2}{i}(z-z^{-1})}\cdot\frac{dz}{iz}=\frac{dz}{5iz+2z^2-2}$",
       r"$2z^2+5iz-2=0$ → $z=\frac{-5i\pm3i}{4}=-\frac i2,\ -2i$. 단위원 안에는 $z=-\frac i2$ 만",
       r"$\operatorname{Res}=\frac{1}{4z+5i}\Big|_{z=-i/2}=\frac{1}{3i}$ → $2\pi i\cdot\frac{1}{3i}=\frac{2\pi}{3}$"],
  check=_c)


def _c():
    f = z**2/((z**2 + 1)*(z**2 + 9))
    assert EQ(2*pi*I*(residue(f, z, I) + residue(f, z, 3*I)), pi/4)
    assert EQ(integrate(x**2/((x**2 + 1)*(x**2 + 9)), (x, -oo, oo)), pi/4)
P(id="F2-120", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 예제 유형 · 새 문제",
  q=r"유수 정리를 이용해 $\displaystyle\int_{-\infty}^{\infty}\frac{x^2}{(x^2+1)(x^2+9)}\,dx$ 를 구하시오.",
  hint=r"분모 차수가 분자보다 2 크므로 상반평면 반원을 써요. 상반평면 극점은 $z=i$, $z=3i$.",
  ans=r"$\dfrac\pi4$",
  sol=[r"$\operatorname{Res}(f,i)=\frac{i^2}{(2i)(i^2+9)}=\frac{-1}{16i}$",
       r"$\operatorname{Res}(f,3i)=\frac{(3i)^2}{((3i)^2+1)(6i)}=\frac{-9}{-48i}=\frac{3}{16i}$",
       r"$2\pi i\left(-\frac{1}{16i}+\frac{3}{16i}\right)=2\pi\cdot\frac18=\frac\pi4$"],
  check=_c)
