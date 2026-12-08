"""기말 1단계 · 기본 추가분 — Ch.17 복소함수: F1-64 ~ F1-81"""
from lib import *  # noqa: F401,F403


# ───────── 17.1 복소수 ─────────
def _c():
    assert expand((2 + 3*I)*(1 - I)) == 5 + I
    assert EQ((2 + 3*I)/(1 - I), (-1 + 5*I)/2)
P(id="F1-64", ch=17, sec="17.1", type="17-roots",
  src=r"Zill 17.1 기본 공식 · 새 문제",
  q=r"$z_1=2+3i$, $z_2=1-i$ 일 때 $z_1z_2$ 와 $\dfrac{z_1}{z_2}$ 를 $a+bi$ 꼴로 구하시오.",
  hint=r"곱은 전개 후 $i^2=-1$. 나눗셈은 분모의 켤레 $1+i$ 를 분자·분모에 곱해요.",
  ans=r"$z_1z_2=5+i$, $\ \dfrac{z_1}{z_2}=-\dfrac12+\dfrac52i$",
  sol=[r"$z_1z_2=2-2i+3i-3i^2=5+i$",
       r"$\frac{z_1}{z_2}=\frac{(2+3i)(1+i)}{(1-i)(1+i)}=\frac{2+2i+3i-3}{2}=\frac{-1+5i}{2}$"],
  check=_c)


def _c():
    w = 3 - 4*I
    assert abs(w) == 5 and w.conjugate() == 3 + 4*I and EQ(1/w, (3 + 4*I)/25)
P(id="F1-65", ch=17, sec="17.1", type="17-roots",
  src=r"Zill 17.1 기본 공식 · 새 문제",
  q=r"$z=3-4i$ 에 대하여 $|z|$, $\bar z$, $\dfrac1z$ 을 구하시오.",
  hint=r"$|z|=\sqrt{x^2+y^2}$, $\ \frac1z=\frac{\bar z}{|z|^2}$ 예요.",
  ans=r"$|z|=5$, $\ \bar z=3+4i$, $\ \dfrac1z=\dfrac{3+4i}{25}$",
  sol=[r"$|z|=\sqrt{9+16}=5$, $\ \bar z=3+4i$",
       r"$\frac1z=\frac{\bar z}{z\bar z}=\frac{3+4i}{25}$"],
  check=_c)


def _c():
    assert set(solve(z**2 + 2*z + 5, z)) == {-1 + 2*I, -1 - 2*I}
P(id="F1-66", ch=17, sec="17.1", type="17-roots",
  src=r"Zill 17.1 기본 공식 · 새 문제",
  q=r"방정식 $z^2+2z+5=0$ 의 해를 구하시오.",
  hint=r"근의 공식을 쓰면 판별식이 음수예요. $\sqrt{-16}=4i$ 로 계산해요.",
  ans=r"$z=-1\pm2i$",
  sol=[r"$z=\frac{-2\pm\sqrt{4-20}}{2}=\frac{-2\pm4i}{2}=-1\pm2i$",
       r"(완전제곱: $(z+1)^2=-4$ → $z+1=\pm2i$)"],
  check=_c)


# ───────── 17.2 거듭제곱과 제곱근 ─────────
def _c():
    assert EQ(sqrt(2)*(cos(3*pi/4) + I*sin(3*pi/4)), -1 + I)
P(id="F1-67", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 기본 공식 · 새 문제",
  q=r"$z=-1+i$ 를 극형식 $r(\cos\theta+i\sin\theta)$ 로 나타내시오. (주편각 $-\pi<\theta\le\pi$ 사용)",
  hint=r"$r=|z|$. 점 $(-1,1)$ 은 제2사분면이라 $\tan^{-1}(-1)=-\frac\pi4$ 를 그대로 쓰면 안 돼요.",
  ans=r"$z=\sqrt2\left(\cos\dfrac{3\pi}4+i\sin\dfrac{3\pi}4\right)$",
  sol=[r"$r=\sqrt{(-1)^2+1^2}=\sqrt2$",
       r"제2사분면이므로 $\operatorname{Arg}z=\pi-\frac\pi4=\frac{3\pi}4$"],
  check=_c)


def _c():
    assert expand((1 - I)**8) == 16
P(id="F1-68", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 기본 공식 · 새 문제",
  q=r"$(1-i)^8$ 을 극형식을 이용해 계산하시오.",
  hint=r"$1-i=\sqrt2\left(\cos\left(-\frac\pi4\right)+i\sin\left(-\frac\pi4\right)\right)$ 에 드 무아브르 정리를 써요.",
  ans=r"$16$",
  sol=[r"$|1-i|=\sqrt2$, $\ \operatorname{Arg}(1-i)=-\frac\pi4$",
       r"$(1-i)^8=(\sqrt2)^8\left(\cos(-2\pi)+i\sin(-2\pi)\right)=16$"],
  check=_c)


