"""기말 4단계 · 심화 추가분 — Ch.17 복소함수: F4-64 ~ F4-81"""
from lib import *  # noqa: F401,F403

r_, th = symbols('r theta', positive=True)


# ───────── 17.1–17.2 복소수 · 거듭제곱근 ─────────
def _c():
    assert set(solve(z**2 - (2 + I)*z + (1 + I), z)) == {1, 1 + I}
    assert expand((2 + I)**2 - 4*(1 + I)) == -1
P(id="F4-64", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 연습문제 유형 · 새 문제",
  q=r"복소수 계수 이차방정식 $z^2-(2+i)z+(1+i)=0$ 의 해를 구하시오.",
  hint=r"근의 공식은 복소수 계수에서도 성립해요. 판별식 $(2+i)^2-4(1+i)$ 을 계산하고 그 제곱근을 구해요.",
  ans=r"$z=1,\ \ 1+i$",
  sol=[r"판별식: $(2+i)^2-4(1+i)=3+4i-4-4i=-1$ → 제곱근 $\pm i$",
       r"$z=\frac{(2+i)\pm i}{2}$ → $z=1+i$ 또는 $z=1$",
       r"(확인: 두 근의 합 $2+i$, 곱 $1+i$)"],
  check=_c)


def _c():
    for w0 in (sqrt(3) + I, -1 + sqrt(3)*I, -sqrt(3) - I, 1 - sqrt(3)*I):
        assert EQ(expand(w0**4), -8 + 8*sqrt(3)*I)
P(id="F4-65", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 연습문제 유형 · 새 문제",
  q=r"방정식 $z^4=-8+8\sqrt3\,i$ 의 해를 모두 직교형식으로 구하시오.",
  hint=r"$|-8+8\sqrt3i|=16$, 편각 $\frac{2\pi}{3}$. $w_k=2\left[\cos\left(\frac\pi6+\frac{k\pi}{2}\right)+i\sin\left(\frac\pi6+\frac{k\pi}{2}\right)\right]$.",
  ans=r"$\sqrt3+i,\ \ -1+\sqrt3\,i,\ \ -\sqrt3-i,\ \ 1-\sqrt3\,i$",
  sol=[r"$-8+8\sqrt3i=16\left(\cos\frac{2\pi}3+i\sin\frac{2\pi}3\right)$ → 크기 $16^{1/4}=2$, 편각 $\frac{2\pi/3+2k\pi}{4}=\frac\pi6+\frac{k\pi}2$",
       r"$k=0$: $\sqrt3+i$, $\ k=1$: $-1+\sqrt3i$, $\ k=2$: $-\sqrt3-i$, $\ k=3$: $1-\sqrt3i$",
       r"네 근은 원 $|z|=2$ 위에 $90^\circ$ 간격으로 놓여요 (앞의 근에 $i$ 를 곱하면 다음 근)."],
  check=_c)


def _c():
    vals = {n0: expand((sqrt(3) + I)**n0) for n0 in range(1, 13)}
    good = [n0 for n0, v in vals.items() if im(v) == 0 and re(v) > 0]
    assert good == [12] and vals[12] == 4096 and vals[6] == -64
P(id="F4-66", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 연습문제 유형 · 새 문제",
  q=r"$(\sqrt3+i)^n$ 이 양의 실수가 되는 가장 작은 자연수 $n$ 과 그때의 값을 구하시오.",
  hint=r"$\sqrt3+i=2e^{i\pi/6}$ 이므로 편각 $\frac{n\pi}{6}$ 이 $2\pi$ 의 정수배가 되어야 해요. ($\pi$ 의 홀수배이면 음의 실수)",
  ans=r"$n=12$, 값 $2^{12}=4096$",
  sol=[r"$(\sqrt3+i)^n=2^n\left(\cos\frac{n\pi}{6}+i\sin\frac{n\pi}{6}\right)$",
       r"양의 실수 ⇔ $\frac{n\pi}{6}=2m\pi$ ⇔ $n=12m$ → 최소 $n=12$",
       r"$n=6$ 이면 $2^6(\cos\pi)=-64$ 로 음수. $n=12$ 에서 $2^{12}=4096$"],
  check=_c)


