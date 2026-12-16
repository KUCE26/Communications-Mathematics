"""기말 2단계 · 표준 추가분 — Ch.17 복소함수: F2-64 ~ F2-81"""
from lib import *  # noqa: F401,F403


# ───────── 17.1 복소수 ─────────
def _c():
    assert EQ((1 + 2*I)/(3 - 4*I) + (2 - I)/(5*I), -R(2, 5))
P(id="F2-64", ch=17, sec="17.1", type="17-roots",
  src=r"Zill 17.1 예제 유형 · 새 문제",
  q=r"$\dfrac{1+2i}{3-4i}+\dfrac{2-i}{5i}$ 를 $a+bi$ 꼴로 간단히 하시오.",
  hint=r"각 분수의 분모를 실수로 만들어요: 첫째는 $3+4i$, 둘째는 $-i$ 를 분자·분모에 곱해요.",
  ans=r"$-\dfrac25$",
  sol=[r"$\frac{1+2i}{3-4i}=\frac{(1+2i)(3+4i)}{25}=\frac{-5+10i}{25}=\frac{-1+2i}{5}$",
       r"$\frac{2-i}{5i}=\frac{(2-i)(-i)}{5}=\frac{-1-2i}{5}$",
       r"합: $\frac{-1+2i-1-2i}{5}=-\frac25$"],
  check=_c)


def _c():
    sol = solve([2*xr + yr - 3, 2*yr + xr], [xr, yr])
    assert sol == {xr: 2, yr: -1}
    w = 2 - I
    assert expand(2*w + I*w.conjugate()) == 3
P(id="F2-65", ch=17, sec="17.1", type="17-roots",
  src=r"Zill 17.1 연습문제 유형 · 새 문제",
  q=r"방정식 $2z+i\bar z=3$ 을 만족하는 복소수 $z$ 를 구하시오.",
  hint=r"$z=x+iy$, $\bar z=x-iy$ 를 넣고 실수부와 허수부를 각각 비교해요.",
  ans=r"$z=2-i$",
  sol=[r"$2(x+iy)+i(x-iy)=(2x+y)+i(2y+x)=3$",
       r"실수부 $2x+y=3$, 허수부 $x+2y=0$ → $x=2$, $y=-1$"],
  check=_c)


# ───────── 17.2 거듭제곱과 제곱근 ─────────
def _c():
    assert expand((sqrt(3) - I)**6) == -64
P(id="F2-66", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 예제 유형 · 새 문제",
  q=r"$(\sqrt3-i)^6$ 을 극형식을 이용해 계산하시오.",
  hint=r"$|\sqrt3-i|=2$, $\operatorname{Arg}(\sqrt3-i)=-\frac\pi6$ 이에요.",
  ans=r"$-64$",
  sol=[r"$\sqrt3-i=2\left(\cos\left(-\frac\pi6\right)+i\sin\left(-\frac\pi6\right)\right)$",
       r"$(\sqrt3-i)^6=2^6\left(\cos(-\pi)+i\sin(-\pi)\right)=-64$"],
  check=_c)


def _c():
    for sx in (1, -1):
        for sy in (1, -1):
            assert expand((sx*sqrt(2) + sy*sqrt(2)*I)**4) == -16
P(id="F2-67", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 예제 유형 · 새 문제",
  q=r"$-16$ 의 네제곱근을 모두 직교형식으로 구하시오.",
  hint=r"$-16=16(\cos\pi+i\sin\pi)$. $w_k=2\left[\cos\frac{\pi+2k\pi}{4}+i\sin\frac{\pi+2k\pi}{4}\right]$, $k=0,1,2,3$.",
  ans=r"$\sqrt2+\sqrt2i,\ \ -\sqrt2+\sqrt2i,\ \ -\sqrt2-\sqrt2i,\ \ \sqrt2-\sqrt2i$",
  sol=[r"$16^{1/4}=2$, 편각은 $\frac\pi4,\ \frac{3\pi}4,\ \frac{5\pi}4,\ \frac{7\pi}4$",
       r"$2\left(\pm\frac{\sqrt2}{2}\pm\frac{\sqrt2}{2}i\right)=\pm\sqrt2\pm\sqrt2i$ (네 가지 부호 조합)"],
  check=_c)


def _c():
    assert expand((1 + 2*I)**2) == -3 + 4*I and expand((-1 - 2*I)**2) == -3 + 4*I