def _c():
    for w in (sqrt(3) + I, -sqrt(3) + I, -2*I):
        assert expand(w**3) == 8*I
P(id="F1-69", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 기본 공식 · 새 문제",
  q=r"$8i$ 의 세제곱근을 모두 직교형식으로 구하시오.",
  hint=r"$8i=8\left(\cos\frac\pi2+i\sin\frac\pi2\right)$. $w_k=2\left[\cos\frac{\pi/2+2k\pi}{3}+i\sin\frac{\pi/2+2k\pi}{3}\right]$, $k=0,1,2$.",
  ans=r"$\sqrt3+i,\ \ -\sqrt3+i,\ \ -2i$",
  sol=[r"$k=0$: $2\left(\cos\frac\pi6+i\sin\frac\pi6\right)=\sqrt3+i$",
       r"$k=1$: $2\left(\cos\frac{5\pi}6+i\sin\frac{5\pi}6\right)=-\sqrt3+i$",
       r"$k=2$: $2\left(\cos\frac{3\pi}2+i\sin\frac{3\pi}2\right)=-2i$"],
  check=_c)


# ───────── 17.3 복소평면의 집합 ─────────
def _c():
    lhs = xr**2 + (yr - 1)**2 - (xr**2 + (yr + 1)**2)
    assert solve(lhs, yr) == [0]
P(id="F1-70", ch=17, sec="17.3", type="17-roots",
  src=r"Zill 17.3 기본 공식 · 새 문제",
  q=r"$|z-i|=|z+i|$ 를 만족하는 점 $z=x+iy$ 의 자취를 구하시오.",
  hint=r"$z=x+iy$ 를 넣고 양변을 제곱해요. 기하적으로는 두 점 $i$, $-i$ 에서 같은 거리에 있는 점이에요.",
  ans=r"실수축 $y=0$",
  sol=[r"$x^2+(y-1)^2=x^2+(y+1)^2$ → $-2y=2y$ → $y=0$",
       r"$i$ 와 $-i$ 를 잇는 선분의 수직이등분선, 곧 실수축이에요."],
  check=_c)


# ───────── 17.4 복소함수 ─────────
def _c():
    w = expand((xr + I*yr)**2)
    assert re(w) == xr**2 - yr**2 and im(w) == 2*xr*yr
    assert expand((1 + 2*I)**2) == -3 + 4*I
P(id="F1-71", ch=17, sec="17.4", type="17-cr",
  src=r"Zill 17.4 기본 공식 · 새 문제",
  q=r"$f(z)=z^2$ 을 $f=u(x,y)+iv(x,y)$ 꼴로 나타내고, $f(1+2i)$ 를 구하시오.",
  hint=r"$z=x+iy$ 를 넣어 전개한 뒤 실수부와 허수부를 나눠요.",
  ans=r"$u=x^2-y^2$, $\ v=2xy$, $\ f(1+2i)=-3+4i$",
  sol=[r"$(x+iy)^2=x^2-y^2+2ixy$ → $u=x^2-y^2$, $v=2xy$",
       r"$x=1,\ y=2$: $u=-3$, $v=4$ → $f(1+2i)=-3+4i$"],
  check=_c)


def _c():
    assert limit((z**2 + 1)/(z - I), z, I) == 2*I
P(id="F1-72", ch=17, sec="17.4", type="17-cr",
  src=r"Zill 17.4 기본 공식 · 새 문제",
  q=r"$\displaystyle\lim_{z\to i}\frac{z^2+1}{z-i}$ 를 구하시오.",
  hint=r"$z^2+1=(z-i)(z+i)$ 로 인수분해해 약분해요.",
  ans=r"$2i$",
  sol=[r"$\frac{z^2+1}{z-i}=\frac{(z-i)(z+i)}{z-i}=z+i\ (z\ne i)$",
       r"$\lim_{z\to i}(z+i)=2i$"],
  check=_c)


# ───────── 17.5 코시-리만 방정식 ─────────
def _c():
    u, v = xr, -yr
    assert diff(u, xr) == 1 and diff(v, yr) == -1
P(id="F1-73", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 기본 공식 · 새 문제",
  q=r"$f(z)=\bar z=x-iy$ 가 어떤 점에서도 미분가능하지 않음을 코시-리만 방정식으로 보이시오.",
  hint=r"$u=x$, $v=-y$ 에서 $u_x$ 와 $v_y$ 를 비교해요.",
  ans=r"$u_x=1\ne-1=v_y$ → 모든 점에서 C-R 방정식이 성립하지 않아 미분불가능(해석적인 점 없음)",
  sol=[r"$u=x$, $v=-y$ → $u_x=1$, $v_y=-1$",
       r"$u_x=v_y$ 가 어떤 점에서도 성립하지 않으므로 $f$ 는 모든 점에서 미분불가능해요. (C-R 방정식은 미분가능의 필요조건)"],
  check=_c)