# ───────── 17.3–17.4 집합 · 사상 ─────────
def _c():
    lhs = (xr - 1)**2 + yr**2 - 4*((xr + 1)**2 + yr**2)
    circ = -3*((xr + R(5, 3))**2 + yr**2 - R(16, 9))
    assert EQ(expand(lhs - circ), 0)
P(id="F4-67", ch=17, sec="17.3", type="17-roots",
  src=r"Zill 17.3 연습문제 유형 · 새 문제",
  q=r"$|z-1|=2|z+1|$ 을 만족하는 점 $z$ 의 자취가 원임을 보이고, 중심과 반지름을 구하시오.",
  hint=r"$z=x+iy$ 를 넣고 양변을 제곱한 뒤 완전제곱으로 정리해요.",
  ans=r"중심 $-\dfrac53$, 반지름 $\dfrac43$ 인 원 $\left|z+\dfrac53\right|=\dfrac43$",
  sol=[r"$(x-1)^2+y^2=4\left[(x+1)^2+y^2\right]$ → $3x^2+3y^2+10x+3=0$",
       r"$x^2+\frac{10}3x+y^2=-1$ → $\left(x+\frac53\right)^2+y^2=\frac{25}{9}-1=\frac{16}{9}$",
       r"두 점까지의 거리의 비가 일정($\ne1$)한 점의 자취는 원이에요 (아폴로니우스의 원)."],
  check=_c)


def _c():
    u, v = 1/(1 + yr**2), -yr/(1 + yr**2)
    assert EQ(simplify(1/(1 + I*yr) - (u + I*v)), 0)
    assert EQ(simplify((u - R(1, 2))**2 + v**2 - R(1, 4)), 0)
P(id="F4-68", ch=17, sec="17.4", type="17-cr",
  src=r"Zill 17.4 연습문제 (사상) 유형 · 새 문제",
  q=r"사상 $w=\dfrac1z$ 에 의해 직선 $\operatorname{Re}z=1$ 이 $w$ 평면에서 어떤 곡선으로 옮겨지는지 구하시오.",
  hint=r"$z=1+iy$ 를 넣어 $u=\frac{1}{1+y^2}$, $v=\frac{-y}{1+y^2}$ 을 얻고 $u^2+v^2$ 을 계산해 봐요.",
  ans=r"원 $\left|w-\dfrac12\right|=\dfrac12$ (점 $w=0$ 제외)",
  sol=[r"$w=\frac{1}{1+iy}=\frac{1-iy}{1+y^2}$ → $u=\frac{1}{1+y^2}$, $v=-\frac{y}{1+y^2}$",
       r"$u^2+v^2=\frac{1}{1+y^2}=u$ → $\left(u-\frac12\right)^2+v^2=\frac14$",
       r"$y\to\pm\infty$ 일 때 $w\to0$ 이지만 $0$ 자체는 상이 아니에요. 원점을 지나지 않는 직선은 원점을 지나는 원으로 옮겨져요."],
  check=_c)


# ───────── 17.5 코시-리만 방정식 · 조화함수 ─────────
P(id="F4-69", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 연습문제 유형 (증명) · 새 문제",
  q=r"$f=u+iv$ 가 영역 $D$ 에서 해석적이고 $D$ 의 모든 점에서 실숫값만 가지면 $f$ 는 $D$ 에서 상수임을 코시-리만 방정식으로 보이시오.",
  hint=r"실숫값만 가진다는 것은 $v\equiv0$ 이라는 뜻이에요. C-R 방정식에 넣어 $u_x,\ u_y$ 를 구해요.",
  ans=r"$v\equiv0$ → $u_x=v_y=0$, $u_y=-v_x=0$ → $u$ 가 상수 → $f$ 는 상수",
  sol=[r"$f$ 가 실숫값 → $v(x,y)=0$ → $v_x=v_y=0$",
       r"C-R 방정식: $u_x=v_y=0$, $u_y=-v_x=0$",
       r"영역(연결집합) $D$ 에서 $\nabla u=\mathbf 0$ 이므로 $u$ 는 상수, 따라서 $f=u$ 는 상수. (같은 방법으로 $|f|$ 가 상수인 해석함수도 상수임을 보일 수 있어요.)"],
  check=SKIP("코시-리만 방정식으로 보이는 증명 문제라 기호 계산으로 확인할 것이 없어요"))


