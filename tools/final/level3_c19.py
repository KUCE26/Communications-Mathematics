"""기말 3단계 · 응용 추가분 — Ch.19 급수와 유수: F3-100 ~ F3-120"""
from lib import *  # noqa: F401,F403

w = symbols('w')
m = symbols('m', positive=True)


# ───────── 19.1 수열과 급수 ─────────
def _c():
    ratio = (m + 1)**2/((2*m + 2)*(2*m + 1))
    assert limit(ratio, m, oo) == R(1, 4)
P(id="F3-100", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 연습문제 유형 · 새 문제",
  q=r"멱급수 $\displaystyle\sum_{k=0}^\infty\frac{(k!)^2}{(2k)!}z^k$ 의 수렴 반지름을 구하시오.",
  hint=r"비판정법: $\left|\frac{a_{k+1}}{a_k}\right|=\frac{(k+1)^2}{(2k+2)(2k+1)}$ 의 극한이 $\frac1R$.",
  ans=r"$R=4$",
  sol=[r"$\frac{a_{k+1}}{a_k}=\frac{((k+1)!)^2}{(2k+2)!}\cdot\frac{(2k)!}{(k!)^2}=\frac{(k+1)^2}{(2k+2)(2k+1)}$",
       r"$k\to\infty$ 일 때 $\frac14$ → $R=4$"],
  check=_c)


P(id="F3-101", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 개념 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>복소수열 $\{z_k\}$ 가 $z_k\to0$ 이면 급수 $\displaystyle\sum_{k=1}^\infty z_k$ 는 수렴한다.",
  hint=r"$z_k\to0$ 은 수렴의 필요조건일 뿐이에요. $z_k=\frac ik$ 를 생각해 봐요.",
  ans=r"거짓 (F)",
  sol=[r"반례: $z_k=\frac ik\to0$ 이지만 $\sum\frac ik=i\sum\frac1k$ 는 조화급수라 발산",
       r"옳은 명제는 대우: $z_k\not\to0$ 이면 $\sum z_k$ 는 발산 (일반항 판정법)"],
  check=SKIP("수렴의 필요조건·충분조건을 묻는 판별 문제라 기호 계산으로 확인할 것이 없어요"))


def _c():
    zz = I/2
    assert EQ(zz/(1 - zz)**2, (-8 + 6*I)/25)
    assert abs(mp.nsum(lambda kk: kk*(0.5j)**kk, [1, mp.inf]) - complex((-8 + 6*I)/25)) < 1e-12
P(id="F3-102", ch=19, sec="19.1", type="19-laurent",
  src=r"Zill 19.1 연습문제 유형 · 새 문제",
  q=r"$\displaystyle\sum_{k=1}^\infty kz^k=\frac{z}{(1-z)^2}\ (|z|<1)$ 임을 기하급수의 미분으로 보이고, $\displaystyle\sum_{k=1}^\infty k\left(\frac i2\right)^k$ 의 값을 구하시오.",
  hint=r"$\sum_{k=0}^\infty z^k=\frac{1}{1-z}$ 를 미분한 뒤 $z$ 를 곱해요. $\left(1-\frac i2\right)^2=\frac34-i$.",
  ans=r"$\dfrac{-8+6i}{25}$",
  sol=[r"미분: $\sum_{k=1}^\infty kz^{k-1}=\frac{1}{(1-z)^2}$ → $z$ 를 곱해 $\sum kz^k=\frac{z}{(1-z)^2}$",
       r"$z=\frac i2$: $\frac{i/2}{\frac34-i}=\frac{\frac i2\left(\frac34+i\right)}{\frac9{16}+1}=\frac{-\frac12+\frac38i}{\frac{25}{16}}=\frac{-8+6i}{25}$"],
  check=_c)


# ───────── 19.2 테일러 급수 ─────────
def _c():
    ser = series((z - 1)/(3 - z), z, 1, 5).removeO()
    pol = expand(ser.subs(z, w + 1))
    assert pol.coeff(w, 0) == 0 and all(pol.coeff(w, kk) == R(1, 2**kk) for kk in range(1, 5))
