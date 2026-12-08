"""기말 3단계 · 응용 추가분 — Ch.17 복소함수: F3-64 ~ F3-81"""
from lib import *  # noqa: F401,F403

th = symbols('theta', real=True)


# ───────── 17.1 복소수 ─────────
def _c():
    roots = [0, 1, -R(1, 2) + sqrt(3)*I/2, -R(1, 2) - sqrt(3)*I/2]
    for w in roots:
        assert EQ(expand(w**2), sympify(w).conjugate())
    sol = solve([xr**2 - yr**2 - xr, 2*xr*yr + yr], [xr, yr])
    assert len(sol) == 4
P(id="F3-64", ch=17, sec="17.1", type="17-roots",
  src=r"Zill 17.1 연습문제 유형 · 새 문제",
  q=r"방정식 $z^2=\bar z$ 를 만족하는 복소수 $z$ 를 모두 구하시오.",
  hint=r"양변의 크기를 비교하면 $|z|^2=|z|$ → $|z|=0$ 또는 $1$. $|z|=1$ 이면 $\bar z=\frac1z$ 이에요.",
  ans=r"$z=0,\ \ 1,\ \ -\dfrac12\pm\dfrac{\sqrt3}{2}i$",
  sol=[r"$|z|^2=|\bar z|=|z|$ → $|z|=0$ 또는 $|z|=1$",
       r"$|z|=1$ 이면 $\bar z=\frac1z$ → $z^2=\frac1z$ → $z^3=1$ → $z=1,\ -\frac12\pm\frac{\sqrt3}2i$",
       r"$z=0$ 도 해이므로 모두 네 개"],
  check=_c)


def _c():
    a, b, c, d = symbols('a b c d', real=True)
    z1, z2 = a + I*b, c + I*d
    lhs = expand((z1 + z2)*(z1 + z2).conjugate() + (z1 - z2)*(z1 - z2).conjugate())
    assert EQ(lhs, 2*(a**2 + b**2 + c**2 + d**2))
    assert abs((3 + I) + (1 - 2*I))**2 + abs((3 + I) - (1 - 2*I))**2 == 30
P(id="F3-65", ch=17, sec="17.1", type="17-roots",
  src=r"Zill 17.1 연습문제 유형 · 새 문제",
  q=r"$|z_1+z_2|^2+|z_1-z_2|^2=2\left(|z_1|^2+|z_2|^2\right)$ 임을 $|z|^2=z\bar z$ 를 이용해 보이고, $z_1=3+i$, $z_2=1-2i$ 로 확인하시오.",
  hint=r"$|z_1\pm z_2|^2=(z_1\pm z_2)(\bar z_1\pm\bar z_2)$ 를 전개하면 교차항이 서로 지워져요.",
  ans=r"양변 모두 $2(|z_1|^2+|z_2|^2)$; 예: $|4-i|^2+|2+3i|^2=17+13=30=2(10+5)$",
  sol=[r"$|z_1+z_2|^2=|z_1|^2+z_1\bar z_2+\bar z_1z_2+|z_2|^2$",
       r"$|z_1-z_2|^2=|z_1|^2-z_1\bar z_2-\bar z_1z_2+|z_2|^2$",
       r"더하면 교차항이 지워져 $2|z_1|^2+2|z_2|^2$ (평행사변형 법칙). 예: $17+13=30=2(10+5)$"],
  check=_c)


# ───────── 17.2 거듭제곱과 제곱근 ─────────
def _c():
    for w in (1 + I, 1 - I, -1 + I, -1 - I):
        assert expand(w**4) == -4
    assert expand((z**2 - 2*z + 2)*(z**2 + 2*z + 2)) == z**4 + 4
P(id="F3-66", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 연습문제 유형 · 새 문제",
  q=r"방정식 $z^4+4=0$ 의 근을 모두 직교형식으로 구하고, 이를 이용해 $z^4+4$ 를 실수 계수 이차식 두 개의 곱으로 인수분해하시오.",
  hint=r"$-4=4(\cos\pi+i\sin\pi)$, 크기 $4^{1/4}=\sqrt2$. 켤레근끼리 묶으면 실수 계수 이차식이 돼요.",
  ans=r"$z=1\pm i,\ -1\pm i$; $\ z^4+4=(z^2-2z+2)(z^2+2z+2)$",
  sol=[r"$w_k=\sqrt2\left[\cos\frac{\pi+2k\pi}{4}+i\sin\frac{\pi+2k\pi}{4}\right]$ → $1+i,\ -1+i,\ -1-i,\ 1-i$",
       r"$(z-(1+i))(z-(1-i))=z^2-2z+2$, $\ (z-(-1+i))(z-(-1-i))=z^2+2z+2$",
       r"$z^4+4=(z^2-2z+2)(z^2+2z+2)$"],
  check=_c)