def _c():
    u, v = sqrt(r_)*cos(th/2), sqrt(r_)*sin(th/2)
    assert EQ(simplify(diff(u, r_) - diff(v, th)/r_), 0) and EQ(simplify(diff(v, r_) + diff(u, th)/r_), 0)
    fp = exp(-I*th)*(diff(u, r_) + I*diff(v, r_))
    for r0, t0 in ((2, R(1, 3)), (R(1, 2), 2)):
        assert EQ(fp.subs({r_: r0, th: t0}), (1/(2*sqrt(r_)*exp(I*th/2))).subs({r_: r0, th: t0}))
P(id="F4-70", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 연습문제 유형 (극형식 C-R) · 새 문제",
  q=r"$r>0,\ -\pi<\theta<\pi$ 에서 $f(z)=\sqrt r\cos\dfrac\theta2+i\sqrt r\sin\dfrac\theta2$ (주가지 $z^{1/2}$) 가 극좌표 코시-리만 방정식 $u_r=\frac1rv_\theta$, $v_r=-\frac1ru_\theta$ 를 만족함을 보이고, $f'(z)=e^{-i\theta}(u_r+iv_r)$ 를 $z$ 의 식으로 나타내시오.",
  hint=r"$u_r=\frac{1}{2\sqrt r}\cos\frac\theta2$, $v_\theta=\frac{\sqrt r}{2}\cos\frac\theta2$ 처럼 하나씩 계산해 비교해요.",
  ans=r"$f'(z)=\dfrac{1}{2\sqrt r\,e^{i\theta/2}}=\dfrac{1}{2z^{1/2}}$",
  sol=[r"$u_r=\frac{\cos(\theta/2)}{2\sqrt r}=\frac1rv_\theta$, $\ v_r=\frac{\sin(\theta/2)}{2\sqrt r}=-\frac1ru_\theta$ → 성립",
       r"$f'(z)=e^{-i\theta}\cdot\frac{\cos\frac\theta2+i\sin\frac\theta2}{2\sqrt r}=\frac{e^{-i\theta}e^{i\theta/2}}{2\sqrt r}=\frac{1}{2\sqrt re^{i\theta/2}}$",
       r"$=\frac{1}{2z^{1/2}}$: 실함수의 $(\sqrt x)'=\frac{1}{2\sqrt x}$ 와 같은 꼴이에요."],
  check=_c)


def _c():
    u, v = exp(xr**2 - yr**2)*cos(2*xr*yr), exp(xr**2 - yr**2)*sin(2*xr*yr)
    assert EQ(simplify(diff(u, xr, 2) + diff(u, yr, 2)), 0)
    assert EQ(simplify(diff(u, xr) - diff(v, yr)), 0) and EQ(simplify(diff(u, yr) + diff(v, xr)), 0)
    for x0, y0 in ((R(1, 2), R(1, 3)), (1, -2)):
        assert EQ(exp((x0 + I*y0)**2), (u + I*v).subs({xr: x0, yr: y0}))
P(id="F4-71", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 연습문제 유형 · 새 문제",
  q=r"$u(x,y)=e^{x^2-y^2}\cos(2xy)$ 가 조화함수임을 (직접 미분하지 않고) 설명하고, $v(0,0)=0$ 인 조화켤레함수 $v$ 와 $f=u+iv$ 를 $z$ 의 식으로 구하시오.",
  hint=r"$z^2=(x^2-y^2)+i(2xy)$ 이고 $e^{a+ib}=e^a(\cos b+i\sin b)$ 예요. $u$ 가 어떤 해석함수의 실수부인지 찾아요.",
  ans=r"$f(z)=e^{z^2}$, $\ v=e^{x^2-y^2}\sin(2xy)$",
  sol=[r"$e^{z^2}=e^{(x^2-y^2)+2ixy}=e^{x^2-y^2}[\cos2xy+i\sin2xy]$",
       r"$u=\operatorname{Re}e^{z^2}$ 이고 $e^{z^2}$ 은 전해석함수(해석함수의 합성) → 실수부 $u$ 는 조화함수",
       r"허수부 $v=e^{x^2-y^2}\sin2xy$ 가 조화켤레 ($v(0,0)=0$ 만족)"],
  check=_c)