P(id="F3-103", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{z-1}{3-z}$ 을 $z_0=1$ 중심의 테일러 급수로 전개하고 수렴 반지름을 구하시오.",
  hint=r"$3-z=2-(z-1)$ 로 쓰고 $\frac{1}{2-(z-1)}=\frac12\cdot\frac{1}{1-\frac{z-1}{2}}$ 을 기하급수로 펼쳐요.",
  ans=r"$\sum_{k=0}^\infty\dfrac{(z-1)^{k+1}}{2^{k+1}}=\dfrac{z-1}{2}+\dfrac{(z-1)^2}{4}+\cdots$, 수렴 반지름 $2$",
  sol=[r"$\frac{1}{3-z}=\frac12\sum_{k=0}^\infty\left(\frac{z-1}{2}\right)^k$ ($|z-1|<2$)",
       r"$(z-1)$ 을 곱해 $\sum_{k=0}^\infty\frac{(z-1)^{k+1}}{2^{k+1}}$",
       r"수렴 반지름은 중심 $1$ 에서 특이점 $3$ 까지의 거리 $2$"],
  check=_c)


def _c():
    assert EQ(series(tan(z), z, 0, 6).removeO(), z + z**3/3 + 2*z**5/15)
P(id="F3-104", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 연습문제 유형 · 새 문제",
  q=r"$\tan z=\dfrac{\sin z}{\cos z}$ 의 매클로린 급수를 $z^5$ 항까지 구하고, 수렴 반지름을 쓰시오.",
  hint=r"$\tan z=c_1z+c_3z^3+c_5z^5+\cdots$ 로 두고 $\sin z=\tan z\cdot\cos z$ 의 계수를 비교해요. 수렴 반지름은 가장 가까운 특이점까지의 거리.",
  ans=r"$z+\dfrac{z^3}{3}+\dfrac{2z^5}{15}+\cdots$, 수렴 반지름 $\dfrac\pi2$",
  sol=[r"$(c_1z+c_3z^3+c_5z^5)\left(1-\frac{z^2}{2}+\frac{z^4}{24}\right)=z-\frac{z^3}{6}+\frac{z^5}{120}$",
       r"$z$: $c_1=1$.  $z^3$: $c_3-\frac12=-\frac16$ → $c_3=\frac13$.  $z^5$: $c_5-\frac{c_3}{2}+\frac{1}{24}=\frac{1}{120}$ → $c_5=\frac{2}{15}$",
       r"가장 가까운 특이점은 $\cos z=0$ 인 $z=\pm\frac\pi2$ → $R=\frac\pi2$"],
  check=_c)


def _c():
    assert EQ(series(atan(z), z, 0, 8).removeO(), z - z**3/3 + z**5/5 - z**7/7)
P(id="F3-105", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 연습문제 유형 · 새 문제",
  q=r"$\dfrac{1}{1+z^2}=\displaystyle\sum_{k=0}^\infty(-1)^kz^{2k}\ (|z|<1)$ 을 $0$ 부터 $z$ 까지 항별로 적분해 $\tan^{-1}z$ 의 매클로린 급수를 구하시오.",
  hint=r"멱급수는 수렴원 안에서 항별 적분이 돼요. $\frac{d}{dz}\tan^{-1}z=\frac{1}{1+z^2}$, $\tan^{-1}0=0$.",
  ans=r"$\tan^{-1}z=\sum_{k=0}^\infty\dfrac{(-1)^k}{2k+1}z^{2k+1}=z-\dfrac{z^3}{3}+\dfrac{z^5}{5}-\cdots\ \ (|z|<1)$",
  sol=[r"$\tan^{-1}z=\int_0^z\frac{d\zeta}{1+\zeta^2}=\sum_{k=0}^\infty(-1)^k\int_0^z\zeta^{2k}\,d\zeta$",
       r"$=\sum_{k=0}^\infty\frac{(-1)^k}{2k+1}z^{2k+1}$, 수렴 반지름은 그대로 $1$"],
  check=_c)