P(id="F2-68", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 연습문제 유형 · 새 문제",
  q=r"$-3+4i$ 의 제곱근을 모두 직교형식으로 구하시오.",
  hint=r"$(x+iy)^2=-3+4i$ 로 두면 $x^2-y^2=-3$, $2xy=4$. 여기에 $x^2+y^2=|{-3+4i}|=5$ 를 함께 써요.",
  ans=r"$\pm(1+2i)$",
  sol=[r"$x^2-y^2=-3$, $x^2+y^2=5$ → $x^2=1$, $y^2=4$",
       r"$2xy=4>0$ 이라 $x,\ y$ 는 같은 부호 → $(x,y)=(1,2),\ (-1,-2)$",
       r"제곱근은 $1+2i$ 와 $-1-2i$"],
  check=_c)


def _c():
    w0 = (1 + I)/2**R(1, 3)
    assert EQ(expand(w0**3), -1 + I)
    for kk in range(3):
        w = 2**R(1, 6)*exp(I*(3*pi/4 + 2*kk*pi)/3)
        assert EQ(w**3, -1 + I)
P(id="F2-69", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 예제 유형 · 새 문제",
  q=r"$-1+i$ 의 세제곱근을 모두 극형식으로 구하고, $k=0$ 인 근(주 세제곱근)을 직교형식으로 쓰시오.",
  hint=r"$-1+i=\sqrt2\left(\cos\frac{3\pi}4+i\sin\frac{3\pi}4\right)$. 크기는 $(\sqrt2)^{1/3}=2^{1/6}$.",
  ans=r"$w_k=2^{1/6}\left[\cos\left(\dfrac\pi4+\dfrac{2k\pi}3\right)+i\sin\left(\dfrac\pi4+\dfrac{2k\pi}3\right)\right]\ (k=0,1,2)$, $\ w_0=\dfrac{1+i}{\sqrt[3]2}$",
  sol=[r"$r=\sqrt2$, $\theta=\frac{3\pi}4$ → $w_k=2^{1/6}\left[\cos\frac{3\pi/4+2k\pi}{3}+i\sin\frac{3\pi/4+2k\pi}{3}\right]$",
       r"편각은 $\frac\pi4,\ \frac{11\pi}{12},\ \frac{19\pi}{12}$",
       r"$w_0=2^{1/6}\cdot\frac{1+i}{\sqrt2}=2^{-1/3}(1+i)=\frac{1+i}{\sqrt[3]{2}}$"],
  check=_c)


# ───────── 17.3 복소평면의 집합 ─────────
def _c():
    expr = im(1/(xr + I*yr))
    assert EQ(simplify(expr + yr/(xr**2 + yr**2)), 0)
    # -y/(x^2+y^2) = 1  ⇔  x^2 + (y+1/2)^2 = 1/4
    assert EQ(expand(xr**2 + yr**2 + yr - (xr**2 + (yr + R(1, 2))**2 - R(1, 4))), 0)
P(id="F2-70", ch=17, sec="17.3", type="17-roots",
  src=r"Zill 17.3 연습문제 유형 · 새 문제",
  q=r"$\operatorname{Im}\left(\dfrac1z\right)=1$ 을 만족하는 점 $z$ 의 자취를 구하시오.",
  hint=r"$\frac1z=\frac{\bar z}{|z|^2}=\frac{x-iy}{x^2+y^2}$ 의 허수부를 $1$ 로 놓고 완전제곱으로 정리해요.",
  ans=r"중심 $-\dfrac i2$, 반지름 $\dfrac12$ 인 원 $x^2+\left(y+\dfrac12\right)^2=\dfrac14$ (원점 제외)",
  sol=[r"$\operatorname{Im}\frac1z=\frac{-y}{x^2+y^2}=1$ → $x^2+y^2+y=0$",
       r"$x^2+\left(y+\frac12\right)^2=\frac14$: 중심 $\left(0,-\frac12\right)$, 반지름 $\frac12$ 인 원",
       r"$z=0$ 에서는 $\frac1z$ 이 정의되지 않으므로 원점은 빼요."],
  check=_c)


# ───────── 17.4 복소함수 ─────────
def _c():
    f = (xr - I*yr)/(xr + I*yr)
    assert limit(f.subs(yr, 0), xr, 0) == 1
    assert limit(f.subs(xr, 0), yr, 0) == -1
P(id="F2-71", ch=17, sec="17.4", type="17-cr",
  src=r"Zill 17.4 예제 유형 · 새 문제",
  q=r"$\displaystyle\lim_{z\to0}\frac{\bar z}{z}$ 가 존재하지 않음을 보이시오.",
  hint=r"실수축($y=0$)과 허수축($x=0$)을 따라 접근했을 때의 값을 비교해요.",
  ans=r"실수축을 따라 $1$, 허수축을 따라 $-1$ → 경로에 따라 값이 달라 극한이 존재하지 않아요.",
  sol=[r"실수축 $z=x$: $\frac{\bar z}{z}=\frac xx=1$",
       r"허수축 $z=iy$: $\frac{\bar z}{z}=\frac{-iy}{iy}=-1$",
       r"두 경로의 극한이 다르므로 $\lim_{z\to0}\frac{\bar z}{z}$ 는 존재하지 않아요."],
  check=_c)