def _c():
    r2 = xr**2 + yr**2
    u, v = xr + xr/r2, yr - yr/r2
    assert EQ(simplify(diff(u, xr, 2) + diff(u, yr, 2)), 0)
    assert EQ(simplify(diff(u, xr) - diff(v, yr)), 0) and EQ(simplify(diff(u, yr) + diff(v, xr)), 0)
    assert EQ(simplify((xr + I*yr) + 1/(xr + I*yr) - (u + I*v)), 0)
P(id="F4-72", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 연습문제 유형 · 새 문제",
  q=r"$u(x,y)=x+\dfrac{x}{x^2+y^2}$ 를 실수부로 하는 해석함수 $f(z)$ ($z\ne0$) 와 조화켤레함수 $v$ 를 구하고, 단위원 $|z|=1$ 위에서 $v$ 의 값을 구하시오.",
  hint=r"$\frac1z=\frac{x-iy}{x^2+y^2}$ 의 실수부가 $\frac{x}{x^2+y^2}$ 이에요.",
  ans=r"$f(z)=z+\dfrac1z$, $\ v=y-\dfrac{y}{x^2+y^2}$, 단위원 위에서 $v=0$",
  sol=[r"$z+\frac1z=\left(x+\frac{x}{x^2+y^2}\right)+i\left(y-\frac{y}{x^2+y^2}\right)$ → $u=\operatorname{Re}\left(z+\frac1z\right)$",
       r"$v=y-\frac{y}{x^2+y^2}=y\left(1-\frac{1}{x^2+y^2}\right)$",
       r"$x^2+y^2=1$ 이면 $v=0$: 단위원은 $v$ 의 등위선이에요 ($f$ 는 단위원을 실수축의 선분 $[-2,2]$ 로 보냄)."],
  check=_c)


def _c():
    u, v = sinh(xr)*cos(yr), cosh(xr)*sin(yr)
    assert EQ(diff(u, xr, 2) + diff(u, yr, 2), 0)
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0) and v.subs({xr: 0, yr: 0}) == 0
    for x0, y0 in ((R(1, 2), R(1, 3)), (1, 2)):
        assert EQ(sinh(x0 + I*y0), (u + I*v).subs({xr: x0, yr: y0}))
        assert EQ(cosh(x0 + I*y0), (diff(u, xr) + I*diff(v, xr)).subs({xr: x0, yr: y0}))
P(id="F4-73", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5·17.7 연습문제 유형 · 새 문제",
  q=r"$u(x,y)=\sinh x\cos y$ 가 조화함수임을 보이고, $v(0,0)=0$ 인 조화켤레함수 $v$, 해석함수 $f=u+iv$ 와 $f'(z)$ 를 $z$ 의 식으로 구하시오.",
  hint=r"$v_y=u_x=\cosh x\cos y$ 를 적분해요. $\sinh(x+iy)=\sinh x\cos y+i\cosh x\sin y$.",
  ans=r"$v=\cosh x\sin y$, $\ f(z)=\sinh z$, $\ f'(z)=\cosh z$",
  sol=[r"$u_{xx}=\sinh x\cos y$, $u_{yy}=-\sinh x\cos y$ → 합 $0$",
       r"$v=\int\cosh x\cos y\,dy=\cosh x\sin y+h(x)$, $\ v_x=\sinh x\sin y+h'=-u_y=\sinh x\sin y$ → $h=0$",
       r"$f=\sinh x\cos y+i\cosh x\sin y=\sinh z$, $\ f'(z)=u_x+iv_x=\cosh x\cos y+i\sinh x\sin y=\cosh z$"],
  check=_c)