def _c():
    ser = series(1/(1 + z**2), z, 0, 9).removeO()
    assert [ser.coeff(z, kk) for kk in range(0, 9, 2)] == [1, -1, 1, -1, 1]
    assert abs(I) == 1
P(id="F3-106", ch=19, sec="19.2", type="19-laurent",
  src=r"Zill 19.2 개념 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>실함수 $\dfrac{1}{1+x^2}$ 은 모든 실수에서 매끄럽지만 매클로린 급수 $\sum(-1)^kx^{2k}$ 가 $|x|<1$ 에서만 수렴하는 것은, 복소함수 $\dfrac{1}{1+z^2}$ 의 특이점 $z=\pm i$ 가 원점에서 거리 $1$ 에 있기 때문이다.",
  hint=r"테일러 급수의 수렴 반지름은 중심에서 가장 가까운 (복소) 특이점까지의 거리예요.",
  ans=r"참 (T)",
  sol=[r"$\frac{1}{1+z^2}$ 의 특이점은 $z=\pm i$, 원점까지의 거리는 $|{\pm i}|=1$",
       r"테일러 정리에 따라 수렴원은 가장 가까운 특이점까지 뻗으므로 $R=1$. 실수축 위에서는 보이지 않는 특이점이 수렴 구간을 정해요."],
  check=_c)


# ───────── 19.3 로랑 급수 ─────────
def _c():
    z0 = mp.mpc(3, 1)
    val = mp.nsum(lambda kk: ((-1)**kk + 2**(kk + 1))/(3*z0**(kk + 1)), [0, mp.inf])
    assert abs(val - z0/((z0 + 1)*(z0 - 2))) < 1e-12
    assert EQ(apart(z/((z + 1)*(z - 2)), z) - (R(1, 3)/(z + 1) + R(2, 3)/(z - 2)), 0)
P(id="F3-107", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{z}{(z+1)(z-2)}$ 을 $|z|>2$ 에서 로랑 급수로 전개하시오.",
  hint=r"부분분수 $\frac{1/3}{z+1}+\frac{2/3}{z-2}$. $|z|>2$ 이면 두 항 모두 $\frac1z$ 의 거듭제곱으로 펼쳐요.",
  ans=r"$\sum_{k=0}^\infty\dfrac{(-1)^k+2^{k+1}}{3\,z^{k+1}}=\dfrac1z+\dfrac{1}{z^2}+\dfrac{3}{z^3}+\cdots$",
  sol=[r"$\frac{1}{z+1}=\frac1z\cdot\frac{1}{1+1/z}=\sum_{k=0}^\infty\frac{(-1)^k}{z^{k+1}}$ ($|z|>1$)",
       r"$\frac{1}{z-2}=\frac1z\cdot\frac{1}{1-2/z}=\sum_{k=0}^\infty\frac{2^k}{z^{k+1}}$ ($|z|>2$)",
       r"$f(z)=\frac13\sum\frac{(-1)^k}{z^{k+1}}+\frac23\sum\frac{2^k}{z^{k+1}}=\sum\frac{(-1)^k+2^{k+1}}{3z^{k+1}}$"],
  check=_c)


def _c():
    s = series(1/(w**2*(w - 3)), w, 0, 2).removeO()
    assert EQ(s - (-1/(3*w**2) - 1/(9*w) - R(1, 27) - w/81), 0)
P(id="F3-108", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 예제 4 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{(z-2)^2(z-5)}$ 을 $0<|z-2|<3$ 에서 로랑 급수로 전개하시오.",
  hint=r"$z-5=-3+(z-2)$ 로 쓰고 $\frac{1}{z-5}=-\frac13\cdot\frac{1}{1-\frac{z-2}{3}}$ 을 펼친 뒤 $\frac{1}{(z-2)^2}$ 을 곱해요.",
  ans=r"$-\sum_{k=0}^\infty\dfrac{(z-2)^{k-2}}{3^{k+1}}=-\dfrac{1}{3(z-2)^2}-\dfrac{1}{9(z-2)}-\dfrac1{27}-\cdots$",
  sol=[r"$\frac{1}{z-5}=-\frac13\sum_{k=0}^\infty\left(\frac{z-2}{3}\right)^k=-\sum_{k=0}^\infty\frac{(z-2)^k}{3^{k+1}}$ ($|z-2|<3$)",
       r"$f(z)=-\sum_{k=0}^\infty\frac{(z-2)^{k-2}}{3^{k+1}}$",
       r"($\frac{1}{z-2}$ 의 계수에서 $\operatorname{Res}(f,2)=-\frac19$)"],
  check=_c)