def _c():
    u, v = exp(xr)*cos(yr), exp(xr)*sin(yr)
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
    assert EQ(diff(u, xr) + I*diff(v, xr), exp(xr + I*yr))
P(id="F1-74", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 기본 공식 · 새 문제",
  q=r"$f(z)=e^x\cos y+ie^x\sin y$ 가 모든 점에서 코시-리만 방정식을 만족함을 보이고 $f'(z)$ 를 구하시오.",
  hint=r"$u=e^x\cos y$, $v=e^x\sin y$. $f'(z)=u_x+iv_x$.",
  ans=r"$f'(z)=e^x\cos y+ie^x\sin y=e^z$",
  sol=[r"$u_x=e^x\cos y=v_y$, $\ u_y=-e^x\sin y=-v_x$ → 모든 점에서 성립 (편도함수 연속 → 전해석함수)",
       r"$f'(z)=u_x+iv_x=e^x\cos y+ie^x\sin y=f(z)=e^z$"],
  check=_c)


def _c():
    u, v = xr**2 - yr**2 + 2*xr, 2*xr*yr + 2*yr
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
    zz = xr + I*yr
    assert EQ(expand(zz**2 + 2*zz) - (u + I*v), 0)
    assert EQ(diff(u, xr) + I*diff(v, xr), 2*zz + 2)
P(id="F1-75", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 기본 공식 · 새 문제",
  q=r"$f(z)=(x^2-y^2+2x)+i(2xy+2y)$ 가 해석적임을 보이고 $f'(z)$ 를 $z$ 의 식으로 구하시오.",
  hint=r"$u_x=v_y$, $u_y=-v_x$ 를 확인한 뒤 $f'(z)=u_x+iv_x$ 를 $x+iy$ 로 묶어요.",
  ans=r"$f'(z)=2z+2$ $\ \big(f(z)=z^2+2z\big)$",
  sol=[r"$u_x=2x+2=v_y$, $\ u_y=-2y=-v_x$ → 모든 점에서 C-R 성립, 편도함수 연속 → 해석적",
       r"$f'(z)=u_x+iv_x=2x+2+2iy=2(x+iy)+2=2z+2$"],
  check=_c)


def _c():
    u, w = xr**2 - yr**2, xr**2 + yr**2
    assert diff(u, xr, 2) + diff(u, yr, 2) == 0 and diff(w, xr, 2) + diff(w, yr, 2) == 4
    v = 2*xr*yr
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
P(id="F1-76", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 기본 공식 · 새 문제",
  q=r"$u_1=x^2-y^2$ 과 $u_2=x^2+y^2$ 중 조화함수인 것을 고르고, 그 함수의 조화켤레함수 $v$ ($v(0,0)=0$) 를 구하시오.",
  hint=r"라플라스 방정식 $u_{xx}+u_{yy}=0$ 을 확인해요. 켤레는 $v_y=u_x$, $v_x=-u_y$ 로 구해요.",
  ans=r"$u_1$ 만 조화함수, $\ v=2xy$",
  sol=[r"$u_1$: $u_{xx}+u_{yy}=2-2=0$ → 조화함수.  $u_2$: $2+2=4\ne0$ → 조화함수 아님",
       r"$v_y=u_x=2x$ → $v=2xy+h(x)$, $\ v_x=2y+h'(x)=-u_y=2y$ → $h'=0$",
       r"$v(0,0)=0$ → $v=2xy$ ($f=u+iv=z^2$)"],
  check=_c)


def _c():
    u, v = xr*yr, (yr**2 - xr**2)/2
    assert diff(u, xr, 2) + diff(u, yr, 2) == 0
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
    assert EQ(expand(-I*(xr + I*yr)**2/2) - (u + I*v), 0)
P(id="F1-77", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 기본 공식 · 새 문제",
  q=r"$u(x,y)=xy$ 의 조화켤레함수 $v(x,y)$ 를 구하시오. ($v(0,0)=0$)",
  hint=r"$v_y=u_x=y$ 를 $y$ 로 적분하고, $v_x=-u_y=-x$ 로 남은 $h(x)$ 를 정해요.",
  ans=r"$v=\dfrac{y^2-x^2}{2}$ $\ \left(f(z)=-\dfrac i2z^2\right)$",
  sol=[r"$u_{xx}+u_{yy}=0$ → 조화함수",
       r"$v=\int y\,dy=\frac{y^2}{2}+h(x)$, $\ v_x=h'(x)=-x$ → $h=-\frac{x^2}{2}+C$",
       r"$v(0,0)=0$ → $C=0$, $\ v=\frac{y^2-x^2}{2}$"],
  check=_c)