def _c():
    u = r_**3*cos(3*th)
    assert EQ(simplify(diff(u, r_, 2) + diff(u, r_)/r_ + diff(u, th, 2)/r_**2), 0)
    v = r_**3*sin(3*th)
    assert EQ(simplify(diff(u, r_) - diff(v, th)/r_), 0) and EQ(simplify(diff(v, r_) + diff(u, th)/r_), 0)
P(id="F4-74", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 연습문제 유형 (극좌표) · 새 문제",
  q=r"극좌표 라플라스 방정식 $u_{rr}+\dfrac1ru_r+\dfrac{1}{r^2}u_{\theta\theta}=0$ 을 이용해 $u=r^3\cos3\theta$ 가 조화함수임을 보이고, 극좌표 C-R 방정식으로 조화켤레함수 $v$ 와 $f=u+iv$ 를 구하시오.",
  hint=r"$v_\theta=ru_r$, $v_r=-\frac1ru_\theta$. 결과를 $r^3e^{3i\theta}$ 로 묶어요.",
  ans=r"$v=r^3\sin3\theta$, $\ f(z)=r^3e^{3i\theta}=z^3$",
  sol=[r"$u_{rr}=6r\cos3\theta$, $\frac1ru_r=3r\cos3\theta$, $\frac1{r^2}u_{\theta\theta}=-9r\cos3\theta$ → 합 $0$",
       r"$v_\theta=ru_r=3r^3\cos3\theta$ → $v=r^3\sin3\theta+g(r)$, $\ v_r=3r^2\sin3\theta+g'=-\frac1ru_\theta=3r^2\sin3\theta$ → $g$ 상수($0$)",
       r"$f=r^3(\cos3\theta+i\sin3\theta)=(re^{i\theta})^3=z^3$"],
  check=_c)


# ───────── 17.6 지수함수와 로그함수 ─────────
def _c():
    for kk in (-1, 0, 1):
        assert EQ(exp(2*(2*kk*pi*I)) + exp(2*kk*pi*I) - 2, 0)
        zz = log(2) + (2*kk + 1)*pi*I
        assert EQ(exp(2*zz) + exp(zz) - 2, 0)
P(id="F4-75", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 연습문제 유형 · 새 문제",
  q=r"방정식 $e^{2z}+e^z-2=0$ 을 만족하는 복소수 $z$ 를 모두 구하시오.",
  hint=r"$w=e^z$ 로 두면 $w^2+w-2=(w-1)(w+2)=0$. 실수에서는 버렸던 $e^z=-2$ 도 복소수에서는 해가 있어요.",
  ans=r"$z=2n\pi i$ 또는 $z=\ln2+(2n+1)\pi i\ (n\in\mathbb Z)$",
  sol=[r"$(e^z-1)(e^z+2)=0$",
       r"$e^z=1$ → $z=2n\pi i$",
       r"$e^z=-2$ → $z=\ln2+i(\pi+2n\pi)=\ln2+(2n+1)\pi i$"],
  check=_c)


def _c():
    assert EQ(exp((1 + I)*log(I)), I*exp(-pi/2))
    for kk in (-1, 0, 2):
        assert EQ(exp(I*(2*kk*pi*I)), exp(-2*kk*pi))
P(id="F4-76", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 연습문제 유형 · 새 문제",
  q=r"(a) $i^{\,1+i}$ 의 주값과 (b) $1^{\,i}$ 의 모든 값을 구하시오.",
  hint=r"$z^\alpha=e^{\alpha\ln z}$. (a) $\operatorname{Ln}i=\frac\pi2i$. (b) $\ln1=2n\pi i$ 로 여러 값이에요.",
  ans=r"(a) $ie^{-\pi/2}$ $\quad$ (b) $e^{-2n\pi}\ (n\in\mathbb Z)$ — 주값은 $1$",
  sol=[r"(a) $(1+i)\cdot\frac\pi2i=\frac\pi2i-\frac\pi2$ → $e^{-\pi/2}e^{i\pi/2}=ie^{-\pi/2}$",
       r"(b) $1^i=e^{i\ln1}=e^{i\cdot2n\pi i}=e^{-2n\pi}$: $\dots,e^{2\pi},1,e^{-2\pi},\dots$ 처럼 무한히 많은 양의 실수",
       r"밑이 $1$ 이어도 복소 거듭제곱은 여러 값을 가질 수 있어요."],
  check=_c)