def _c():
    f = (2*z + 1)/(z - I)
    assert EQ(diff(f, z), -(1 + 2*I)/(z - I)**2)
    assert EQ(diff(f, z).subs(z, 0), 1 + 2*I)
P(id="F2-72", ch=17, sec="17.4", type="17-cr",
  src=r"Zill 17.4 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{2z+1}{z-i}$ 의 도함수 $f'(z)$ 와 $f'(0)$ 을 구하고, $f$ 가 해석적이지 않은 점을 쓰시오.",
  hint=r"몫의 미분법은 실함수와 같아요. 마지막에 $(-i)^2=-1$ 을 써요.",
  ans=r"$f'(z)=-\dfrac{1+2i}{(z-i)^2}$, $\ f'(0)=1+2i$, $\ z=i$ 에서 해석적이지 않아요.",
  sol=[r"$f'(z)=\frac{2(z-i)-(2z+1)}{(z-i)^2}=\frac{-2i-1}{(z-i)^2}$",
       r"$f'(0)=\frac{-(1+2i)}{(-i)^2}=\frac{-(1+2i)}{-1}=1+2i$",
       r"유리함수는 분모가 $0$ 인 점 $z=i$ 를 뺀 모든 점에서 해석적"],
  check=_c)


# ───────── 17.5 코시-리만 방정식 ─────────
def _c():
    u, v = xr**2 - yr**2, -2*xr*yr
    assert EQ(expand((xr - I*yr)**2) - (u + I*v), 0)
    sol = solve([diff(u, xr) - diff(v, yr), diff(u, yr) + diff(v, xr)], [xr, yr])
    assert sol == {xr: 0, yr: 0}
P(id="F2-73", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 예제 유형 · 숫자 바꾼 문제",
  q=r"$f(z)=\bar z^{\,2}$ 이 미분가능한 점과 해석적인 점을 모두 구하시오.",
  hint=r"$\bar z^{\,2}=(x-iy)^2$ 을 $u+iv$ 로 나누고 C-R 방정식이 성립하는 점을 찾아요. 해석적이려면 그 점의 근방 전체에서 미분가능해야 해요.",
  ans=r"미분가능: $z=0$ 한 점뿐 ($f'(0)=0$),  해석적인 점: 없음",
  sol=[r"$\bar z^{\,2}=(x-iy)^2=(x^2-y^2)-2ixy$ → $u=x^2-y^2$, $v=-2xy$",
       r"$u_x=2x$, $v_y=-2x$ → $x=0$. $\ u_y=-2y$, $-v_x=2y$ → $y=0$. C-R 은 원점에서만 성립",
       r"편도함수가 연속이므로 $z=0$ 에서 미분가능, $f'(0)=u_x+iv_x=0$",
       r"원점의 어떤 근방에서도 다른 점은 미분불가능 → 해석적인 점은 없어요."],
  check=_c)


def _c():
    u, v = xr**2 + 2*yr, 3*yr**2 - 2*xr
    assert EQ(diff(u, yr) + diff(v, xr), 0)
    assert solve(diff(u, xr) - diff(v, yr), xr) == [3*yr]
    assert diff(u, xr) + I*diff(v, xr) == 2*xr - 2*I
P(id="F2-74", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 예제 유형 · 숫자 바꾼 문제",
  q=r"$f(z)=(x^2+2y)+i(3y^2-2x)$ 가 미분가능한 점의 집합을 구하고, 그 위에서 $f'(z)$ 를 구하시오. 또 $f$ 가 해석적인 점이 있는지 말하시오.",
  hint=r"C-R 두 식 중 하나는 항상 성립하고, 다른 하나가 조건을 줘요.",
  ans=r"직선 $x=3y$ 위에서만 미분가능, $f'(z)=2x-2i$, 해석적인 점은 없음",
  sol=[r"$u_y=2=-v_x$ → 항상 성립.  $u_x=2x$, $v_y=6y$ → $2x=6y$, 곧 $x=3y$",
       r"직선 $x=3y$ 위에서 $f'(z)=u_x+iv_x=2x-2i$",
       r"직선은 어떤 점의 근방(원판)도 포함하지 못하므로 해석적인 점은 없어요."],
  check=_c)