def _c():
    s = series(1/((w + 3)**2*w), w, 0, 2).removeO()
    assert EQ(s - (1/(9*w) - R(2, 27) + w/27), 0)
P(id="F3-109", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 예제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{(z-2)^2(z-5)}$ 을 $0<|z-5|<3$ 에서 로랑 급수로 전개하시오.",
  hint=r"$w=z-5$: $\frac{1}{(z-2)^2}=\frac{1}{(3+w)^2}=\frac19\left(1+\frac w3\right)^{-2}$, $\ (1+u)^{-2}=\sum(-1)^k(k+1)u^k$.",
  ans=r"$\sum_{k=0}^\infty\dfrac{(-1)^k(k+1)}{3^{k+2}}(z-5)^{k-1}=\dfrac{1}{9(z-5)}-\dfrac{2}{27}+\dfrac{z-5}{27}-\cdots$",
  sol=[r"$\frac{1}{(3+w)^2}=\frac19\sum_{k=0}^\infty(-1)^k(k+1)\left(\frac w3\right)^k$ ($|w|<3$)",
       r"$\frac1w$ 을 곱하면 $\sum_{k=0}^\infty\frac{(-1)^k(k+1)}{3^{k+2}}w^{k-1}$",
       r"같은 함수라도 중심을 바꾸면 급수가 달라져요. 여기서는 $\operatorname{Res}(f,5)=\frac19$"],
  check=_c)


def _c():
    s = series(sin(w + pi)/w**2, w, 0, 4).removeO()
    assert EQ(s - (-1/w + w/6 - w**3/120), 0)
P(id="F3-110", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{\sin z}{(z-\pi)^2}$ 을 $0<|z-\pi|$ 에서 로랑 급수로 전개하고, $z=\pi$ 의 특이점 종류와 $\operatorname{Res}(f,\pi)$ 를 구하시오.",
  hint=r"$w=z-\pi$ 로 두면 $\sin z=\sin(w+\pi)=-\sin w$ 예요.",
  ans=r"$-\dfrac{1}{z-\pi}+\dfrac{z-\pi}{6}-\dfrac{(z-\pi)^3}{120}+\cdots$, 1차 극점, $\operatorname{Res}(f,\pi)=-1$",
  sol=[r"$\sin z=-\sin w=-w+\frac{w^3}{6}-\frac{w^5}{120}+\cdots$",
       r"$f=\frac{-\sin w}{w^2}=-\frac1w+\frac w6-\frac{w^3}{120}+\cdots$",
       r"주부가 $-\frac{1}{z-\pi}$ 한 항 → 1차 극점(분모는 2차지만 분자의 1차 영점과 상쇄), 유수 $-1$"],
  check=_c)


def _c():
    s = series(1/(exp(z) - 1), z, 0, 2).removeO()
    assert EQ(s - (1/z - R(1, 2) + z/12), 0)