def _c():
    for y0 in (1, 2, R(-3, 2)):
        val = (I*y0)**2 + 1
        assert im(val) == 0 and val <= 0
    assert ((I*R(1, 2))**2 + 1) > 0
P(id="F4-77", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 연습문제 유형 · 새 문제",
  q=r"$f(z)=\operatorname{Ln}(z^2+1)$ 이 해석적이지 않은 점의 집합을 구하시오.",
  hint=r"$\operatorname{Ln}w$ 는 $w$ 가 $0$ 또는 음의 실수일 때(절단 $w\le0$) 해석적이지 않아요. $z^2+1\le0$ 인 실수가 되는 $z$ 를 찾아요.",
  ans=r"허수축 위의 두 반직선 $\{z=iy\mid y\ge1\ \text{또는}\ y\le-1\}$",
  sol=[r"$z^2+1=(x^2-y^2+1)+2ixy$ 가 실수이려면 $xy=0$",
       r"$y=0$ 이면 $x^2+1>0$ 이라 절단에 걸리지 않아요. $x=0$ 이면 $1-y^2\le0$ ⇔ $|y|\ge1$",
       r"따라서 $z=iy\ (|y|\ge1)$ 에서 해석적이지 않아요 (끝점 $\pm i$ 는 분기점)."],
  check=_c)


# ───────── 17.7–17.8 삼각·쌍곡선·역함수 ─────────
def _c():
    a = log(1 + sqrt(2))
    for kk in (-1, 0, 1):
        assert EQ(sin(2*kk*pi + I*a), I) and EQ(sin((2*kk + 1)*pi - I*a), I)
    assert set(solve(z**2 + 2*z - 1, z)) == {-1 + sqrt(2), -1 - sqrt(2)}
P(id="F4-78", ch=17, sec="17.7", type="17-trans",
  src=r"Zill 17.7 연습문제 유형 · 새 문제",
  q=r"방정식 $\sin z=i$ 를 만족하는 복소수 $z$ 를 모두 구하시오.",
  hint=r"$w=e^{iz}$: $\frac{w-w^{-1}}{2i}=i$ → $w^2+2w-1=0$ → $w=-1\pm\sqrt2$. 양수 근과 음수 근의 편각이 달라요.",
  ans=r"$z=2n\pi+i\ln(1+\sqrt2)$ 또는 $z=(2n+1)\pi-i\ln(1+\sqrt2)\ (n\in\mathbb Z)$",
  sol=[r"$w-\frac1w=2i\cdot i=-2$ → $w^2+2w-1=0$ → $w=-1\pm\sqrt2$",
       r"$w=\sqrt2-1>0$: $iz=\ln(\sqrt2-1)+2n\pi i$ → $z=2n\pi-i\ln(\sqrt2-1)=2n\pi+i\ln(1+\sqrt2)$",
       r"$w=-(1+\sqrt2)<0$: $iz=\ln(1+\sqrt2)+(2n+1)\pi i$ → $z=(2n+1)\pi-i\ln(1+\sqrt2)$"],
  check=_c)


def _c():
    w = symbols('w')
    eq = (w**2 - 1) - I*I*(w**2 + 1)        # (w^2-1)/(i(w^2+1)) = i  ⇔  w^2 - 1 = -(w^2+1)
    assert solve(eq, w) == [0]