# ───────── 17.6 지수함수와 로그함수 ─────────
def _c():
    assert EQ(exp(log(2) + I*pi/3), 1 + sqrt(3)*I)
P(id="F1-78", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 기본 공식 · 새 문제",
  q=r"$e^{\ln2+\frac{\pi}{3}i}$ 를 $a+bi$ 꼴로 나타내시오.",
  hint=r"$e^{x+iy}=e^x(\cos y+i\sin y)$ 예요.",
  ans=r"$1+\sqrt3\,i$",
  sol=[r"$e^{\ln2}=2$ 이므로 $e^{\ln2+\frac\pi3i}=2\left(\cos\frac\pi3+i\sin\frac\pi3\right)$",
       r"$=2\left(\frac12+\frac{\sqrt3}2i\right)=1+\sqrt3\,i$"],
  check=_c)


def _c():
    assert EQ(log(-3), log(3) + I*pi)
    assert EQ(log(sqrt(3) - I), log(2) - I*pi/6)
P(id="F1-79", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 기본 공식 · 숫자 바꾼 문제",
  q=r"로그의 주값 $\operatorname{Ln}(-3)$ 와 $\operatorname{Ln}(\sqrt3-i)$ 를 구하시오.",
  hint=r"$\operatorname{Ln}z=\ln|z|+i\operatorname{Arg}z$, $\ -\pi<\operatorname{Arg}z\le\pi$.",
  ans=r"$\operatorname{Ln}(-3)=\ln3+\pi i$, $\ \operatorname{Ln}(\sqrt3-i)=\ln2-\dfrac\pi6i$",
  sol=[r"$|-3|=3$, $\operatorname{Arg}(-3)=\pi$ → $\ln3+\pi i$",
       r"$|\sqrt3-i|=2$, $\operatorname{Arg}(\sqrt3-i)=-\frac\pi6$ → $\ln2-\frac\pi6i$"],
  check=_c)


def _c():
    for kk in (-1, 0, 2):
        assert EQ(exp(I*(-pi/2 + 2*kk*pi)), -I)
    assert EQ(log(-I), -I*pi/2)
P(id="F1-80", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 기본 공식 · 숫자 바꾼 문제",
  q=r"$\ln(-i)$ 의 모든 값과 주값 $\operatorname{Ln}(-i)$ 를 구하시오.",
  hint=r"$\ln z=\ln|z|+i(\operatorname{Arg}z+2n\pi)$. $|-i|=1$, $\operatorname{Arg}(-i)=-\frac\pi2$.",
  ans=r"$\ln(-i)=i\left(-\dfrac\pi2+2n\pi\right)\ (n\in\mathbb Z)$, $\ \operatorname{Ln}(-i)=-\dfrac{\pi}{2}i$",
  sol=[r"$\ln|-i|=\ln1=0$, $\ \arg(-i)=-\frac\pi2+2n\pi$",
       r"$\ln(-i)=i\left(-\frac\pi2+2n\pi\right)$, 주값은 $n=0$: $-\frac\pi2i$"],
  check=_c)


# ───────── 17.7 삼각함수와 쌍곡선함수 ─────────
def _c():
    assert EQ(cos(2*I), cosh(2))
    assert EQ(sin(pi/2 + I*log(3)), R(5, 3))
P(id="F1-81", ch=17, sec="17.7", type="17-trans",
  src=r"Zill 17.7 기본 공식 · 숫자 바꾼 문제",
  q=r"(a) $\cos 2i$ 와 (b) $\sin\left(\dfrac\pi2+i\ln3\right)$ 의 값을 구하시오.",
  hint=r"$\cos(iy)=\cosh y$, $\ \sin(x+iy)=\sin x\cosh y+i\cos x\sinh y$, $\ \cosh(\ln3)=\frac{3+\frac13}{2}$.",
  ans=r"(a) $\cosh2=\dfrac{e^2+e^{-2}}{2}$ $\quad$ (b) $\dfrac53$",
  sol=[r"(a) $\cos 2i=\frac{e^{i\cdot 2i}+e^{-i\cdot 2i}}{2}=\frac{e^{-2}+e^2}{2}=\cosh2$ (실수이고 $1$ 보다 커요)",
       r"(b) $\sin\frac\pi2\cosh(\ln3)+i\cos\frac\pi2\sinh(\ln3)=\cosh(\ln3)=\frac{3+1/3}{2}=\frac53$"],
  check=_c)