P(id="F3-111", ch=19, sec="19.3", type="19-laurent",
  src=r"Zill 19.3 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{e^z-1}$ 의 $0<|z|<2\pi$ 에서의 로랑 급수의 처음 세 항을 구하시오.",
  hint=r"$e^z-1=z\left(1+\frac z2+\frac{z^2}{6}+\cdots\right)$. $\frac{1}{1+u}=1-u+u^2-\cdots$ 에 $u=\frac z2+\frac{z^2}{6}$ 을 넣어요.",
  ans=r"$\dfrac1z-\dfrac12+\dfrac{z}{12}-\cdots$",
  sol=[r"$\frac{1}{e^z-1}=\frac1z\cdot\frac{1}{1+\left(\frac z2+\frac{z^2}{6}+\cdots\right)}$",
       r"$\frac{1}{1+u}=1-u+u^2-\cdots=1-\frac z2-\frac{z^2}{6}+\frac{z^2}{4}+\cdots=1-\frac z2+\frac{z^2}{12}+\cdots$",
       r"$\frac1z$ 을 곱해 $\frac1z-\frac12+\frac z{12}-\cdots$ (가장 가까운 다른 특이점 $\pm2\pi i$ 때문에 $|z|<2\pi$)"],
  check=_c)


# ───────── 19.4 영점과 극점 ─────────
def _c():
    assert limit(z**2/(1 - cos(z)), z, 0) == 2
    assert limit(z*z/(exp(z) - 1)**2, z, 0) == 1
P(id="F3-112", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 연습문제 유형 · 새 문제",
  q=r"$z=0$ 이 다음 함수의 몇 차 극점인지 구하시오.<br>(a) $\dfrac{1}{1-\cos z}$  (b) $\dfrac{z}{(e^z-1)^2}$",
  hint=r"분모의 영점 차수에서 분자의 영점 차수를 빼요. $1-\cos z=\frac{z^2}{2}-\cdots$, $e^z-1=z+\cdots$.",
  ans=r"(a) 2차 극점 $\quad$ (b) 1차 극점",
  sol=[r"(a) $1-\cos z$ 는 $z=0$ 에서 2차 영점 → $\frac{1}{1-\cos z}$ 은 2차 극점",
       r"(b) $(e^z-1)^2$ 은 2차 영점, 분자 $z$ 는 1차 영점 → $2-1=1$ 차 극점"],
  check=_c)


def _c():
    f = (exp(z) - 1)/z**2
    assert limit(z*f, z, 0) == 1 and residue(f, z, 0) == 1
P(id="F3-113", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4 개념 · 새 문제",
  q=r"다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f(z)=\dfrac{e^z-1}{z^2}$ 에서 분모가 $z^2$ 이므로 $z=0$ 은 2차 극점이다.",
  hint=r"분자 $e^z-1$ 도 $z=0$ 에서 $0$ 이에요. 로랑 급수를 직접 써 봐요.",
  ans=r"거짓 (F) — 1차 극점",
  sol=[r"$e^z-1=z+\frac{z^2}{2}+\cdots$ → $f(z)=\frac1z+\frac12+\frac z6+\cdots$",
       r"주부가 $\frac1z$ 한 항뿐이므로 1차 극점 (분자의 1차 영점이 분모와 한 번 상쇄), $\operatorname{Res}(f,0)=1$"],
  check=_c)


def _c():
    for n0 in (-1, 0, 2):
        assert EQ(residue(cos(pi*z)/sin(pi*z), z, n0), 1/pi)
P(id="F3-114", ch=19, sec="19.4", type="19-res",
  src=r"Zill 19.4–19.5 연습문제 유형 · 새 문제",
  q=r"$f(z)=\cot\pi z=\dfrac{\cos\pi z}{\sin\pi z}$ 의 특이점을 모두 찾아 분류하고, 각 특이점에서의 유수를 구하시오.",
  hint=r"$\sin\pi z=0$ 인 점은 정수 $z=n$. 1차 영점이므로 $\operatorname{Res}=\frac{g(n)}{h'(n)}$.",
  ans=r"$z=n$ ($n$ 은 모든 정수) 에서 1차 극점, $\operatorname{Res}(f,n)=\dfrac1\pi$",
  sol=[r"$h(z)=\sin\pi z$ 의 영점은 $z=n$, $h'(n)=\pi\cos n\pi\ne0$ → 1차 영점, 분자 $\cos n\pi\ne0$ → 1차 극점",
       r"$\operatorname{Res}(f,n)=\frac{\cos n\pi}{\pi\cos n\pi}=\frac1\pi$ (모든 정수에서 같은 값)"],
  check=_c)