P(id="F4-79", ch=17, sec="17.7", type="17-trans",
  src=r"Zill 17.7 연습문제 유형 · 새 문제",
  q=r"방정식 $\tan z=i$ 는 복소수 범위에서도 해가 없음을 보이시오.",
  hint=r"$w=e^{iz}$ 로 두면 $\tan z=\frac{\sin z}{\cos z}=\frac{w-w^{-1}}{i(w+w^{-1})}=\frac{w^2-1}{i(w^2+1)}$. $e^{iz}$ 가 가질 수 없는 값이 무엇인지 생각해요.",
  ans=r"$\tan z=i$ ⇔ $e^{2iz}=0$ 인데 지수함수는 $0$ 이 될 수 없으므로 해가 없어요.",
  sol=[r"$\frac{w^2-1}{i(w^2+1)}=i$ → $w^2-1=i^2(w^2+1)=-w^2-1$ → $2w^2=0$",
       r"$w^2=e^{2iz}=0$ 이어야 하는데 $e^\zeta\ne0$ (모든 $\zeta$) → 해 없음",
       r"(같은 이유로 $\tan z=-i$ 도 해가 없어요. $\tan z$ 는 $\pm i$ 를 뺀 모든 복소수 값을 가져요.)"],
  check=_c)


def _c():
    a = log(2 + sqrt(3))
    for kk in (-1, 0, 1):
        for sg in (1, -1):
            assert EQ(cosh(sg*a + (2*kk + 1)*pi*I), -2)
    assert set(solve(z**2 + 4*z + 1, z)) == {-2 + sqrt(3), -2 - sqrt(3)}
P(id="F4-80", ch=17, sec="17.7", type="17-trans",
  src=r"Zill 17.7 연습문제 유형 · 새 문제",
  q=r"방정식 $\cosh z=-2$ 를 만족하는 복소수 $z$ 를 모두 구하시오.",
  hint=r"$w=e^z$: $w+\frac1w=-4$ → $w^2+4w+1=0$ → $w=-2\pm\sqrt3$ (둘 다 음수). 음수의 로그는 편각 $\pi$.",
  ans=r"$z=\pm\ln(2+\sqrt3)+(2n+1)\pi i\ (n\in\mathbb Z)$",
  sol=[r"$w=-2\pm\sqrt3<0$ → $|w|=2\mp\sqrt3$, $\arg w=\pi+2n\pi$",
       r"$z=\ln(2\mp\sqrt3)+(2n+1)\pi i$",
       r"$\ln(2-\sqrt3)=-\ln(2+\sqrt3)$ 이므로 $z=\pm\ln(2+\sqrt3)+(2n+1)\pi i$"],
  check=_c)


def _c():
    a = log(3 + 2*sqrt(2))
    for kk in (-1, 0, 1):
        for sg in (1, -1):
            assert EQ(cos(2*kk*pi + sg*I*a), 3)
    assert EQ((3 + 2*sqrt(2))*(3 - 2*sqrt(2)), 1)
P(id="F4-81", ch=17, sec="17.8", type="17-trans",
  src=r"Zill 17.8 예제 유형 · 새 문제",
  q=r"공식 $\cos^{-1}z=-i\ln\left[z+i(1-z^2)^{1/2}\right]$ 를 이용해 $\cos w=3$ 을 만족하는 $w$ 를 모두 구하시오.",
  hint=r"$(1-9)^{1/2}=\pm2\sqrt2\,i$ 두 값을 모두 써요. $(3+2\sqrt2)(3-2\sqrt2)=1$ 이라 두 로그는 부호만 달라요.",
  ans=r"$w=2n\pi\pm i\ln(3+2\sqrt2)\ (n\in\mathbb Z)$",
  sol=[r"$(1-z^2)^{1/2}=(-8)^{1/2}=\pm2\sqrt2i$ → $z+i(\pm2\sqrt2i)=3\mp2\sqrt2$ (양의 실수)",
       r"$w=-i\ln(3\mp2\sqrt2)=-i\left[\ln(3\mp2\sqrt2)+2n\pi i\right]=2n\pi-i\ln(3\mp2\sqrt2)$",
       r"$\ln(3-2\sqrt2)=-\ln(3+2\sqrt2)$ → $w=2n\pi\pm i\ln(3+2\sqrt2)$"],
  check=_c)