def _c():
    assert EQ(expand((1 + I)**20)/expand((1 - I)**10), -32*I)
P(id="F3-67", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 연습문제 유형 · 새 문제",
  q=r"$\dfrac{(1+i)^{20}}{(1-i)^{10}}$ 을 극형식을 이용해 계산하시오.",
  hint=r"$1+i=\sqrt2e^{i\pi/4}$, $1-i=\sqrt2e^{-i\pi/4}$. 크기와 편각을 따로 계산해요.",
  ans=r"$-32i$",
  sol=[r"$(1+i)^{20}=(\sqrt2)^{20}e^{5\pi i}=-1024$",
       r"$(1-i)^{10}=(\sqrt2)^{10}e^{-5\pi i/2}=32\cdot(-i)=-32i$",
       r"$\frac{-1024}{-32i}=\frac{32}{i}=-32i$"],
  check=_c)


def _c():
    w = expand((cos(th) + I*sin(th))**3)
    assert EQ(simplify(re(w) - (4*cos(th)**3 - 3*cos(th))), 0)
    assert EQ(simplify(im(w) - (3*sin(th) - 4*sin(th)**3)), 0)
P(id="F3-68", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 연습문제 유형 · 새 문제",
  q=r"드 무아브르 정리 $(\cos\theta+i\sin\theta)^3=\cos3\theta+i\sin3\theta$ 의 좌변을 전개해 $\cos3\theta$ 를 $\cos\theta$ 만의 식으로, $\sin3\theta$ 를 $\sin\theta$ 만의 식으로 나타내시오.",
  hint=r"$(c+is)^3=c^3+3ic^2s-3cs^2-is^3$ 의 실수부·허수부를 비교하고 $s^2=1-c^2$ 을 써요.",
  ans=r"$\cos3\theta=4\cos^3\theta-3\cos\theta$, $\ \sin3\theta=3\sin\theta-4\sin^3\theta$",
  sol=[r"실수부: $\cos3\theta=\cos^3\theta-3\cos\theta\sin^2\theta=\cos^3\theta-3\cos\theta(1-\cos^2\theta)=4\cos^3\theta-3\cos\theta$",
       r"허수부: $\sin3\theta=3\cos^2\theta\sin\theta-\sin^3\theta=3(1-\sin^2\theta)\sin\theta-\sin^3\theta=3\sin\theta-4\sin^3\theta$"],
  check=_c)


# ───────── 17.3 복소평면의 집합 ─────────
P(id="F3-69", ch=17, sec="17.3", type="17-roots",
  src=r"Zill 17.3 개념 · 새 문제",
  q=r"다음 집합이 영역(domain, 열린 연결집합)인지 각각 판별하시오.<br>(a) $|z-1|>1$  (b) $\operatorname{Re}z\ne0$  (c) $1\le|z|<2$",
  hint=r"영역은 ① 열린집합(경계점을 하나도 포함하지 않음)이고 ② 연결(집합 안의 두 점을 집합 안의 꺾은선으로 이을 수 있음)이어야 해요.",
  ans=r"(a) 영역 $\quad$ (b) 영역 아님 (연결이 아님) $\quad$ (c) 영역 아님 (열린집합이 아님)",
  sol=[r"(a) 원판 $|z-1|\le1$ 의 바깥: 열려 있고 한 덩어리 → 영역",
       r"(b) 허수축을 뺀 두 반평면: 열려 있지만 왼쪽과 오른쪽을 집합 안에서 이을 수 없어요 → 영역 아님",
       r"(c) 경계 $|z|=1$ 을 포함 → 열린집합이 아님 → 영역 아님"],
  check=SKIP("집합의 열림·연결성을 판별하는 문제라 기호 계산으로 확인할 것이 없어요"))