# ───────── 19.5 유수와 유수 정리 ─────────
def _c():
    assert residue(1/(z**2*sin(z)), z, 0) == R(1, 6)
P(id="F3-115", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 연습문제 유형 · 새 문제",
  q=r"$f(z)=\dfrac{1}{z^2\sin z}$ 의 $z=0$ 에서의 유수를 구하시오.",
  hint=r"3차 극점이라 공식보다 급수가 편해요. $\frac{1}{\sin z}=\frac1z\cdot\frac{1}{1-\frac{z^2}{6}+\cdots}=\frac1z\left(1+\frac{z^2}{6}+\cdots\right)$.",
  ans=r"$\dfrac16$",
  sol=[r"$\frac{1}{\sin z}=\frac1z+\frac z6+\cdots$",
       r"$f(z)=\frac{1}{z^2}\left(\frac1z+\frac z6+\cdots\right)=\frac{1}{z^3}+\frac{1}{6z}+\cdots$",
       r"$\frac1z$ 의 계수 → $\operatorname{Res}(f,0)=\frac16$"],
  check=_c)


def _c():
    s = expand(z**3*series(exp(w), w, 0, 5).removeO().subs(w, 1/z**2))
    assert s.coeff(z, -1) == R(1, 2)
    assert NEAR(contour(lambda q: q**3*mp.exp(1/q**2), 0, 1), complex(pi*I))
P(id="F3-116", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=1$ 에 대하여 $\displaystyle\oint z^3e^{1/z^2}\,dz$ 를 구하시오.",
  hint=r"$z=0$ 은 본질적 특이점이에요. $e^{1/z^2}=1+\frac{1}{z^2}+\frac{1}{2z^4}+\cdots$ 에 $z^3$ 을 곱해 $\frac1z$ 의 계수를 찾아요.",
  ans=r"$\pi i$",
  sol=[r"$z^3e^{1/z^2}=z^3+z+\frac{1}{2z}+\frac{1}{6z^3}+\cdots$",
       r"$\operatorname{Res}(f,0)=\frac12$ → $\oint=2\pi i\cdot\frac12=\pi i$"],
  check=_c)


def _c():
    f = lambda q: 1/(q*(q - 1)*(q - 2))
    assert NEAR(contour(f, 0, 3), 0) and NEAR(contour(f, 0, 1.5), complex(-pi*I))
    g = 1/(z*(z - 1)*(z - 2))
    assert [residue(g, z, p0) for p0 in (0, 1, 2)] == [R(1, 2), -1, R(1, 2)]
P(id="F3-117", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 연습문제 유형 · 새 문제",
  q=r"$\displaystyle\oint_C\frac{dz}{z(z-1)(z-2)}$ 를 (a) $C:\ |z|=3$, (b) $C:\ |z|=\frac32$ (양의 방향)에 대하여 구하시오.",
  hint=r"세 극점 $0,\ 1,\ 2$ 의 유수를 각각 구한 뒤 경로 안에 있는 것만 더해요.",
  ans=r"(a) $0$ $\quad$ (b) $-\pi i$",
  sol=[r"$\operatorname{Res}(f,0)=\frac{1}{(-1)(-2)}=\frac12$, $\ \operatorname{Res}(f,1)=\frac{1}{(1)(-1)}=-1$, $\ \operatorname{Res}(f,2)=\frac{1}{(2)(1)}=\frac12$",
       r"(a) 세 극점 모두 안: $2\pi i\left(\frac12-1+\frac12\right)=0$",
       r"(b) $0,\ 1$ 만 안: $2\pi i\left(\frac12-1\right)=-\pi i$"],
  check=_c)


def _c():
    assert NEAR(contour(lambda q: 1/mp.sin(q), 0, 4), complex(-2*pi*I))