def _c():
    b, c = symbols('b c', real=True)
    u, v = 3*xr + yr, b*xr + c*yr
    sol = solve([diff(u, xr) - diff(v, yr), diff(u, yr) + diff(v, xr)], [b, c])
    assert sol == {b: -1, c: 3}
    assert EQ(expand((3 - I)*(xr + I*yr)) - (u + I*v).subs(sol), 0)
P(id="F2-75", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 연습문제 유형 · 새 문제",
  q=r"$f(z)=(3x+y)+i(bx+cy)$ 가 모든 점에서 해석적이 되도록 실수 $b,\ c$ 를 정하고, $f(z)$ 를 $z$ 의 식으로 나타내시오.",
  hint=r"$u_x=v_y$ 에서 $c$, $u_y=-v_x$ 에서 $b$ 가 정해져요.",
  ans=r"$b=-1$, $c=3$, $\ f(z)=(3-i)z$",
  sol=[r"$u_x=3=v_y=c$ → $c=3$",
       r"$u_y=1=-v_x=-b$ → $b=-1$",
       r"$f=3x+y+i(3y-x)=(3-i)(x+iy)=(3-i)z$"],
  check=_c)


def _c():
    u, v = xr**3 - 3*xr*yr**2 + 6*xr*yr, 3*xr**2*yr - yr**3 + 3*yr**2 - 3*xr**2
    assert EQ(diff(u, xr, 2) + diff(u, yr, 2), 0)
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
    zz = xr + I*yr
    assert EQ(expand(zz**3 - 3*I*zz**2) - (u + I*v), 0) and v.subs({xr: 0, yr: 0}) == 0
P(id="F2-76", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 예제 유형 · 숫자 바꾼 문제",
  q=r"$u(x,y)=x^3-3xy^2+6xy$ 가 조화함수임을 보이고, $v(0,0)=0$ 인 조화켤레함수 $v$ 와 해석함수 $f=u+iv$ 를 $z$ 의 식으로 구하시오.",
  hint=r"$v_y=u_x$ 를 $y$ 로 적분 → $v_x=-u_y$ 로 $h(x)$ 결정. $z^3=(x^3-3xy^2)+i(3x^2y-y^3)$, $z^2=(x^2-y^2)+2ixy$ 를 기억해요.",
  ans=r"$v=3x^2y-y^3+3y^2-3x^2$, $\ f(z)=z^3-3iz^2$",
  sol=[r"$u_{xx}=6x$, $u_{yy}=-6x$ → $u_{xx}+u_{yy}=0$",
       r"$v=\int(3x^2-3y^2+6y)\,dy=3x^2y-y^3+3y^2+h(x)$",
       r"$v_x=6xy+h'(x)=-u_y=6xy-6x$ → $h(x)=-3x^2$ ($v(0,0)=0$)",
       r"$f=(x^3-3xy^2)+i(3x^2y-y^3)+6xy-3i(x^2-y^2)=z^3-3iz^2$"],
  check=_c)


def _c():
    u, v = exp(xr)*sin(yr), -exp(xr)*cos(yr)
    assert EQ(diff(u, xr, 2) + diff(u, yr, 2), 0)
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
    assert EQ(simplify(expand(-I*exp(xr + I*yr), complex=True) - (u + I*v)), 0)
P(id="F2-77", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 예제 유형 · 새 문제",
  q=r"$u(x,y)=e^x\sin y$ 의 조화켤레함수 $v$ 를 구하고(적분상수는 $0$), $f=u+iv$ 를 $z$ 의 식으로 나타내시오.",
  hint=r"$v_y=u_x=e^x\sin y$ 를 적분해요. $e^z=e^x\cos y+ie^x\sin y$ 에 무엇을 곱하면 실수부가 $e^x\sin y$ 가 되는지 생각해요.",
  ans=r"$v=-e^x\cos y$, $\ f(z)=-ie^z$",
  sol=[r"$v=\int e^x\sin y\,dy=-e^x\cos y+h(x)$",
       r"$v_x=-e^x\cos y+h'(x)=-u_y=-e^x\cos y$ → $h'=0$",
       r"$f=e^x\sin y-ie^x\cos y=-i(e^x\cos y+ie^x\sin y)=-ie^z$"],
  check=_c)


def _c():
    u, v = 2*xr*(1 - yr), xr**2 - yr**2 + 2*yr
    assert diff(u, xr, 2) + diff(u, yr, 2) == 0
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
    zz = xr + I*yr
    assert EQ(expand(2*zz + I*zz**2) - (u + I*v), 0)