# ───────── 17.4 복소함수 ─────────
def _c():
    u, v = xr**2, xr*yr                  # z·Re z = x^2 + ixy
    assert expand((xr + I*yr)*xr) == u + I*v
    sol = solve([diff(u, xr) - diff(v, yr), diff(u, yr) + diff(v, xr)], [xr, yr])
    assert sol == {xr: 0, yr: 0}
P(id="F3-70", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 연습문제 유형 · 새 문제",
  q=r"$f(z)=z\operatorname{Re}(z)$ 가 미분가능한 점을 모두 구하고, 그 점에서 $f'$ 의 값을 구하시오.",
  hint=r"$f=x(x+iy)=x^2+ixy$ 로 쓰고 C-R 방정식 두 개를 모두 만족하는 점을 찾아요.",
  ans=r"$z=0$ 에서만 미분가능, $f'(0)=0$ (해석적인 점은 없음)",
  sol=[r"$u=x^2$, $v=xy$ → $u_x=2x$, $v_y=x$ → $x=0$",
       r"$u_y=0$, $-v_x=-y$ → $y=0$",
       r"원점에서만 C-R 성립(편도함수 연속) → $f'(0)=u_x+iv_x=0$"],
  check=_c)


def _c():
    u, v = 4 - yr**2, 4*yr               # x = 2 일 때 w = (2+iy)^2
    assert expand((2 + I*yr)**2) == u + I*v
    assert EQ(u - (4 - v**2/16), 0)
P(id="F3-71", ch=17, sec="17.4", type="17-cr",
  src=r"Zill 17.4 예제 (사상) 유형 · 숫자 바꾼 문제",
  q=r"사상 $w=z^2$ 에 의해 $z$ 평면의 직선 $\operatorname{Re}z=2$ 가 $w$ 평면($w=u+iv$)에서 어떤 곡선으로 옮겨지는지 구하시오.",
  hint=r"$z=2+iy$ 를 넣어 $u,\ v$ 를 $y$ 로 나타낸 뒤 $y$ 를 소거해요.",
  ans=r"포물선 $u=4-\dfrac{v^2}{16}$",
  sol=[r"$w=(2+iy)^2=4-y^2+4iy$ → $u=4-y^2$, $v=4y$",
       r"$y=\frac v4$ 를 넣으면 $u=4-\frac{v^2}{16}$: 꼭짓점 $(4,0)$, 왼쪽으로 열린 포물선"],
  check=_c)


# ───────── 17.5 코시-리만 방정식 ─────────
def _c():
    u, v = xr**3 + 3*xr*yr**2 - 3*xr, yr**3 + 3*xr**2*yr - 3*yr
    assert EQ(diff(u, xr) - diff(v, yr), 0)
    assert EQ(diff(u, yr) + diff(v, xr), 12*xr*yr)
P(id="F3-72", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5 연습문제 유형 · 새 문제",
  q=r"$f(z)=(x^3+3xy^2-3x)+i(y^3+3x^2y-3y)$ 가 미분가능한 점의 집합을 구하고, 해석적인 점이 있는지 말하시오.",
  hint=r"$u_x=v_y$ 는 항상 성립해요. $u_y=-v_x$ 가 주는 조건을 봐요.",
  ans=r"좌표축 위($x=0$ 또는 $y=0$)에서만 미분가능, 해석적인 점은 없음",
  sol=[r"$u_x=3x^2+3y^2-3=v_y$ → 항상 성립",
       r"$u_y=6xy$, $v_x=6xy$ → $u_y=-v_x$ 이려면 $12xy=0$, 곧 $x=0$ 또는 $y=0$",
       r"두 축 위에서만 미분가능. 축 위의 어떤 점도 그 근방 전체에서 미분가능하지는 않으므로 해석적인 점은 없어요."],
  check=_c)


def _c():
    u, v = cos(xr)*cosh(yr), -sin(xr)*sinh(yr)
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0)
    fp = diff(u, xr) + I*diff(v, xr)
    assert EQ(simplify(expand(-sin(xr + I*yr), trig=True) - fp), 0)
