"""기말고사 문제 은행 1단계 · 기본 — 옛 final/bank.html·final/concepts.html 에서 옮긴 문제.

문제 문장과 풀이는 옮기기만 했고, 정답 검산에서 틀린 곳만 고쳤어요(PR 설명의 「고친 내용」 표).
"""
from lib import *  # noqa: F401,F403


def _c():
    for f in (x**2*sin(x), x**3*cos(2*x)):
        assert simplify(f.subs(x, -x) + f) == 0          # 기함수
        for m in range(0, 6):
            assert integrate(f*cos(m*x), (x, -pi, pi)) == 0   # a_m = 0
        assert integrate(f*sin(x), (x, -pi, pi)) != 0      # b_1 은 0 이 아님
P(id="F1-01", old="b12-1", ch=12, sec="12.2", type="12-fs",
  src=r"Zill 12.2 · 옛 기말 문제 은행 b12-1",
  q=r"구간 $[-\pi, \pi]$ 에서 정의된 $f(x) = x^2 \sin x$ 와 $g(x) = x^3 \cos(2x)$ 의 푸리에 급수 계수 $a_n, b_n$ 에 대해 옳은 성질을 판별하시오.",
  hint=r"$f(-x)$ 를 계산해 우함수인지 기함수인지부터 판별해요. (우함수)×(기함수) = 기함수.",
  ans=r"$f,\ g$ 모두 기함수 → $a_n=0\ (n=0,1,2,\dots)$, $b_n$ 만 남아요.",
  sol=[r"$x^2$ (우함수) $\times$ $\sin x$ (기함수)이므로 $f(x)$ 는 <b>기함수</b> $\implies a_n = 0$ ($n=0,1,2,\dots$).",
       r"$x^3$ (기함수) $\times$ $\cos(2x)$ (우함수)이므로 $g(x)$ 는 <b>기함수</b> $\implies a_n = 0$ ($n=0,1,2,\dots$)."],
  check=_c)


def _c():
    ws = [mp.mpf(2)**(mp.mpf(1)/8) * mp.expj((mp.pi/4 + 2*kk*mp.pi)/4) for kk in range(4)]
    for w in ws:
        assert abs(w**4 - (1 + 1j)) < 1e-12
    assert min(abs(a - b) for i, a in enumerate(ws) for b in ws[i+1:]) > 0.5   # 서로 다른 네 근
P(id="F1-02", old="b17-1", ch=17, sec="17.2", type="17-roots",
  src=r"Zill 17.2 · 옛 기말 문제 은행 b17-1",
  q=r"$z = 1+i$ 의 4제곱근을 극형식으로 모두 구하시오.",
  hint=r"$|1+i|=\sqrt2$, $\operatorname{Arg}(1+i)=\frac\pi4$ 로 극형식을 만든 뒤 $k=0,1,2,3$ 을 대입해요.",
  ans=r"$w_k=2^{1/8}\left[\cos\frac{\pi/4+2k\pi}{4}+i\sin\frac{\pi/4+2k\pi}{4}\right]\ (k=0,1,2,3)$",
  sol=[r"$|1+i| = \sqrt{2}$, $\text{Arg}(1+i) = \frac{\pi}{4}$ 이므로 $w_k = (\sqrt{2})^{1/4}\left[\cos\left(\frac{\pi/4 + 2k\pi}{4}\right) + i\sin\left(\frac{\pi/4 + 2k\pi}{4}\right)\right]$ ($k=0,1,2,3$)."],
  check=_c)


def _c():
    assert abs(3j - 2) > 1 and abs(-3j - 2) > 1
    assert NEAR(contour(lambda w: (w**2 + 1)/(w**2 + 9), 2, 1), 0)
P(id="F1-03", old="b18-1", ch=18, sec="18.2", type="18-cif",
  src=r"Zill 18.2 · 옛 기말 문제 은행 b18-1",
  q=r"단순닫힌경로 $C: |z-2| = 1$ (반시계 방향)에 대하여 $\oint_C \frac{z^2+1}{z^2+9}\,dz$ 를 구하시오.",
  hint=r"분모가 $0$ 이 되는 점 $z=\pm3i$ 가 원 $|z-2|=1$ 안에 있는지부터 확인해요.",
  ans=r"$0$",
  sol=[r"피적분함수의 특이점은 $z = \pm 3i$ 인데, $|3i - 2| = \sqrt{13} > 1$ 이므로 경로 $C$ 내부에 특이점이 없습니다. 코시-구르사 정리에 의해 적분값은 <b>$0$</b> 입니다."],
  check=_c)