P(id="F3-118", ch=19, sec="19.5", type="19-res",
  src=r"Zill 19.5 연습문제 유형 · 새 문제",
  q=r"양의 방향 원 $|z|=4$ 에 대하여 $\displaystyle\oint\frac{dz}{\sin z}$ 를 구하시오.",
  hint=r"$\sin z=0$ 인 점 $z=n\pi$ 중 $|z|<4$ 인 것은 $0,\ \pm\pi$. 각 점에서 $\operatorname{Res}=\frac{1}{\cos n\pi}$.",
  ans=r"$-2\pi i$",
  sol=[r"원 안의 극점: $z=0,\ \pi,\ -\pi$ ($\pi<4<2\pi$), 모두 1차",
       r"$\operatorname{Res}=\frac{1}{\cos z_0}$: $z=0$ 에서 $1$, $z=\pm\pi$ 에서 각각 $-1$",
       r"$2\pi i(1-1-1)=-2\pi i$"],
  check=_c)


# ───────── 19.6 실수 적분의 계산 ─────────
def _c():
    v = mp.quad(lambda t0: mp.cos(t0)/(5 + 4*mp.cos(t0)), [0, mp.pi, 2*mp.pi])
    assert abs(v + mp.pi/3) < 1e-12
    f = (z**2 + 1)/(2*I*z*(2*z + 1)*(z + 2))
    assert EQ(2*pi*I*(residue(f, z, 0) + residue(f, z, -R(1, 2))), -pi/3)
P(id="F3-119", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 연습문제 유형 · 새 문제",
  q=r"복소적분을 이용해 $\displaystyle\int_0^{2\pi}\frac{\cos\theta}{5+4\cos\theta}\,d\theta$ 를 구하시오.",
  hint=r"$z=e^{i\theta}$: $\cos\theta=\frac{z^2+1}{2z}$, $d\theta=\frac{dz}{iz}$ → $\oint\frac{z^2+1}{2iz(2z+1)(z+2)}\,dz$. 단위원 안의 극점은 $0$ 과 $-\frac12$.",
  ans=r"$-\dfrac\pi3$",
  sol=[r"$\frac{(z^2+1)/(2z)}{5+2(z+z^{-1})}\cdot\frac{dz}{iz}=\frac{z^2+1}{2iz(2z^2+5z+2)}\,dz=\frac{z^2+1}{2iz(2z+1)(z+2)}\,dz$",
       r"$\operatorname{Res}(0)=\frac{1}{2i\cdot1\cdot2}=\frac{1}{4i}$, $\ \operatorname{Res}\left(-\frac12\right)=\frac{5/4}{2i\cdot\left(-\frac12\right)\cdot2\cdot\frac32}=-\frac{5}{12i}$",
       r"$2\pi i\left(\frac{1}{4i}-\frac{5}{12i}\right)=2\pi\cdot\left(-\frac16\right)=-\frac\pi3$"],
  check=_c)


def _c():
    assert EQ(2*pi*I*residue(1/(z**2 + 1)**3, z, I), 3*pi/8)
    assert EQ(integrate(1/(x**2 + 1)**3, (x, -oo, oo)), 3*pi/8)
P(id="F3-120", ch=19, sec="19.6", type="19-indent",
  src=r"Zill 19.6 연습문제 유형 · 새 문제",
  q=r"유수 정리를 이용해 $\displaystyle\int_{-\infty}^{\infty}\frac{dx}{(x^2+1)^3}$ 을 구하시오.",
  hint=r"상반평면의 극점 $z=i$ 는 3차. $\operatorname{Res}=\frac{1}{2!}\lim_{z\to i}\frac{d^2}{dz^2}(z+i)^{-3}$.",
  ans=r"$\dfrac{3\pi}{8}$",
  sol=[r"$f(z)=\frac{1}{(z-i)^3(z+i)^3}$, $\ \frac{d^2}{dz^2}(z+i)^{-3}=12(z+i)^{-5}$",
       r"$\operatorname{Res}(f,i)=\frac12\cdot\frac{12}{(2i)^5}=\frac{6}{32i}=\frac{3}{16i}$",
       r"$\int_{-\infty}^\infty\frac{dx}{(x^2+1)^3}=2\pi i\cdot\frac{3}{16i}=\frac{3\pi}{8}$"],
  check=_c)