P(id="F3-73", ch=17, sec="17.5", type="17-cr",
  src=r"Zill 17.5·17.7 연습문제 유형 · 새 문제",
  q=r"$\cos z=\cos x\cosh y-i\sin x\sinh y$ 가 모든 점에서 코시-리만 방정식을 만족함을 보이고, $f'(z)=u_x+iv_x$ 로부터 $\dfrac{d}{dz}\cos z=-\sin z$ 임을 확인하시오.",
  hint=r"$\sin z=\sin x\cosh y+i\cos x\sinh y$ 와 비교해요. $(\cosh y)'=\sinh y$, $(\sinh y)'=\cosh y$.",
  ans=r"$u_x=v_y=-\sin x\cosh y$, $\ u_y=-v_x=\cos x\sinh y$; $\ f'(z)=-\sin x\cosh y-i\cos x\sinh y=-\sin z$",
  sol=[r"$u=\cos x\cosh y$, $v=-\sin x\sinh y$",
       r"$u_x=-\sin x\cosh y=v_y$, $\ u_y=\cos x\sinh y=-v_x$ → 전해석함수",
       r"$f'(z)=u_x+iv_x=-(\sin x\cosh y+i\cos x\sinh y)=-\sin z$"],
  check=_c)


def _c():
    u, v = xr, -yr
    assert diff(u, xr, 2) + diff(u, yr, 2) == 0 and diff(v, xr, 2) + diff(v, yr, 2) == 0
    assert diff(u, xr) != diff(v, yr)
P(id="F3-74", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 개념 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$u(x,y)$ 와 $v(x,y)$ 가 모두 조화함수이면 $f=u+iv$ 는 해석함수이다.",
  hint=r"역은 참이에요(해석함수의 실수부·허수부는 조화함수). $u=x$, $v=-y$ 를 넣어 봐요.",
  ans=r"거짓 (F)",
  sol=[r"반례: $u=x$, $v=-y$ 는 둘 다 조화함수지만 $f=x-iy=\bar z$ 는 어디서도 미분가능하지 않아요 ($u_x=1\ne v_y=-1$).",
       r"$v$ 가 $u$ 의 <b>조화켤레</b>(C-R 방정식을 만족)여야 $u+iv$ 가 해석적이에요."],
  check=_c)


def _c():
    r2 = xr**2 + yr**2
    u, v = yr/r2, xr/r2
    assert EQ(simplify(diff(u, xr, 2) + diff(u, yr, 2)), 0)
    assert EQ(simplify(diff(u, xr) - diff(v, yr)), 0) and EQ(simplify(diff(u, yr) + diff(v, xr)), 0)
    assert EQ(simplify(I/(xr + I*yr) - (u + I*v)), 0)
P(id="F3-75", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 연습문제 유형 · 새 문제",
  q=r"$u(x,y)=\dfrac{y}{x^2+y^2}$ 가 원점을 뺀 영역에서 조화함수임을 보이고, $u$ 를 실수부로 하는 해석함수 $f(z)$ 와 조화켤레함수 $v$ 를 구하시오.",
  hint=r"$\frac1z=\frac{x-iy}{x^2+y^2}$ 예요. 여기에 어떤 상수를 곱하면 실수부가 $\frac{y}{x^2+y^2}$ 가 될까요?",
  ans=r"$f(z)=\dfrac iz$, $\ v=\dfrac{x}{x^2+y^2}$ (상수 차이 제외)",
  sol=[r"$\frac iz=\frac{i(x-iy)}{x^2+y^2}=\frac{y}{x^2+y^2}+i\frac{x}{x^2+y^2}$",
       r"$\frac iz$ 는 $z\ne0$ 에서 해석적 → 실수부 $u$ 는 조화함수, 허수부 $v=\frac{x}{x^2+y^2}$ 가 조화켤레",
       r"(직접 확인: $u_{xx}=\frac{2y(3x^2-y^2)}{(x^2+y^2)^3}=-u_{yy}$)"],
  check=_c)


def _c():
    u, v = cos(xr)*cosh(yr), -sin(xr)*sinh(yr)
    assert EQ(diff(u, xr, 2) + diff(u, yr, 2), 0)
    assert EQ(diff(u, xr) - diff(v, yr), 0) and EQ(diff(u, yr) + diff(v, xr), 0) and v.subs({xr: 0, yr: 0}) == 0