P(id="F2-78", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 예제 유형 · 새 문제",
  q=r"$u(x,y)=2x(1-y)$ 의 조화켤레함수 $v$ ($v(0,0)=0$) 를 구하고, $f=u+iv$ 를 $z$ 의 식으로 나타내시오.",
  hint=r"$u_x=2-2y$, $u_y=-2x$. $v_y=u_x$, $v_x=-u_y$.",
  ans=r"$v=x^2-y^2+2y$, $\ f(z)=2z+iz^2$",
  sol=[r"$v=\int(2-2y)\,dy=2y-y^2+h(x)$",
       r"$v_x=h'(x)=-u_y=2x$ → $h=x^2$",
       r"$f=(2x-2xy)+i(x^2-y^2+2y)=2(x+iy)+i(x+iy)^2=2z+iz^2$"],
  check=_c)


# ───────── 17.6 지수함수와 로그함수 ─────────
def _c():
    val = exp(I*log(1 + I))
    assert EQ(val, exp(-pi/4)*(cos(log(2)/2) + I*sin(log(2)/2)))
P(id="F2-79", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 예제 유형 · 새 문제",
  q=r"복소 거듭제곱 $(1+i)^i$ 의 주값을 구하시오.",
  hint=r"$z^\alpha=e^{\alpha\operatorname{Ln}z}$ (주값). $\operatorname{Ln}(1+i)=\frac12\ln2+\frac\pi4i$.",
  ans=r"$e^{-\pi/4}\left[\cos\left(\dfrac{\ln2}{2}\right)+i\sin\left(\dfrac{\ln2}{2}\right)\right]$",
  sol=[r"$i\operatorname{Ln}(1+i)=i\left(\frac12\ln2+\frac\pi4i\right)=-\frac\pi4+\frac{\ln2}{2}i$",
       r"$(1+i)^i=e^{-\pi/4}e^{i\frac{\ln2}{2}}=e^{-\pi/4}\left[\cos\frac{\ln2}2+i\sin\frac{\ln2}2\right]$"],
  check=_c)


def _c():
    for kk in (-1, 0, 1):
        zz = 4 + I*(-pi/2 + 2*kk*pi)
        assert EQ(exp(zz - 1), -I*exp(3))
P(id="F2-80", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 연습문제 유형 · 새 문제",
  q=r"$e^{z-1}=-ie^3$ 을 만족하는 복소수 $z$ 를 모두 구하시오.",
  hint=r"$z-1=\ln(-ie^3)=\ln|{-ie^3}|+i(\operatorname{Arg}(-ie^3)+2n\pi)$.",
  ans=r"$z=4+i\left(-\dfrac\pi2+2n\pi\right)\ (n\in\mathbb Z)$",
  sol=[r"$|-ie^3|=e^3$, $\operatorname{Arg}(-ie^3)=-\frac\pi2$",
       r"$z-1=3+i\left(-\frac\pi2+2n\pi\right)$ → $z=4+i\left(-\frac\pi2+2n\pi\right)$"],
  check=_c)


# ───────── 17.7 삼각함수와 쌍곡선함수 ─────────
def _c():
    for kk in (0, 1):
        for sg in (1, -1):
            zz = pi/2 + 2*kk*pi + sg*I*log(3 + 2*sqrt(2))
            assert EQ(sin(zz), 3)
P(id="F2-81", ch=17, sec="17.7", type="17-trans",
  src=r"Zill 17.7 예제 유형 · 숫자 바꾼 문제",
  q=r"방정식 $\sin z=3$ 을 만족하는 복소수 $z$ 를 모두 구하시오.",
  hint=r"$\sin z=\frac{e^{iz}-e^{-iz}}{2i}=3$ 에서 $w=e^{iz}$ 로 두면 $w^2-6iw-1=0$ 이에요.",
  ans=r"$z=\dfrac\pi2+2n\pi\pm i\ln(3+2\sqrt2)\ (n\in\mathbb Z)$",
  sol=[r"$w=e^{iz}$: $w-\frac1w=6i$ → $w^2-6iw-1=0$ → $w=\frac{6i\pm\sqrt{-32}}{2}=(3\pm2\sqrt2)i$",
       r"$iz=\ln(3\pm2\sqrt2)+i\left(\frac\pi2+2n\pi\right)$ → $z=\frac\pi2+2n\pi-i\ln(3\pm2\sqrt2)$",
       r"$(3-2\sqrt2)(3+2\sqrt2)=1$ 이라 $\ln(3-2\sqrt2)=-\ln(3+2\sqrt2)$ → $z=\frac\pi2+2n\pi\pm i\ln(3+2\sqrt2)$ (실수해는 없어요)"],
  check=_c)