P(id="F3-76", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 연습문제 유형 · 새 문제",
  q=r"$u(x,y)=\cos x\cosh y$ 가 조화함수임을 보이고, $v(0,0)=0$ 인 조화켤레함수 $v$ 와 $f=u+iv$ 를 $z$ 의 식으로 구하시오.",
  hint=r"$v_y=u_x=-\sin x\cosh y$ 를 $y$ 로 적분하고 $v_x=-u_y$ 로 확인해요.",
  ans=r"$v=-\sin x\sinh y$, $\ f(z)=\cos z$",
  sol=[r"$u_{xx}=-\cos x\cosh y$, $u_{yy}=\cos x\cosh y$ → 합 $0$",
       r"$v=\int(-\sin x\cosh y)\,dy=-\sin x\sinh y+h(x)$",
       r"$v_x=-\cos x\sinh y+h'(x)=-u_y=-\cos x\sinh y$ → $h'=0$, $v(0,0)=0$ → $h=0$",
       r"$f=\cos x\cosh y-i\sin x\sinh y=\cos z$"],
  check=_c)


def _c():
    b = symbols('b', real=True)
    u = xr**4 + b*xr**2*yr**2 + yr**4
    lap = expand(diff(u, xr, 2) + diff(u, yr, 2))
    assert solve([lap.coeff(xr, 2), lap.coeff(yr, 2)], b) == {b: -6}
    u6, v = u.subs(b, -6), 4*xr**3*yr - 4*xr*yr**3
    assert EQ(diff(u6, xr) - diff(v, yr), 0) and EQ(diff(u6, yr) + diff(v, xr), 0)
    assert EQ(expand((xr + I*yr)**4) - (u6 + I*v), 0)
P(id="F3-77", ch=17, sec="17.5", type="17-harmonic",
  src=r"Zill 17.5 연습문제 유형 · 새 문제",
  q=r"$u(x,y)=x^4+bx^2y^2+y^4$ 이 조화함수가 되도록 실수 $b$ 를 정하고, 그때 $v(0,0)=0$ 인 조화켤레함수 $v$ 와 $f=u+iv$ 를 $z$ 의 식으로 구하시오.",
  hint=r"$u_{xx}+u_{yy}=(12+2b)(x^2+y^2)$ 이 항상 $0$ 이어야 해요.",
  ans=r"$b=-6$, $\ v=4x^3y-4xy^3$, $\ f(z)=z^4$",
  sol=[r"$u_{xx}+u_{yy}=12x^2+2by^2+2bx^2+12y^2=(12+2b)(x^2+y^2)=0$ → $b=-6$",
       r"$v_y=u_x=4x^3-12xy^2$ → $v=4x^3y-4xy^3+h(x)$",
       r"$v_x=12x^2y-4y^3+h'=-u_y=12x^2y-4y^3$ → $h=0$",
       r"$f=(x^4-6x^2y^2+y^4)+i(4x^3y-4xy^3)=(x+iy)^4=z^4$"],
  check=_c)


# ───────── 17.6 지수함수와 로그함수 ─────────
def _c():
    w = -1 + I
    assert expand(w**2) == -2*I
    assert EQ(log(-2*I), log(2) - I*pi/2)
    assert EQ(2*log(w), log(2) + 3*I*pi/2)
    assert EQ(2*log(w) - log(expand(w**2)), 2*pi*I)
P(id="F3-78", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 연습문제 유형 · 새 문제",
  q=r"$z=-1+i$ 에 대하여 $\operatorname{Ln}(z^2)$ 과 $2\operatorname{Ln}z$ 를 각각 구하고, 두 값이 같은지 비교하시오.",
  hint=r"$z^2=-2i$. 주편각은 $(-\pi,\pi]$ 안으로 맞춰야 해요.",
  ans=r"$\operatorname{Ln}(z^2)=\ln2-\dfrac\pi2i$, $\ 2\operatorname{Ln}z=\ln2+\dfrac{3\pi}{2}i$ — 서로 달라요 ($2\pi i$ 차이)",
  sol=[r"$z^2=(-1+i)^2=-2i$ → $\operatorname{Ln}(-2i)=\ln2-\frac\pi2i$",
       r"$\operatorname{Ln}z=\ln\sqrt2+\frac{3\pi}4i$ → $2\operatorname{Ln}z=\ln2+\frac{3\pi}{2}i$",
       r"$2\operatorname{Arg}z=\frac{3\pi}2$ 가 $(-\pi,\pi]$ 를 벗어나 $2\pi$ 만큼 차이가 나요. $\operatorname{Ln}(z^n)=n\operatorname{Ln}z$ 는 일반적으로 성립하지 않아요."],
  check=_c)


def _c():
    val = exp(2*I*log(1 - I))
    assert EQ(val, exp(pi/2)*(cos(log(2)) + I*sin(log(2))))
P(id="F3-79", ch=17, sec="17.6", type="17-trans",
  src=r"Zill 17.6 연습문제 유형 · 새 문제",
  q=r"복소 거듭제곱 $(1-i)^{2i}$ 의 주값을 구하시오.",
  hint=r"$z^\alpha=e^{\alpha\operatorname{Ln}z}$. $\operatorname{Ln}(1-i)=\frac12\ln2-\frac\pi4i$.",
  ans=r"$e^{\pi/2}\left[\cos(\ln2)+i\sin(\ln2)\right]$",
  sol=[r"$2i\operatorname{Ln}(1-i)=2i\left(\frac12\ln2-\frac\pi4i\right)=\frac\pi2+i\ln2$",
       r"$(1-i)^{2i}=e^{\pi/2}e^{i\ln2}=e^{\pi/2}[\cos(\ln2)+i\sin(\ln2)]$"],
  check=_c)


# ───────── 17.7 삼각함수와 쌍곡선함수 ─────────
def _c():
    for kk in (-1, 0, 1):
        for sg in (1, -1):
            assert EQ(cosh(I*(sg*pi/3 + 2*kk*pi)), R(1, 2))
    assert set(solve(z**2 - z + 1, z)) == {R(1, 2) + sqrt(3)*I/2, R(1, 2) - sqrt(3)*I/2}
P(id="F3-80", ch=17, sec="17.7", type="17-trans",
  src=r"Zill 17.7 연습문제 유형 · 새 문제",
  q=r"방정식 $\cosh z=\dfrac12$ 을 만족하는 복소수 $z$ 를 모두 구하시오.",
  hint=r"$\cosh z=\frac{e^z+e^{-z}}{2}$. $w=e^z$ 로 두면 $w^2-w+1=0$ 이에요.",
  ans=r"$z=i\left(\pm\dfrac\pi3+2n\pi\right)\ (n\in\mathbb Z)$",
  sol=[r"$e^z+e^{-z}=1$ → $w^2-w+1=0$ → $w=\frac{1\pm\sqrt3i}{2}=e^{\pm i\pi/3}$",
       r"$|w|=1$ 이므로 $z=\ln w=i\left(\pm\frac\pi3+2n\pi\right)$",
       r"실수 범위에서는 $\cosh x\ge1$ 이라 해가 없지만, 순허수 해가 있어요 ($\cosh(iy)=\cos y$)."],
  check=_c)


def _c():
    s = expand(sin(xr + I*yr), trig=True)
    mod2 = simplify(re(s)**2 + im(s)**2 - (sin(xr)**2 + sinh(yr)**2))
    assert EQ(mod2, 0)
P(id="F3-81", ch=17, sec="17.7", type="17-trans",
  src=r"Zill 17.7 연습문제 유형 · 새 문제",
  q=r"$\sin z=\sin x\cosh y+i\cos x\sinh y$ 로부터 $|\sin z|^2=\sin^2x+\sinh^2y$ 임을 보이고, 이를 이용해 $\sin z=0$ 의 해를 모두 구하시오.",
  hint=r"$\cosh^2y=1+\sinh^2y$, $\cos^2x=1-\sin^2x$ 를 써서 정리해요. 실수의 제곱 두 개의 합이 $0$ 이려면?",
  ans=r"$|\sin z|^2=\sin^2x+\sinh^2y$; $\ \sin z=0\iff z=n\pi\ (n\in\mathbb Z)$ — 영점은 실수뿐",
  sol=[r"$|\sin z|^2=\sin^2x\cosh^2y+\cos^2x\sinh^2y=\sin^2x(1+\sinh^2y)+(1-\sin^2x)\sinh^2y=\sin^2x+\sinh^2y$",
       r"$\sin z=0$ ⇔ $\sin x=0$ 이고 $\sinh y=0$ ⇔ $x=n\pi$, $y=0$",
       r"따라서 $z=n\pi$. 또 $y\to\infty$ 이면 $|\sin z|\to\infty$ 라 복소 사인은 유계가 아니에요."],
  check=_c)
