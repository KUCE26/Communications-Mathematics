/* 자동 생성 파일 — tools/final/ 의 원본을 고친 뒤 python3 tools/final/build_final.py 로 다시 만드세요. */
window.CM_DATA = {
 "title": "기초통신수학 II 기말고사 문제 은행",
 "chapterList": [
  12,
  15,
  17,
  18,
  19
 ],
 "chapters": {
  "12": {
   "name": "직교함수와 푸리에 급수",
   "range": "12.1–12.3"
  },
  "15": {
   "name": "푸리에 적분과 푸리에 변환",
   "range": "15.3–15.4"
  },
  "17": {
   "name": "복소함수",
   "range": "17.1–17.8"
  },
  "18": {
   "name": "복소 적분",
   "range": "18.1–18.4"
  },
  "19": {
   "name": "급수와 유수",
   "range": "19.1–19.6"
  }
 },
 "sections": {
  "12.1": "직교함수",
  "12.2": "푸리에 급수",
  "12.3": "푸리에 코사인·사인 급수",
  "15.3": "푸리에 적분",
  "15.4": "푸리에 변환",
  "17.1": "복소수",
  "17.2": "복소수의 거듭제곱과 제곱근",
  "17.3": "복소평면의 집합",
  "17.4": "복소함수",
  "17.5": "코시-리만 방정식",
  "17.6": "지수함수와 로그함수",
  "17.7": "삼각함수와 쌍곡선함수",
  "17.8": "역삼각함수와 역쌍곡선함수",
  "18.1": "복소 선적분",
  "18.2": "코시-구르사 정리",
  "18.3": "경로 무관성",
  "18.4": "코시 적분 공식",
  "19.1": "수열과 급수",
  "19.2": "테일러 급수",
  "19.3": "로랑 급수",
  "19.4": "영점과 극점",
  "19.5": "유수와 유수 정리",
  "19.6": "실수 적분의 계산"
 },
 "types": {
  "12-ortho": "직교성 판별·일반화된 푸리에 계수",
  "12-fs": "푸리에 급수 전개 (대칭성 활용)",
  "12-half": "반구간 전개 (FCS·FSS)·무한급수 합",
  "15-fint": "푸리에 적분 표현·특이적분 계산",
  "15-ftrans": "푸리에 변환·사인/코사인 변환 역산",
  "17-roots": "복소수 거듭제곱·n제곱근",
  "17-cr": "코시-리만 방정식·해석성 판별",
  "17-harmonic": "조화함수·조화켤레함수",
  "17-trans": "복소 지수·삼각방정식",
  "18-path": "경로 무관성·역도함수 적분",
  "18-cif": "코시 적분 공식 적용",
  "19-laurent": "환형 영역별 로랑 급수 전개",
  "19-res": "유수 계산·본질적 특이점 적분",
  "19-indent": "실수 이상적분·우회 경로(P.V.)"
 },
 "levels": {
  "1": {
   "name": "기본",
   "eyebrow": "LEVEL 1 · BASIC",
   "title": "1단계 · 기본",
   "focus": "공식 바로 적용",
   "lead": "정의와 공식을 그대로 대입하면 풀리는 문제예요. 우함수·기함수로 푸리에 계수 줄이기, 복소수의 n제곱근, 안에 특이점이 없는 닫힌 경로의 적분처럼 시험에서 절대 놓치면 안 되는 계산을 손에 익혀요. 수업 자료(강의 슬라이드·숙제)에 나온 내용만 골랐어요."
  },
  "2": {
   "name": "표준",
   "eyebrow": "LEVEL 2 · STANDARD",
   "title": "2단계 · 표준",
   "focus": "교재 예제 유형",
   "lead": "교재 예제를 숫자만 바꾼 유사 문제예요. 반구간 코사인 급수와 급수의 합, 지수함수의 푸리에 코사인·사인 변환, 코시-리만 방정식으로 미분가능한 점 찾기, 코시 적분 공식, 환형 영역의 로랑 급수처럼 시험에 그대로 나올 수 있는 유형이에요."
  },
  "3": {
   "name": "응용",
   "eyebrow": "LEVEL 3 · APPLIED",
   "title": "3단계 · 응용",
   "focus": "교재 연습문제 유형",
   "lead": "교재 연습문제 수준의 여러 단계 문제와 개념 참·거짓 문제예요. 불연속점에서 급수가 수렴하는 값, 역변환으로 구하는 이상적분, 조화켤레함수로 해석함수 복원, cos z = 10 같은 복소 방정식, 고계 도함수 코시 적분 공식, 영점과 극점의 상쇄까지 연결해요."
  },
  "4": {
   "name": "심화",
   "eyebrow": "LEVEL 4 · ADVANCED",
   "title": "4단계 · 심화",
   "focus": "개념을 엮는 심화",
   "lead": "개념 두세 개를 엮어야 풀리는 문제예요. 푸리에 변환의 미분 성질, 연산 성질로 구하는 사인·코사인 변환, 사인 급수로 구하는 급수의 합, 경로 안의 극점 두 개, 본질적 특이점의 로랑 급수, 상반평면 반원과 우회 경로로 구하는 실수 이상적분까지 다뤄요. 막히면 힌트 → 정답 → 풀이 순서로 열어 보세요."
  }
 },
 "problems": [
  {
   "id": "F1-01",
   "lv": 1,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 · 옛 기말 문제 은행 b12-1",
   "q": "구간 $[-\\pi, \\pi]$ 에서 정의된 $f(x) = x^2 \\sin x$ 와 $g(x) = x^3 \\cos(2x)$ 의 푸리에 급수 계수 $a_n, b_n$ 에 대해 옳은 성질을 판별하시오.",
   "hint": "$f(-x)$ 를 계산해 우함수인지 기함수인지부터 판별해요. (우함수)×(기함수) = 기함수.",
   "ans": "$f,\\ g$ 모두 기함수 → $a_n=0\\ (n=0,1,2,\\dots)$, $b_n$ 만 남아요.",
   "sol": [
    "$x^2$ (우함수) $\\times$ $\\sin x$ (기함수)이므로 $f(x)$ 는 <b>기함수</b> $\\implies a_n = 0$ ($n=0,1,2,\\dots$).",
    "$x^3$ (기함수) $\\times$ $\\cos(2x)$ (우함수)이므로 $g(x)$ 는 <b>기함수</b> $\\implies a_n = 0$ ($n=0,1,2,\\dots$)."
   ]
  },
  {
   "id": "F1-02",
   "lv": 1,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 · 옛 기말 문제 은행 b17-1 · 숫자 바꾼 문제",
   "q": "$z = \\sqrt3+i$ 의 4제곱근을 극형식으로 모두 구하시오.",
   "hint": "$|\\sqrt3+i|=2$, $\\operatorname{Arg}(\\sqrt3+i)=\\frac\\pi6$ 로 극형식을 만든 뒤 $k=0,1,2,3$ 을 대입해요.",
   "ans": "$w_k=2^{1/4}\\left[\\cos\\frac{\\pi/6+2k\\pi}{4}+i\\sin\\frac{\\pi/6+2k\\pi}{4}\\right]\\ (k=0,1,2,3)$",
   "sol": [
    "$|\\sqrt3+i| = 2$, $\\text{Arg}(\\sqrt3+i) = \\frac{\\pi}{6}$ 이므로 $w_k = 2^{1/4}\\left[\\cos\\left(\\frac{\\pi/6 + 2k\\pi}{4}\\right) + i\\sin\\left(\\frac{\\pi/6 + 2k\\pi}{4}\\right)\\right]$ ($k=0,1,2,3$).",
    "편각은 $\\frac{\\pi}{24},\\ \\frac{13\\pi}{24},\\ \\frac{25\\pi}{24},\\ \\frac{37\\pi}{24}$ 로 $\\frac\\pi2$ 씩 벌어져요."
   ]
  },
  {
   "id": "F1-03",
   "lv": 1,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 · 옛 기말 문제 은행 b18-1",
   "q": "단순닫힌경로 $C: |z-2| = 1$ (반시계 방향)에 대하여 $\\oint_C \\frac{z^2+1}{z^2+9}\\,dz$ 를 구하시오.",
   "hint": "분모가 $0$ 이 되는 점 $z=\\pm3i$ 가 원 $|z-2|=1$ 안에 있는지부터 확인해요.",
   "ans": "$0$",
   "sol": [
    "피적분함수의 특이점은 $z = \\pm 3i$ 인데, $|3i - 2| = \\sqrt{13} > 1$ 이므로 경로 $C$ 내부에 특이점이 없습니다. 코시-구르사 정리에 의해 적분값은 <b>$0$</b> 입니다."
   ]
  },
  {
   "id": "F1-04",
   "lv": 1,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 기본 공식 · 새 문제",
   "q": "구간 $[-3,3]$ 에서 $f_1(x)=x$ 와 $f_2(x)=x^4$ 이 직교함을 보이고, 노름 $\\|f_1\\|$ 을 구하시오.",
   "hint": "내적 $(f_1,f_2)=\\int_{-3}^{3}x\\cdot x^4\\,dx$ 는 기함수의 적분이에요. $\\|f_1\\|=\\sqrt{\\int_{-3}^3 x^2\\,dx}$.",
   "ans": "$(f_1,f_2)=0$, $\\ \\|f_1\\|=3\\sqrt2$",
   "sol": [
    "$(f_1,f_2)=\\int_{-3}^{3}x^5\\,dx=0$ (기함수의 대칭 구간 적분)이므로 직교해요.",
    "$\\|f_1\\|^2=\\int_{-3}^{3}x^2\\,dx=\\frac{2\\cdot27}{3}=18$ → $\\|f_1\\|=3\\sqrt2$"
   ]
  },
  {
   "id": "F1-05",
   "lv": 1,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 기본 공식 · 새 문제",
   "q": "집합 $\\{1,\\ \\cos x,\\ \\cos 2x,\\ \\dots\\}$ 은 구간 $[0,\\pi]$ 에서 직교집합이다. 노름 $\\|1\\|$ 과 $\\|\\cos nx\\|\\ (n\\ge1)$ 을 구하시오.",
   "hint": "$\\|f\\|^2=\\int_0^\\pi f(x)^2\\,dx$, $\\ \\cos^2nx=\\frac{1+\\cos2nx}{2}$ 예요.",
   "ans": "$\\|1\\|=\\sqrt\\pi$, $\\ \\|\\cos nx\\|=\\sqrt{\\dfrac\\pi2}$",
   "sol": [
    "$\\|1\\|^2=\\int_0^\\pi1\\,dx=\\pi$ → $\\|1\\|=\\sqrt\\pi$",
    "$\\|\\cos nx\\|^2=\\int_0^\\pi\\frac{1+\\cos2nx}{2}\\,dx=\\frac\\pi2$ → $\\|\\cos nx\\|=\\sqrt{\\frac\\pi2}$"
   ]
  },
  {
   "id": "F1-06",
   "lv": 1,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 기본 공식 · 새 문제",
   "q": "$f(x)=x\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하시오.",
   "hint": "기함수라 $a_0=a_n=0$ 이에요. $b_n=\\frac{2}{\\pi}\\int_0^\\pi x\\sin nx\\,dx$ 를 부분적분으로 구해요.",
   "ans": "$x\\sim2\\sum_{n=1}^\\infty\\dfrac{(-1)^{n+1}}{n}\\sin nx$",
   "sol": [
    "$f$ 는 기함수 → $a_0=a_n=0$",
    "$b_n=\\frac2\\pi\\int_0^\\pi x\\sin nx\\,dx=\\frac2\\pi\\left[-\\frac{x\\cos nx}{n}\\right]_0^\\pi+\\frac{2}{n\\pi}\\int_0^\\pi\\cos nx\\,dx=\\frac{2(-1)^{n+1}}{n}$"
   ]
  },
  {
   "id": "F1-07",
   "lv": 1,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 기본 공식 · 새 문제",
   "q": "$f(x)=\\begin{cases}0,&amp;-1\\lt x\\lt 0\\\\1,&amp;0\\le x\\lt 1\\end{cases}$ 의 푸리에 급수를 구하시오. ($p=1$)",
   "hint": "$p=1$ 이라 $a_0=\\int_{-1}^1f\\,dx$, $a_n=\\int_0^1\\cos n\\pi x\\,dx$, $b_n=\\int_0^1\\sin n\\pi x\\,dx$ 예요.",
   "ans": "$f(x)\\sim\\dfrac12+\\dfrac1\\pi\\sum_{n=1}^\\infty\\dfrac{1-(-1)^n}{n}\\sin n\\pi x$",
   "sol": [
    "$a_0=\\int_0^1dx=1$ → 상수항 $\\frac{a_0}{2}=\\frac12$",
    "$a_n=\\int_0^1\\cos n\\pi x\\,dx=\\frac{\\sin n\\pi}{n\\pi}=0$",
    "$b_n=\\int_0^1\\sin n\\pi x\\,dx=\\frac{1-\\cos n\\pi}{n\\pi}=\\frac{1-(-1)^n}{n\\pi}$"
   ]
  },
  {
   "id": "F1-08",
   "lv": 1,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 기본 공식 · 새 문제",
   "q": "$f(x)=x\\ (0\\lt x\\lt 2)$ 를 푸리에 코사인 급수로 전개하시오.",
   "hint": "우함수로 확장하고 $p=2$: $a_0=\\frac22\\int_0^2x\\,dx$, $a_n=\\frac22\\int_0^2x\\cos\\frac{n\\pi x}{2}\\,dx$ 예요.",
   "ans": "$x\\sim1+\\dfrac{4}{\\pi^2}\\sum_{n=1}^\\infty\\dfrac{(-1)^n-1}{n^2}\\cos\\dfrac{n\\pi x}{2}$",
   "sol": [
    "$a_0=\\int_0^2x\\,dx=2$ → 상수항 $\\frac{a_0}2=1$",
    "$a_n=\\int_0^2x\\cos\\frac{n\\pi x}2\\,dx=\\left[\\frac{2x}{n\\pi}\\sin\\frac{n\\pi x}{2}\\right]_0^2+\\left[\\frac{4}{n^2\\pi^2}\\cos\\frac{n\\pi x}{2}\\right]_0^2=\\frac{4((-1)^n-1)}{n^2\\pi^2}$"
   ]
  },
  {
   "id": "F1-09",
   "lv": 1,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 기본 공식 · 새 문제",
   "q": "$f(x)=e^{-|x|}$ 의 푸리에 적분 표현을 구하시오.",
   "hint": "우함수라 $B(\\alpha)=0$ 이고 $A(\\alpha)=\\int_{-\\infty}^\\infty e^{-|x|}\\cos\\alpha x\\,dx=2\\int_0^\\infty e^{-x}\\cos\\alpha x\\,dx$ 예요.",
   "ans": "$e^{-|x|}=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha x}{1+\\alpha^2}\\,d\\alpha$",
   "sol": [
    "$f$ 는 우함수 → $B(\\alpha)=0$",
    "$A(\\alpha)=2\\int_0^\\infty e^{-x}\\cos\\alpha x\\,dx=\\frac{2}{1+\\alpha^2}$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha=\\frac2\\pi\\int_0^\\infty\\frac{\\cos\\alpha x}{1+\\alpha^2}\\,d\\alpha$ ($f$ 가 연속이라 모든 $x$ 에서 등호)"
   ]
  },
  {
   "id": "F1-10",
   "lv": 1,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 기본 공식 · 새 문제",
   "q": "$f(x)=\\begin{cases}0,&amp;x\\lt 0\\\\e^{-x},&amp;x>0\\end{cases}$ 의 푸리에 적분 표현을 구하시오.",
   "hint": "$A(\\alpha)=\\int_0^\\infty e^{-x}\\cos\\alpha x\\,dx$, $\\ B(\\alpha)=\\int_0^\\infty e^{-x}\\sin\\alpha x\\,dx$ 를 구해 $f(x)=\\frac1\\pi\\int_0^\\infty(A\\cos\\alpha x+B\\sin\\alpha x)\\,d\\alpha$ 에 넣어요.",
   "ans": "$f(x)=\\dfrac1\\pi\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha x+\\alpha\\sin\\alpha x}{1+\\alpha^2}\\,d\\alpha\\ \\ (x\\ne0)$",
   "sol": [
    "$A(\\alpha)=\\int_0^\\infty e^{-x}\\cos\\alpha x\\,dx=\\frac{1}{1+\\alpha^2}$, $\\ B(\\alpha)=\\int_0^\\infty e^{-x}\\sin\\alpha x\\,dx=\\frac{\\alpha}{1+\\alpha^2}$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty\\frac{\\cos\\alpha x+\\alpha\\sin\\alpha x}{1+\\alpha^2}\\,d\\alpha$ (불연속점 $x=0$ 에서는 평균 $\\frac12$)"
   ]
  },
  {
   "id": "F1-11",
   "lv": 1,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 기본 공식 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;0\\lt x\\lt 2\\\\0,&amp;x>2\\end{cases}$ 의 푸리에 코사인 적분 표현을 구하시오.",
   "hint": "코사인 적분: $f(x)=\\frac2\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha$, $\\ A(\\alpha)=\\int_0^\\infty f(x)\\cos\\alpha x\\,dx$.",
   "ans": "$f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\sin2\\alpha}{\\alpha}\\cos\\alpha x\\,d\\alpha$",
   "sol": [
    "$A(\\alpha)=\\int_0^2\\cos\\alpha x\\,dx=\\frac{\\sin2\\alpha}{\\alpha}$",
    "$f(x)=\\frac2\\pi\\int_0^\\infty\\frac{\\sin2\\alpha}{\\alpha}\\cos\\alpha x\\,d\\alpha$ ($x=2$ 에서는 평균 $\\frac12$)"
   ]
  },
  {
   "id": "F1-12",
   "lv": 1,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 기본 공식 · 새 문제",
   "q": "$f(x)=e^{-3x}\\ (x>0)$ 의 푸리에 사인 변환 $\\mathcal F_s\\{f(x)\\}$ 를 구하시오.",
   "hint": "$\\mathcal F_s\\{f\\}=\\int_0^\\infty f(x)\\sin\\alpha x\\,dx$, $\\ \\int_0^\\infty e^{-ax}\\sin\\alpha x\\,dx=\\frac{\\alpha}{a^2+\\alpha^2}$ 예요.",
   "ans": "$\\mathcal F_s\\{e^{-3x}\\}=\\dfrac{\\alpha}{\\alpha^2+9}$",
   "sol": [
    "$\\mathcal F_s\\{e^{-3x}\\}=\\int_0^\\infty e^{-3x}\\sin\\alpha x\\,dx$",
    "부분적분 두 번(또는 공식)으로 $\\frac{\\alpha}{3^2+\\alpha^2}=\\frac{\\alpha}{\\alpha^2+9}$"
   ]
  },
  {
   "id": "F1-13",
   "lv": 1,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 기본 공식 · 새 문제",
   "q": "교재 정의 $\\mathcal F\\{f(x)\\}=\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}\\,dx$ 로 $f(x)=e^{-2|x|}$ 의 푸리에 변환을 구하시오.",
   "hint": "우함수라 $e^{i\\alpha x}=\\cos\\alpha x+i\\sin\\alpha x$ 중 사인 부분은 적분하면 $0$ 이에요. $2\\int_0^\\infty e^{-2x}\\cos\\alpha x\\,dx$.",
   "ans": "$\\mathcal F\\{e^{-2|x|}\\}=\\dfrac{4}{4+\\alpha^2}$",
   "sol": [
    "$\\int_{-\\infty}^\\infty e^{-2|x|}\\sin\\alpha x\\,dx=0$ (기함수)",
    "$\\mathcal F=2\\int_0^\\infty e^{-2x}\\cos\\alpha x\\,dx=2\\cdot\\frac{2}{4+\\alpha^2}=\\frac{4}{4+\\alpha^2}$"
   ]
  },
  {
   "id": "F1-14",
   "lv": 1,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 기본 공식 · 새 문제",
   "q": "$(1+\\sqrt3\\,i)^6$ 을 극형식을 이용해 계산하시오.",
   "hint": "$1+\\sqrt3 i=2\\left(\\cos\\frac\\pi3+i\\sin\\frac\\pi3\\right)$ 로 바꾸고 드 무아브르 정리를 써요.",
   "ans": "$64$",
   "sol": [
    "$|1+\\sqrt3i|=2$, $\\ \\operatorname{Arg}(1+\\sqrt3i)=\\frac\\pi3$",
    "$(1+\\sqrt3i)^6=2^6\\left(\\cos2\\pi+i\\sin2\\pi\\right)=64$"
   ]
  },
  {
   "id": "F1-15",
   "lv": 1,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 기본 공식 · 새 문제",
   "q": "$z^2=2i$ 를 만족하는 복소수 $z$ 를 모두 직교형식으로 구하시오.",
   "hint": "$2i=2\\left(\\cos\\frac\\pi2+i\\sin\\frac\\pi2\\right)$, 제곱근은 $\\sqrt2\\left[\\cos\\frac{\\pi/2+2k\\pi}{2}+i\\sin\\frac{\\pi/2+2k\\pi}{2}\\right]\\ (k=0,1)$.",
   "ans": "$z=1+i,\\ \\ -1-i$",
   "sol": [
    "$k=0$: $\\sqrt2\\left(\\cos\\frac\\pi4+i\\sin\\frac\\pi4\\right)=1+i$",
    "$k=1$: $\\sqrt2\\left(\\cos\\frac{5\\pi}4+i\\sin\\frac{5\\pi}4\\right)=-1-i$"
   ]
  },
  {
   "id": "F1-16",
   "lv": 1,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 기본 공식 · 새 문제",
   "q": "$f(z)=(x^3-3xy^2)+i(3x^2y-y^3)$ 가 모든 점에서 코시-리만 방정식을 만족함을 보이고 $f'(z)$ 를 구하시오.",
   "hint": "$u_x=v_y,\\ u_y=-v_x$ 를 확인하고 $f'(z)=u_x+iv_x$ 를 $z$ 에 관한 식으로 정리해요.",
   "ans": "$f'(z)=3z^2$",
   "sol": [
    "$u_x=3x^2-3y^2=v_y$, $\\ u_y=-6xy=-v_x$ → 모든 점에서 C-R 방정식이 성립하고 편도함수가 연속이라 모든 점에서 해석적이에요.",
    "$f'(z)=u_x+iv_x=3x^2-3y^2+6ixy=3(x+iy)^2=3z^2$"
   ]
  },
  {
   "id": "F1-17",
   "lv": 1,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 기본 공식 · 새 문제",
   "q": "$u(x,y)=2x-x^3+3xy^2$ 이 조화함수임을 보이고, $v(0,0)=0$ 인 조화켤레함수 $v(x,y)$ 를 구하시오.",
   "hint": "$u_{xx}+u_{yy}=0$ 을 확인한 뒤 $v_y=u_x$ 를 $y$ 로 적분하고, $v_x=-u_y$ 로 $h(x)$ 를 정해요.",
   "ans": "$v(x,y)=2y-3x^2y+y^3$ $\\ \\big(f(z)=2z-z^3\\big)$",
   "sol": [
    "$u_{xx}=-6x$, $\\ u_{yy}=6x$ → $u_{xx}+u_{yy}=0$",
    "$v=\\int(2-3x^2+3y^2)\\,dy=2y-3x^2y+y^3+h(x)$",
    "$v_x=-6xy+h'(x)=-u_y=-6xy$ → $h'(x)=0$, $\\ v(0,0)=0$ → $h=0$"
   ]
  },
  {
   "id": "F1-18",
   "lv": 1,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 기본 공식 · 새 문제",
   "q": "$e^z=1+i$ 를 만족하는 복소수 $z$ 를 모두 구하시오.",
   "hint": "$e^z=w$ 의 해는 $z=\\ln|w|+i(\\operatorname{Arg}w+2n\\pi)$ 예요.",
   "ans": "$z=\\dfrac12\\ln2+i\\left(\\dfrac\\pi4+2n\\pi\\right)\\ (n\\in\\mathbb Z)$",
   "sol": [
    "$|1+i|=\\sqrt2$, $\\ \\operatorname{Arg}(1+i)=\\frac\\pi4$",
    "$z=\\ln\\sqrt2+i\\left(\\frac\\pi4+2n\\pi\\right)=\\frac12\\ln2+i\\left(\\frac\\pi4+2n\\pi\\right)$"
   ]
  },
  {
   "id": "F1-19",
   "lv": 1,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 기본 공식 · 새 문제",
   "q": "$C$ 가 $0$ 에서 $1+i$ 까지 가는 임의의 매끄러운 곡선일 때 $\\displaystyle\\int_C z^2\\,dz$ 를 구하시오.",
   "hint": "$z^2$ 은 모든 점에서 해석적이라 역도함수 $\\frac{z^3}{3}$ 의 끝점 값 차로 구해요.",
   "ans": "$\\dfrac{-2+2i}{3}$",
   "sol": [
    "$z^2$ 은 전해석함수 → 적분은 경로에 무관하고 $\\int_C z^2dz=\\left[\\frac{z^3}{3}\\right]_0^{1+i}$",
    "$(1+i)^2=2i$, $(1+i)^3=2i(1+i)=-2+2i$ → $\\frac{-2+2i}{3}$"
   ]
  },
  {
   "id": "F1-20",
   "lv": 1,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 기본 공식 · 새 문제",
   "q": "$0$ 에서 $\\pi i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\\displaystyle\\int_C e^z\\,dz$ 를 구하시오.",
   "hint": "$e^z$ 의 역도함수는 $e^z$ 예요.",
   "ans": "$-2$",
   "sol": [
    "$e^z$ 는 전해석함수 → $\\int_C e^zdz=e^{\\pi i}-e^0$",
    "$e^{\\pi i}=\\cos\\pi+i\\sin\\pi=-1$ → $-1-1=-2$"
   ]
  },
  {
   "id": "F1-21",
   "lv": 1,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 기본 공식 · 새 문제",
   "q": "$C$ 가 $0$ 에서 $1+i$ 까지의 선분일 때 $\\displaystyle\\int_C\\operatorname{Re}(z)\\,dz$ 를 구하시오.",
   "hint": "$\\operatorname{Re}z$ 는 해석적이 아니라 역도함수를 쓸 수 없어요. $z(t)=(1+i)t\\ (0\\le t\\le1)$ 로 매개화해요.",
   "ans": "$\\dfrac{1+i}{2}$",
   "sol": [
    "$z(t)=(1+i)t$, $\\ \\operatorname{Re}z=t$, $\\ dz=(1+i)\\,dt$",
    "$\\int_C\\operatorname{Re}z\\,dz=\\int_0^1t(1+i)\\,dt=\\frac{1+i}{2}$"
   ]
  },
  {
   "id": "F1-22",
   "lv": 1,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 기본 공식 · 새 문제",
   "q": "양의 방향 원 $|z|=1$ 에 대하여 $\\displaystyle\\oint_{|z|=1}\\frac{e^z}{z}\\,dz$ 를 구하시오.",
   "hint": "$f(z)=e^z$, $z_0=0$ 인 코시 적분 공식 $\\oint\\frac{f(z)}{z-z_0}dz=2\\pi if(z_0)$.",
   "ans": "$2\\pi i$",
   "sol": [
    "$z_0=0$ 은 원 안, $f(z)=e^z$ 는 해석적",
    "$\\oint\\frac{e^z}{z}dz=2\\pi i\\,e^0=2\\pi i$"
   ]
  },
  {
   "id": "F1-23",
   "lv": 1,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 기본 공식 · 새 문제",
   "q": "양의 방향 원 $|z|=3$ 에 대하여 $\\displaystyle\\oint_{|z|=3}\\frac{z+1}{z-2}\\,dz$ 를 구하시오.",
   "hint": "$z_0=2$ 가 원 안에 있어요. $f(z)=z+1$ 로 두고 코시 적분 공식을 써요.",
   "ans": "$6\\pi i$",
   "sol": [
    "$|2|\\lt 3$ 이므로 $z_0=2$ 는 원 안, $f(z)=z+1$",
    "$\\oint\\frac{z+1}{z-2}dz=2\\pi if(2)=2\\pi i\\cdot3=6\\pi i$"
   ]
  },
  {
   "id": "F1-24",
   "lv": 1,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{1-2z}$ 의 매클로린 급수와 수렴 반지름을 구하시오.",
   "hint": "기하급수 $\\frac1{1-w}=\\sum_{k=0}^\\infty w^k\\ (|w|\\lt 1)$ 에 $w=2z$ 를 넣어요.",
   "ans": "$\\sum_{k=0}^\\infty2^kz^k$, 수렴 반지름 $\\dfrac12$",
   "sol": [
    "$\\frac{1}{1-2z}=\\sum_{k=0}^\\infty(2z)^k=\\sum_{k=0}^\\infty2^kz^k$",
    "$|2z|\\lt 1$ 일 때 수렴 → $|z|\\lt \\frac12$ (가장 가까운 특이점 $z=\\frac12$ 까지의 거리)"
   ]
  },
  {
   "id": "F1-25",
   "lv": 1,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 기본 공식 · 숫자 바꾼 문제",
   "q": "$f(z)=\\dfrac{\\cos z}{z^3}$ 의 $0\\lt |z|$ 에서의 로랑 급수의 처음 세 항을 쓰고, $z=0$ 이 어떤 특이점인지 쓰시오.",
   "hint": "$\\cos z=1-\\frac{z^2}{2!}+\\frac{z^4}{4!}-\\cdots$ 를 $z^3$ 으로 나눠요.",
   "ans": "$\\dfrac{1}{z^3}-\\dfrac{1}{2z}+\\dfrac{z}{24}-\\cdots$, $\\ z=0$ 은 3차 극점",
   "sol": [
    "$\\frac{\\cos z}{z^3}=\\frac{1}{z^3}\\left(1-\\frac{z^2}{2}+\\frac{z^4}{24}-\\cdots\\right)=\\frac1{z^3}-\\frac1{2z}+\\frac{z}{24}-\\cdots$",
    "주부의 가장 낮은 차수가 $z^{-3}$ 이므로 3차 극점이에요."
   ]
  },
  {
   "id": "F1-26",
   "lv": 1,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 기본 공식 · 숫자 바꾼 문제",
   "q": "$f(z)=\\dfrac{1}{z(z-4)}$ 을 $0\\lt |z|\\lt 4$ 에서 로랑 급수로 전개하시오.",
   "hint": "$\\frac{1}{z(z-4)}=-\\frac{1}{4z}\\cdot\\frac{1}{1-z/4}$ 로 쓰고 $\\left|\\frac z4\\right|\\lt 1$ 에서 기하급수로 펼쳐요.",
   "ans": "$-\\dfrac{1}{4z}-\\sum_{k=0}^\\infty \\dfrac{z^k}{4^{k+2}}$",
   "sol": [
    "$\\frac{1}{z(z-4)}=-\\frac{1}{4z}\\cdot\\frac1{1-z/4}=-\\frac{1}{4z}\\sum_{k=0}^\\infty \\frac{z^k}{4^k}$",
    "$=-\\frac{1}{4z}-\\frac1{16}-\\frac{z}{64}-\\cdots=-\\frac{1}{4z}-\\sum_{k=0}^\\infty \\frac{z^k}{4^{k+2}}$"
   ]
  },
  {
   "id": "F1-27",
   "lv": 1,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z^2+1}$ 의 $z=i$ 에서의 유수 $\\operatorname{Res}(f,i)$ 를 구하시오.",
   "hint": "$z=i$ 는 1차 극점이에요. $\\operatorname{Res}(f,i)=\\lim_{z\\to i}(z-i)f(z)$.",
   "ans": "$-\\dfrac{i}{2}$",
   "sol": [
    "$z^2+1=(z-i)(z+i)$ → $z=i$ 는 1차 극점",
    "$\\operatorname{Res}(f,i)=\\frac{1}{i+i}=\\frac1{2i}=-\\frac i2$"
   ]
  },
  {
   "id": "F1-28",
   "lv": 1,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{e^z}{z^3}$ 의 $z=0$ 에서의 유수를 구하시오.",
   "hint": "3차 극점이에요. $e^z=1+z+\\frac{z^2}{2!}+\\cdots$ 에서 $\\frac1z$ 의 계수를 찾거나 $\\frac1{2!}\\lim\\frac{d^2}{dz^2}[z^3f(z)]$.",
   "ans": "$\\dfrac12$",
   "sol": [
    "$\\frac{e^z}{z^3}=\\frac1{z^3}+\\frac1{z^2}+\\frac{1}{2z}+\\frac16+\\cdots$",
    "$\\frac1z$ 의 계수 $=\\frac12$ → $\\operatorname{Res}(f,0)=\\frac12$"
   ]
  },
  {
   "id": "F1-29",
   "lv": 1,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4–19.5 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{z-1}{z^2(z+3)}$ 의 극점과 그 차수를 쓰고, $\\operatorname{Res}(f,-3)$ 을 구하시오.",
   "hint": "분자 $z-1$ 은 $z=0,\\ -3$ 에서 $0$ 이 아니라 약분되는 인수가 없어요.",
   "ans": "$z=0$: 2차 극점, $\\ z=-3$: 1차 극점, $\\ \\operatorname{Res}(f,-3)=-\\dfrac49$",
   "sol": [
    "분모 $z^2(z+3)$, 분자는 두 점에서 $0$ 이 아님 → $z=0$ 은 2차, $z=-3$ 은 1차 극점",
    "$\\operatorname{Res}(f,-3)=\\lim_{z\\to-3}(z+3)f(z)=\\frac{-3-1}{(-3)^2}=-\\frac49$"
   ]
  },
  {
   "id": "F1-30",
   "lv": 1,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 기본 공식 · 새 문제",
   "q": "유수 정리를 이용해 $\\displaystyle\\int_{-\\infty}^{\\infty}\\frac{dx}{x^2+4}$ 를 구하시오.",
   "hint": "상반평면의 극점은 $z=2i$ 하나예요. $\\int=2\\pi i\\operatorname{Res}(f,2i)$.",
   "ans": "$\\dfrac\\pi2$",
   "sol": [
    "$f(z)=\\frac{1}{(z-2i)(z+2i)}$, 상반평면 극점 $z=2i$",
    "$\\operatorname{Res}(f,2i)=\\frac{1}{4i}$ → $\\int_{-\\infty}^\\infty\\frac{dx}{x^2+4}=2\\pi i\\cdot\\frac1{4i}=\\frac\\pi2$"
   ]
  },
  {
   "id": "F1-31",
   "lv": 1,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 기본 공식 · 새 문제",
   "q": "구간 $[-\\pi,\\pi]$ 에서 $f_1(x)=\\sin x$ 와 $f_2(x)=\\cos x$ 가 직교함을 보이고, 노름 $\\|\\sin x\\|$ 를 구하시오.",
   "hint": "$\\sin x\\cos x=\\frac12\\sin2x$ 는 기함수예요. $\\|f\\|^2=\\int_{-\\pi}^{\\pi}f(x)^2\\,dx$.",
   "ans": "$(f_1,f_2)=0$, $\\ \\|\\sin x\\|=\\sqrt\\pi$",
   "sol": [
    "$(f_1,f_2)=\\int_{-\\pi}^{\\pi}\\sin x\\cos x\\,dx=\\frac12\\int_{-\\pi}^{\\pi}\\sin2x\\,dx=0$ → 직교",
    "$\\|\\sin x\\|^2=\\int_{-\\pi}^{\\pi}\\sin^2x\\,dx=\\int_{-\\pi}^{\\pi}\\frac{1-\\cos2x}{2}\\,dx=\\pi$ → $\\|\\sin x\\|=\\sqrt\\pi$"
   ]
  },
  {
   "id": "F1-32",
   "lv": 1,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 기본 공식 · 새 문제",
   "q": "구간 $[-1,1]$ 에서 $f_1(x)=1$ 과 $f_2(x)=x$ 가 직교함을 보이고, 두 함수의 노름을 각각 구하시오.",
   "hint": "$(f_1,f_2)=\\int_{-1}^{1}x\\,dx$. 노름은 $\\sqrt{\\int_{-1}^1f^2\\,dx}$ 예요.",
   "ans": "$(f_1,f_2)=0$, $\\ \\|1\\|=\\sqrt2$, $\\ \\|x\\|=\\dfrac{\\sqrt6}{3}$",
   "sol": [
    "$(f_1,f_2)=\\int_{-1}^{1}x\\,dx=0$ (기함수) → 직교",
    "$\\|1\\|^2=\\int_{-1}^11\\,dx=2$ → $\\|1\\|=\\sqrt2$",
    "$\\|x\\|^2=\\int_{-1}^1x^2\\,dx=\\frac23$ → $\\|x\\|=\\sqrt{\\frac23}=\\frac{\\sqrt6}{3}$"
   ]
  },
  {
   "id": "F1-33",
   "lv": 1,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 기본 공식 · 새 문제",
   "q": "구간 $[0,1]$ 에서 $f_1(x)=x$ 와 $f_2(x)=x^2$ 의 내적 $(f_1,f_2)$ 를 구하고, 두 함수가 이 구간에서 직교하는지 판별하시오.",
   "hint": "직교는 구간에 따라 달라져요. $(f_1,f_2)=\\int_0^1x\\cdot x^2\\,dx$ 가 $0$ 인지 봐요.",
   "ans": "$(f_1,f_2)=\\dfrac14\\ne0$ → 직교하지 않아요.",
   "sol": [
    "$(f_1,f_2)=\\int_0^1x^3\\,dx=\\frac14$",
    "내적이 $0$ 이 아니므로 $[0,1]$ 에서는 직교하지 않아요. (대칭 구간 $[-2,2]$ 에서는 기함수라 $0$ 이었던 것과 비교)"
   ]
  },
  {
   "id": "F1-34",
   "lv": 1,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 기본 공식 · 새 문제",
   "q": "직교집합 $\\left\\{\\sin\\dfrac{n\\pi x}{2}\\right\\}_{n=1}^\\infty$ (구간 $[0,2]$) 의 노름 $\\left\\|\\sin\\dfrac{n\\pi x}{2}\\right\\|$ 를 구하시오.",
   "hint": "$\\sin^2\\theta=\\frac{1-\\cos2\\theta}{2}$ 로 바꿔 $0$ 부터 $2$ 까지 적분해요.",
   "ans": "$\\left\\|\\sin\\dfrac{n\\pi x}{2}\\right\\|=1$",
   "sol": [
    "$\\left\\|\\sin\\frac{n\\pi x}2\\right\\|^2=\\int_0^2\\frac{1-\\cos n\\pi x}{2}\\,dx=1-\\left[\\frac{\\sin n\\pi x}{2n\\pi}\\right]_0^2=1$",
    "노름이 $1$ 이라 이 집합은 그대로 정규직교집합이에요."
   ]
  },
  {
   "id": "F1-35",
   "lv": 1,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 연습문제 유형 · 새 문제",
   "q": "구간 $[0,2]$ 에서 $f_1(x)=e^x$ 와 $f_2(x)=xe^{-x}-e^{-x}$ 가 직교함을 보이시오.",
   "hint": "곱하면 지수함수가 약분돼요: $e^x(xe^{-x}-e^{-x})=x-1$.",
   "ans": "$(f_1,f_2)=\\displaystyle\\int_0^2(x-1)\\,dx=0$",
   "sol": [
    "$f_1f_2=e^x\\cdot e^{-x}(x-1)=x-1$",
    "$(f_1,f_2)=\\int_0^2(x-1)\\,dx=\\left[\\frac{x^2}{2}-x\\right]_0^2=2-2=0$ → 직교"
   ]
  },
  {
   "id": "F1-36",
   "lv": 1,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 기본 공식 · 새 문제",
   "q": "$\\{\\sin nx\\}_{n=1}^\\infty$ 은 구간 $[0,\\pi]$ 에서 직교집합이다. $f(x)=x$ 를 $f(x)=\\sum c_n\\sin nx$ 로 전개할 때 일반화된 푸리에 계수 $c_1,\\ c_2$ 를 구하시오.",
   "hint": "$c_n=\\dfrac{(f,\\phi_n)}{\\|\\phi_n\\|^2}=\\dfrac{\\int_0^\\pi x\\sin nx\\,dx}{\\int_0^\\pi\\sin^2nx\\,dx}$, 분모는 $\\frac\\pi2$ 예요.",
   "ans": "$c_1=2$, $\\ c_2=-1$",
   "sol": [
    "$\\|\\sin nx\\|^2=\\frac\\pi2$",
    "$\\int_0^\\pi x\\sin x\\,dx=\\left[-x\\cos x+\\sin x\\right]_0^\\pi=\\pi$ → $c_1=\\frac{\\pi}{\\pi/2}=2$",
    "$\\int_0^\\pi x\\sin2x\\,dx=\\left[-\\frac{x\\cos2x}{2}+\\frac{\\sin2x}{4}\\right]_0^\\pi=-\\frac\\pi2$ → $c_2=-1$"
   ]
  },
  {
   "id": "F1-37",
   "lv": 1,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 기본 공식 · 새 문제",
   "q": "$f(x)=|x|\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하시오.",
   "hint": "우함수라 $b_n=0$ 이에요. $a_0=\\frac2\\pi\\int_0^\\pi x\\,dx$, $a_n=\\frac2\\pi\\int_0^\\pi x\\cos nx\\,dx$.",
   "ans": "$|x|\\sim\\dfrac\\pi2+\\dfrac2\\pi\\sum_{n=1}^\\infty\\dfrac{(-1)^n-1}{n^2}\\cos nx$",
   "sol": [
    "우함수 → $b_n=0$, $\\ a_0=\\frac2\\pi\\int_0^\\pi x\\,dx=\\pi$ → 상수항 $\\frac\\pi2$",
    "$a_n=\\frac2\\pi\\left(\\left[\\frac{x\\sin nx}{n}\\right]_0^\\pi+\\left[\\frac{\\cos nx}{n^2}\\right]_0^\\pi\\right)=\\frac{2((-1)^n-1)}{\\pi n^2}$ (짝수 $n$ 은 $0$, 홀수 $n$ 은 $-\\frac{4}{\\pi n^2}$)"
   ]
  },
  {
   "id": "F1-38",
   "lv": 1,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 기본 공식 · 새 문제",
   "q": "$f(x)=\\begin{cases}-1,&amp;-\\pi\\lt x\\lt 0\\\\1,&amp;0\\lt x\\lt \\pi\\end{cases}$ 의 푸리에 급수를 구하시오.",
   "hint": "기함수라 $a_0=a_n=0$, $\\ b_n=\\frac2\\pi\\int_0^\\pi\\sin nx\\,dx$ 예요.",
   "ans": "$f(x)\\sim\\dfrac2\\pi\\sum_{n=1}^\\infty\\dfrac{1-(-1)^n}{n}\\sin nx=\\dfrac4\\pi\\left(\\sin x+\\dfrac{\\sin3x}{3}+\\dfrac{\\sin5x}{5}+\\cdots\\right)$",
   "sol": [
    "기함수 → $a_0=a_n=0$",
    "$b_n=\\frac2\\pi\\int_0^\\pi\\sin nx\\,dx=\\frac2\\pi\\cdot\\frac{1-\\cos n\\pi}{n}=\\frac{2(1-(-1)^n)}{n\\pi}$",
    "짝수 $n$ 은 $0$, 홀수 $n$ 은 $\\frac{4}{n\\pi}$"
   ]
  },
  {
   "id": "F1-39",
   "lv": 1,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 기본 공식 · 새 문제",
   "q": "$f(x)=\\begin{cases}0,&amp;-\\pi\\lt x\\lt 0\\\\x,&amp;0\\le x\\lt \\pi\\end{cases}$ 의 푸리에 계수 $a_0$ 과 $b_n$ 을 구하시오.",
   "hint": "대칭이 없으니 정의대로: $a_0=\\frac1\\pi\\int_{-\\pi}^{\\pi}f\\,dx$, $b_n=\\frac1\\pi\\int_{-\\pi}^{\\pi}f\\sin nx\\,dx$. $f=0$ 인 구간은 빼요.",
   "ans": "$a_0=\\dfrac\\pi2$, $\\ b_n=\\dfrac{(-1)^{n+1}}{n}$",
   "sol": [
    "$a_0=\\frac1\\pi\\int_0^\\pi x\\,dx=\\frac\\pi2$",
    "$b_n=\\frac1\\pi\\int_0^\\pi x\\sin nx\\,dx=\\frac1\\pi\\left[-\\frac{x\\cos nx}{n}+\\frac{\\sin nx}{n^2}\\right]_0^\\pi=-\\frac{\\cos n\\pi}{n}=\\frac{(-1)^{n+1}}{n}$"
   ]
  },
  {
   "id": "F1-40",
   "lv": 1,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 수렴 정리 · 새 문제",
   "q": "$f(x)=\\begin{cases}-2,&amp;-\\pi\\lt x\\lt 0\\\\x^2,&amp;0\\le x\\lt \\pi\\end{cases}$ 의 푸리에 급수가 (a) $x=0$, (b) $x=\\pi$ 에서 수렴하는 값을 각각 구하시오.",
   "hint": "불연속점에서는 $\\frac{f(x+)+f(x-)}{2}$ 로 수렴해요. 끝점 $x=\\pi$ 에서는 주기 확장한 함수의 $f(\\pi-)$ 와 $f(-\\pi+)$ 의 평균이에요.",
   "ans": "(a) $-1$&emsp;(b) $\\dfrac{\\pi^2-2}{2}$",
   "sol": [
    "(a) $f(0-)=-2$, $f(0+)=0$ → $\\frac{-2+0}{2}=-1$",
    "(b) $f(\\pi-)=\\pi^2$, 주기 확장에서 $f(\\pi+)=f(-\\pi+)=-2$ → $\\frac{\\pi^2-2}{2}$"
   ]
  },
  {
   "id": "F1-41",
   "lv": 1,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 기본 공식 · 새 문제",
   "q": "$f(x)=3+2\\cos x-5\\sin4x\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 계수 $a_0,\\ a_1,\\ b_4$ 를 구하고, 나머지 계수의 값을 쓰시오.",
   "hint": "이미 삼각급수 꼴이에요. 직교성 때문에 계수를 그대로 읽으면 돼요. 상수항은 $\\frac{a_0}{2}$ 라는 점만 조심해요.",
   "ans": "$a_0=6$, $\\ a_1=2$, $\\ b_4=-5$, 나머지는 모두 $0$",
   "sol": [
    "$f(x)=\\frac{a_0}{2}+\\sum(a_n\\cos nx+b_n\\sin nx)$ 와 비교하면 $\\frac{a_0}2=3$ → $a_0=6$",
    "$\\cos x$ 의 계수 $a_1=2$, $\\ \\sin4x$ 의 계수 $b_4=-5$, 그 밖의 $a_n,\\ b_n$ 은 직교성에 의해 $0$"
   ]
  },
  {
   "id": "F1-42",
   "lv": 1,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 기본 공식 · 새 문제",
   "q": "$f(x)=x\\ (-3\\lt x\\lt 3)$ 의 푸리에 급수를 구하시오. ($p=3$)",
   "hint": "기함수라 $b_n=\\frac2p\\int_0^pf(x)\\sin\\frac{n\\pi x}{p}\\,dx$ 만 구해요. $p=3$ 이에요.",
   "ans": "$x\\sim\\dfrac6\\pi\\sum_{n=1}^\\infty\\dfrac{(-1)^{n+1}}{n}\\sin\\dfrac{n\\pi x}{3}$",
   "sol": [
    "기함수 → $a_0=a_n=0$",
    "$b_n=\\frac23\\int_0^3x\\sin\\frac{n\\pi x}{3}\\,dx=\\frac23\\left(\\left[-\\frac{3x}{n\\pi}\\cos\\frac{n\\pi x}{3}\\right]_0^3+\\left[\\frac{9}{n^2\\pi^2}\\sin\\frac{n\\pi x}{3}\\right]_0^3\\right)=\\frac23\\cdot\\left(-\\frac{9\\cos n\\pi}{n\\pi}\\right)=\\frac{6(-1)^{n+1}}{n\\pi}$"
   ]
  },
  {
   "id": "F1-43",
   "lv": 1,
   "ch": 12,
   "sec": "12.3",
   "type": "12-fs",
   "src": "Zill 12.3 기본 공식 · 새 문제",
   "q": "다음 함수가 우함수인지, 기함수인지, 둘 다 아닌지 판별하고, 구간 $(-\\pi,\\pi)$ 의 푸리에 급수에서 $0$ 이 되는 계수를 쓰시오.<br>(a) $x^3-2x$&emsp;(b) $x\\sin x$&emsp;(c) $e^x$",
   "hint": "$f(-x)$ 를 계산해 $f(x)$ 또는 $-f(x)$ 와 비교해요. 우함수는 $b_n=0$, 기함수는 $a_0=a_n=0$.",
   "ans": "(a) 기함수 → $a_0=a_n=0$&emsp;(b) 우함수 → $b_n=0$&emsp;(c) 둘 다 아님 → 자동으로 $0$ 인 계수 없음",
   "sol": [
    "(a) $(-x)^3-2(-x)=-(x^3-2x)$ → 기함수",
    "(b) $(-x)\\sin(-x)=x\\sin x$ → 우함수 (기함수 × 기함수)",
    "(c) $e^{-x}$ 는 $e^x$ 도 $-e^x$ 도 아님 → 둘 다 아님"
   ]
  },
  {
   "id": "F1-44",
   "lv": 1,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 기본 공식 · 새 문제",
   "q": "$f(x)=1\\ (0\\lt x\\lt \\pi)$ 을 푸리에 사인 급수로 전개하시오.",
   "hint": "기함수로 확장해요: $b_n=\\frac2\\pi\\int_0^\\pi1\\cdot\\sin nx\\,dx$.",
   "ans": "$1\\sim\\dfrac2\\pi\\sum_{n=1}^\\infty\\dfrac{1-(-1)^n}{n}\\sin nx=\\dfrac4\\pi\\sum_{k=1}^\\infty\\dfrac{\\sin(2k-1)x}{2k-1}$",
   "sol": [
    "$b_n=\\frac2\\pi\\int_0^\\pi\\sin nx\\,dx=\\frac2\\pi\\left[-\\frac{\\cos nx}{n}\\right]_0^\\pi=\\frac{2(1-(-1)^n)}{n\\pi}$",
    "홀수 $n=2k-1$ 만 남아 $\\frac4\\pi\\sum\\frac{\\sin(2k-1)x}{2k-1}$"
   ]
  },
  {
   "id": "F1-45",
   "lv": 1,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 기본 공식 · 새 문제",
   "q": "$f(x)=x\\ (0\\lt x\\lt 1)$ 을 푸리에 사인 급수로 전개하시오.",
   "hint": "$L=1$: $b_n=\\frac2L\\int_0^Lf(x)\\sin\\frac{n\\pi x}{L}\\,dx=2\\int_0^1x\\sin n\\pi x\\,dx$.",
   "ans": "$x\\sim\\dfrac2\\pi\\sum_{n=1}^\\infty\\dfrac{(-1)^{n+1}}{n}\\sin n\\pi x$",
   "sol": [
    "$b_n=2\\left[-\\frac{x\\cos n\\pi x}{n\\pi}\\right]_0^1+\\frac{2}{n\\pi}\\int_0^1\\cos n\\pi x\\,dx=-\\frac{2\\cos n\\pi}{n\\pi}+0$",
    "$b_n=\\frac{2(-1)^{n+1}}{n\\pi}$"
   ]
  },
  {
   "id": "F1-46",
   "lv": 1,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 기본 공식 · 새 문제",
   "q": "$f(x)=1\\ (0\\lt x\\lt 1)$ 을 푸리에 코사인 급수로 전개하시오.",
   "hint": "우함수로 확장하면 상수함수 $1$ 그대로예요. $a_0=2\\int_0^11\\,dx$, $a_n=2\\int_0^1\\cos n\\pi x\\,dx$ 를 확인해요.",
   "ans": "$a_0=2,\\ a_n=0$ → 코사인 급수는 상수항 하나, $f(x)=1$",
   "sol": [
    "$a_0=2\\int_0^1dx=2$ → 상수항 $\\frac{a_0}{2}=1$",
    "$a_n=2\\int_0^1\\cos n\\pi x\\,dx=\\frac{2\\sin n\\pi}{n\\pi}=0$",
    "같은 함수라도 사인 급수(기함수 확장)는 항이 무한히 많고, 코사인 급수(우함수 확장)는 $1$ 한 항이에요."
   ]
  },
  {
   "id": "F1-47",
   "lv": 1,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 기본 공식 · 새 문제",
   "q": "$f(x)=1-x\\ (0\\lt x\\lt 1)$ 을 푸리에 코사인 급수로 전개하시오.",
   "hint": "$a_0=2\\int_0^1(1-x)\\,dx$, $\\ a_n=2\\int_0^1(1-x)\\cos n\\pi x\\,dx$ 를 부분적분해요.",
   "ans": "$1-x\\sim\\dfrac12+\\dfrac{2}{\\pi^2}\\sum_{n=1}^\\infty\\dfrac{1-(-1)^n}{n^2}\\cos n\\pi x$",
   "sol": [
    "$a_0=2\\int_0^1(1-x)\\,dx=1$ → 상수항 $\\frac12$",
    "$a_n=2\\left[\\frac{(1-x)\\sin n\\pi x}{n\\pi}\\right]_0^1+\\frac{2}{n\\pi}\\int_0^1\\sin n\\pi x\\,dx=\\frac{2(1-\\cos n\\pi)}{n^2\\pi^2}=\\frac{2(1-(-1)^n)}{n^2\\pi^2}$"
   ]
  },
  {
   "id": "F1-48",
   "lv": 1,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 기본 공식 · 새 문제",
   "q": "$f(x)=\\sin x\\ (0\\lt x\\lt \\pi)$ 를 푸리에 코사인 급수로 전개할 때 계수 $a_0$ 과 $a_1$ 을 구하시오.",
   "hint": "$a_n=\\frac2\\pi\\int_0^\\pi\\sin x\\cos nx\\,dx$. $n=1$ 은 $\\sin x\\cos x=\\frac12\\sin2x$ 로 따로 계산해요.",
   "ans": "$a_0=\\dfrac4\\pi$, $\\ a_1=0$",
   "sol": [
    "$a_0=\\frac2\\pi\\int_0^\\pi\\sin x\\,dx=\\frac2\\pi\\cdot2=\\frac4\\pi$",
    "$a_1=\\frac2\\pi\\int_0^\\pi\\sin x\\cos x\\,dx=\\frac1\\pi\\int_0^\\pi\\sin2x\\,dx=0$"
   ]
  },
  {
   "id": "F1-49",
   "lv": 1,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 기본 공식 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;|x|\\lt 3\\\\0,&amp;|x|>3\\end{cases}$ 의 푸리에 적분 표현을 구하시오.",
   "hint": "우함수라 $B(\\alpha)=0$. $A(\\alpha)=\\int_{-\\infty}^\\infty f(x)\\cos\\alpha x\\,dx=\\int_{-3}^{3}\\cos\\alpha x\\,dx$ 예요.",
   "ans": "$f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\sin3\\alpha\\cos\\alpha x}{\\alpha}\\,d\\alpha$",
   "sol": [
    "$A(\\alpha)=\\int_{-3}^3\\cos\\alpha x\\,dx=\\frac{2\\sin3\\alpha}{\\alpha}$, $\\ B(\\alpha)=\\int_{-3}^3\\sin\\alpha x\\,dx=0$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha=\\frac2\\pi\\int_0^\\infty\\frac{\\sin3\\alpha\\cos\\alpha x}{\\alpha}\\,d\\alpha$"
   ]
  },
  {
   "id": "F1-50",
   "lv": 1,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 기본 공식 · 새 문제",
   "q": "$f(x)=\\begin{cases}0,&amp;x\\lt 0\\\\e^{-2x},&amp;x>0\\end{cases}$ 의 푸리에 적분 계수 $A(\\alpha)$, $B(\\alpha)$ 를 구하시오.",
   "hint": "$A(\\alpha)=\\int_0^\\infty e^{-2x}\\cos\\alpha x\\,dx=\\frac{a}{a^2+\\alpha^2}$, $\\ B(\\alpha)=\\int_0^\\infty e^{-2x}\\sin\\alpha x\\,dx=\\frac{\\alpha}{a^2+\\alpha^2}$ ($a=2$).",
   "ans": "$A(\\alpha)=\\dfrac{2}{4+\\alpha^2}$, $\\ B(\\alpha)=\\dfrac{\\alpha}{4+\\alpha^2}$",
   "sol": [
    "$x\\lt 0$ 에서 $f=0$ 이라 적분은 $0$ 부터예요.",
    "$A(\\alpha)=\\int_0^\\infty e^{-2x}\\cos\\alpha x\\,dx=\\frac{2}{4+\\alpha^2}$",
    "$B(\\alpha)=\\int_0^\\infty e^{-2x}\\sin\\alpha x\\,dx=\\frac{\\alpha}{4+\\alpha^2}$ → $f(x)=\\frac1\\pi\\int_0^\\infty\\frac{2\\cos\\alpha x+\\alpha\\sin\\alpha x}{4+\\alpha^2}\\,d\\alpha$"
   ]
  },
  {
   "id": "F1-51",
   "lv": 1,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 기본 공식 · 새 문제",
   "q": "$f(x)=e^{-2x}\\ (x>0)$ 의 푸리에 사인 적분 표현을 구하시오.",
   "hint": "사인 적분: $f(x)=\\frac2\\pi\\int_0^\\infty B(\\alpha)\\sin\\alpha x\\,d\\alpha$, $\\ B(\\alpha)=\\int_0^\\infty f(x)\\sin\\alpha x\\,dx$.",
   "ans": "$e^{-2x}=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{4+\\alpha^2}\\,d\\alpha\\ \\ (x>0)$",
   "sol": [
    "$B(\\alpha)=\\int_0^\\infty e^{-2x}\\sin\\alpha x\\,dx=\\frac{\\alpha}{4+\\alpha^2}$",
    "$f(x)=\\frac2\\pi\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{4+\\alpha^2}\\,d\\alpha$ (기함수 확장이라 $x=0$ 에서는 $0$ 으로 수렴)"
   ]
  },
  {
   "id": "F1-52",
   "lv": 1,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 기본 공식 · 새 문제",
   "q": "$f(x)=e^{-3x}\\ (x>0)$ 의 푸리에 코사인 적분 표현을 구하시오.",
   "hint": "코사인 적분: $f(x)=\\frac2\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha$, $\\ A(\\alpha)=\\int_0^\\infty f(x)\\cos\\alpha x\\,dx$.",
   "ans": "$e^{-3x}=\\dfrac6\\pi\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha x}{9+\\alpha^2}\\,d\\alpha\\ \\ (x>0)$",
   "sol": [
    "$A(\\alpha)=\\int_0^\\infty e^{-3x}\\cos\\alpha x\\,dx=\\frac{3}{9+\\alpha^2}$",
    "$f(x)=\\frac2\\pi\\int_0^\\infty\\frac{3\\cos\\alpha x}{9+\\alpha^2}\\,d\\alpha=\\frac6\\pi\\int_0^\\infty\\frac{\\cos\\alpha x}{9+\\alpha^2}\\,d\\alpha$"
   ]
  },
  {
   "id": "F1-53",
   "lv": 1,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 기본 공식 · 새 문제",
   "q": "$f(x)=\\begin{cases}x,&amp;0\\lt x\\lt 1\\\\0,&amp;x>1\\end{cases}$ 의 푸리에 사인 적분 표현을 구하시오.",
   "hint": "$B(\\alpha)=\\int_0^1x\\sin\\alpha x\\,dx$ 를 부분적분해요.",
   "ans": "$f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\sin\\alpha-\\alpha\\cos\\alpha}{\\alpha^2}\\sin\\alpha x\\,d\\alpha$",
   "sol": [
    "$B(\\alpha)=\\left[-\\frac{x\\cos\\alpha x}{\\alpha}\\right]_0^1+\\frac1\\alpha\\int_0^1\\cos\\alpha x\\,dx=-\\frac{\\cos\\alpha}{\\alpha}+\\frac{\\sin\\alpha}{\\alpha^2}=\\frac{\\sin\\alpha-\\alpha\\cos\\alpha}{\\alpha^2}$",
    "$f(x)=\\frac2\\pi\\int_0^\\infty B(\\alpha)\\sin\\alpha x\\,d\\alpha$"
   ]
  },
  {
   "id": "F1-54",
   "lv": 1,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 수렴 정리 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;|x|\\lt 3\\\\0,&amp;|x|>3\\end{cases}$ 의 푸리에 적분 $\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\sin3\\alpha\\cos\\alpha x}{\\alpha}\\,d\\alpha$ 가 $x=0$, $x=3$, $x=5$ 에서 수렴하는 값을 각각 쓰시오.",
   "hint": "연속인 점에서는 $f(x)$, 불연속점에서는 좌·우극한의 평균 $\\frac{f(x+)+f(x-)}{2}$ 로 수렴해요.",
   "ans": "$x=0$: $1$,&emsp;$x=3$: $\\dfrac12$,&emsp;$x=5$: $0$",
   "sol": [
    "$x=0$ 과 $x=5$ 는 연속인 점 → 각각 $f(0)=1$, $f(5)=0$",
    "$x=3$ 은 불연속점 → $\\frac{f(3-)+f(3+)}{2}=\\frac{1+0}{2}=\\frac12$"
   ]
  },
  {
   "id": "F1-55",
   "lv": 1,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 기본 공식 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;0\\lt x\\lt 1\\\\0,&amp;x\\lt 0\\ \\text{또는}\\ x>1\\end{cases}$ 의 푸리에 적분 표현을 구하시오.",
   "hint": "대칭이 없으니 $A(\\alpha)=\\int_0^1\\cos\\alpha x\\,dx$, $B(\\alpha)=\\int_0^1\\sin\\alpha x\\,dx$ 를 둘 다 구해요.",
   "ans": "$f(x)=\\dfrac1\\pi\\displaystyle\\int_0^\\infty\\frac{\\sin\\alpha\\cos\\alpha x+(1-\\cos\\alpha)\\sin\\alpha x}{\\alpha}\\,d\\alpha$",
   "sol": [
    "$A(\\alpha)=\\int_0^1\\cos\\alpha x\\,dx=\\frac{\\sin\\alpha}{\\alpha}$, $\\ B(\\alpha)=\\int_0^1\\sin\\alpha x\\,dx=\\frac{1-\\cos\\alpha}{\\alpha}$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty\\left[A(\\alpha)\\cos\\alpha x+B(\\alpha)\\sin\\alpha x\\right]d\\alpha$ 에 대입"
   ]
  },
  {
   "id": "F1-56",
   "lv": 1,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 기본 공식 · 새 문제",
   "q": "$e^{-|x|}=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha x}{1+\\alpha^2}\\,d\\alpha$ 임을 이용해 $\\displaystyle\\int_0^\\infty\\frac{\\cos2\\alpha}{1+\\alpha^2}\\,d\\alpha$ 를 구하시오.",
   "hint": "주어진 식에 $x=2$ 를 넣고 양변에 $\\frac\\pi2$ 를 곱해요.",
   "ans": "$\\dfrac{\\pi}{2e^2}$",
   "sol": [
    "$x=2$: $e^{-2}=\\frac2\\pi\\int_0^\\infty\\frac{\\cos2\\alpha}{1+\\alpha^2}\\,d\\alpha$",
    "$\\int_0^\\infty\\frac{\\cos2\\alpha}{1+\\alpha^2}\\,d\\alpha=\\frac\\pi2e^{-2}=\\frac{\\pi}{2e^2}$"
   ]
  },
  {
   "id": "F1-57",
   "lv": 1,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 기본 공식 · 새 문제",
   "q": "$f(x)=e^{-2x}\\ (x>0)$ 의 푸리에 코사인 변환 $\\mathcal F_c\\{f(x)\\}$ 를 구하시오.",
   "hint": "$\\mathcal F_c\\{f\\}=\\int_0^\\infty f(x)\\cos\\alpha x\\,dx$, $\\ \\int_0^\\infty e^{-ax}\\cos\\alpha x\\,dx=\\frac{a}{a^2+\\alpha^2}$.",
   "ans": "$\\mathcal F_c\\{e^{-2x}\\}=\\dfrac{2}{\\alpha^2+4}$",
   "sol": [
    "$\\mathcal F_c\\{e^{-2x}\\}=\\int_0^\\infty e^{-2x}\\cos\\alpha x\\,dx$",
    "공식에 $a=2$: $\\frac{2}{4+\\alpha^2}$"
   ]
  },
  {
   "id": "F1-58",
   "lv": 1,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 기본 공식 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;0\\lt x\\lt 1\\\\0,&amp;x>1\\end{cases}$ 의 푸리에 사인 변환 $\\mathcal F_s\\{f(x)\\}$ 를 구하시오.",
   "hint": "$f=0$ 인 구간은 빼고 $\\int_0^1\\sin\\alpha x\\,dx$ 만 계산해요.",
   "ans": "$\\mathcal F_s\\{f\\}=\\dfrac{1-\\cos\\alpha}{\\alpha}$",
   "sol": [
    "$\\mathcal F_s\\{f\\}=\\int_0^1\\sin\\alpha x\\,dx=\\left[-\\frac{\\cos\\alpha x}{\\alpha}\\right]_0^1=\\frac{1-\\cos\\alpha}{\\alpha}$"
   ]
  },
  {
   "id": "F1-59",
   "lv": 1,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 기본 공식 · 새 문제",
   "q": "교재 정의 $\\mathcal F\\{f(x)\\}=\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}\\,dx$ 로 $f(x)=\\begin{cases}1,&amp;|x|\\lt 1\\\\0,&amp;|x|>1\\end{cases}$ 의 푸리에 변환을 구하시오.",
   "hint": "$\\int_{-1}^{1}e^{i\\alpha x}\\,dx$ 를 그대로 적분하거나, $e^{i\\alpha x}=\\cos\\alpha x+i\\sin\\alpha x$ 로 나눠 우함수 부분만 남겨요.",
   "ans": "$\\mathcal F\\{f\\}=\\dfrac{2\\sin\\alpha}{\\alpha}$",
   "sol": [
    "$\\mathcal F\\{f\\}=\\int_{-1}^1e^{i\\alpha x}\\,dx=\\left[\\frac{e^{i\\alpha x}}{i\\alpha}\\right]_{-1}^{1}=\\frac{e^{i\\alpha}-e^{-i\\alpha}}{i\\alpha}$",
    "$e^{i\\alpha}-e^{-i\\alpha}=2i\\sin\\alpha$ → $\\frac{2\\sin\\alpha}{\\alpha}$"
   ]
  },
  {
   "id": "F1-60",
   "lv": 1,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 기본 공식 · 새 문제",
   "q": "교재 정의 $\\mathcal F\\{f(x)\\}=\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}\\,dx$ 로 $f(x)=\\begin{cases}0,&amp;x\\lt 0\\\\e^{-x},&amp;x>0\\end{cases}$ 의 푸리에 변환을 구하시오.",
   "hint": "$\\int_0^\\infty e^{-x}e^{i\\alpha x}\\,dx=\\int_0^\\infty e^{-(1-i\\alpha)x}\\,dx$ 를 지수함수 적분으로 계산해요.",
   "ans": "$\\mathcal F\\{f\\}=\\dfrac{1}{1-i\\alpha}=\\dfrac{1+i\\alpha}{1+\\alpha^2}$",
   "sol": [
    "$\\mathcal F\\{f\\}=\\int_0^\\infty e^{-(1-i\\alpha)x}\\,dx=\\left[-\\frac{e^{-(1-i\\alpha)x}}{1-i\\alpha}\\right]_0^\\infty=\\frac{1}{1-i\\alpha}$ ($|e^{-(1-i\\alpha)x}|=e^{-x}\\to0$)",
    "분모의 켤레를 곱하면 $\\frac{1+i\\alpha}{1+\\alpha^2}$"
   ]
  },
  {
   "id": "F1-61",
   "lv": 1,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 기본 공식 · 새 문제",
   "q": "$x>0$ 에서 정의된 함수에 대하여 (a) $\\mathcal F_c\\{f(x)\\}=\\dfrac{3}{\\alpha^2+9}$ 인 $f(x)$ 와 (b) $\\mathcal F_s\\{g(x)\\}=\\dfrac{\\alpha}{\\alpha^2+16}$ 인 $g(x)$ 를 구하시오.",
   "hint": "$\\mathcal F_c\\{e^{-ax}\\}=\\frac{a}{a^2+\\alpha^2}$, $\\ \\mathcal F_s\\{e^{-ax}\\}=\\frac{\\alpha}{a^2+\\alpha^2}$ 와 모양을 맞춰 $a$ 를 읽어요.",
   "ans": "(a) $f(x)=e^{-3x}$&emsp;(b) $g(x)=e^{-4x}$",
   "sol": [
    "(a) $\\frac{3}{\\alpha^2+9}=\\frac{a}{a^2+\\alpha^2}$ 에서 $a=3$ → $f(x)=e^{-3x}$",
    "(b) $\\frac{\\alpha}{\\alpha^2+16}=\\frac{\\alpha}{a^2+\\alpha^2}$ 에서 $a=4$ → $g(x)=e^{-4x}$"
   ]
  },
  {
   "id": "F1-62",
   "lv": 1,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 기본 공식 · 새 문제",
   "q": "푸리에 코사인 변환의 선형성을 이용해 $\\mathcal F_c\\{2e^{-x}-3e^{-2x}\\}$ 를 구하시오. ($x>0$)",
   "hint": "$\\mathcal F_c\\{c_1f+c_2g\\}=c_1\\mathcal F_c\\{f\\}+c_2\\mathcal F_c\\{g\\}$, $\\ \\mathcal F_c\\{e^{-ax}\\}=\\frac{a}{a^2+\\alpha^2}$.",
   "ans": "$\\dfrac{2}{1+\\alpha^2}-\\dfrac{6}{4+\\alpha^2}$",
   "sol": [
    "$\\mathcal F_c\\{e^{-x}\\}=\\frac{1}{1+\\alpha^2}$, $\\ \\mathcal F_c\\{e^{-2x}\\}=\\frac{2}{4+\\alpha^2}$",
    "$2\\cdot\\frac{1}{1+\\alpha^2}-3\\cdot\\frac{2}{4+\\alpha^2}=\\frac{2}{1+\\alpha^2}-\\frac{6}{4+\\alpha^2}$"
   ]
  },
  {
   "id": "F1-63",
   "lv": 1,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 기본 공식 · 새 문제",
   "q": "$f(x)=\\begin{cases}x,&amp;0\\lt x\\lt 1\\\\0,&amp;x>1\\end{cases}$ 의 푸리에 코사인 변환 $\\mathcal F_c\\{f(x)\\}$ 를 구하시오.",
   "hint": "$\\int_0^1x\\cos\\alpha x\\,dx$ 를 부분적분해요 ($u=x$, $dv=\\cos\\alpha x\\,dx$).",
   "ans": "$\\mathcal F_c\\{f\\}=\\dfrac{\\alpha\\sin\\alpha+\\cos\\alpha-1}{\\alpha^2}$",
   "sol": [
    "$\\int_0^1x\\cos\\alpha x\\,dx=\\left[\\frac{x\\sin\\alpha x}{\\alpha}\\right]_0^1-\\frac1\\alpha\\int_0^1\\sin\\alpha x\\,dx$",
    "$=\\frac{\\sin\\alpha}{\\alpha}+\\left[\\frac{\\cos\\alpha x}{\\alpha^2}\\right]_0^1=\\frac{\\alpha\\sin\\alpha+\\cos\\alpha-1}{\\alpha^2}$"
   ]
  },
  {
   "id": "F1-64",
   "lv": 1,
   "ch": 17,
   "sec": "17.1",
   "type": "17-roots",
   "src": "Zill 17.1 기본 공식 · 새 문제",
   "q": "$z_1=2+3i$, $z_2=1-i$ 일 때 $z_1z_2$ 와 $\\dfrac{z_1}{z_2}$ 를 $a+bi$ 꼴로 구하시오.",
   "hint": "곱은 전개 후 $i^2=-1$. 나눗셈은 분모의 켤레 $1+i$ 를 분자·분모에 곱해요.",
   "ans": "$z_1z_2=5+i$, $\\ \\dfrac{z_1}{z_2}=-\\dfrac12+\\dfrac52i$",
   "sol": [
    "$z_1z_2=2-2i+3i-3i^2=5+i$",
    "$\\frac{z_1}{z_2}=\\frac{(2+3i)(1+i)}{(1-i)(1+i)}=\\frac{2+2i+3i-3}{2}=\\frac{-1+5i}{2}$"
   ]
  },
  {
   "id": "F1-65",
   "lv": 1,
   "ch": 17,
   "sec": "17.1",
   "type": "17-roots",
   "src": "Zill 17.1 기본 공식 · 새 문제",
   "q": "$z=3-4i$ 에 대하여 $|z|$, $\\bar z$, $\\dfrac1z$ 을 구하시오.",
   "hint": "$|z|=\\sqrt{x^2+y^2}$, $\\ \\frac1z=\\frac{\\bar z}{|z|^2}$ 예요.",
   "ans": "$|z|=5$, $\\ \\bar z=3+4i$, $\\ \\dfrac1z=\\dfrac{3+4i}{25}$",
   "sol": [
    "$|z|=\\sqrt{9+16}=5$, $\\ \\bar z=3+4i$",
    "$\\frac1z=\\frac{\\bar z}{z\\bar z}=\\frac{3+4i}{25}$"
   ]
  },
  {
   "id": "F1-66",
   "lv": 1,
   "ch": 17,
   "sec": "17.1",
   "type": "17-roots",
   "src": "Zill 17.1 기본 공식 · 새 문제",
   "q": "방정식 $z^2+2z+5=0$ 의 해를 구하시오.",
   "hint": "근의 공식을 쓰면 판별식이 음수예요. $\\sqrt{-16}=4i$ 로 계산해요.",
   "ans": "$z=-1\\pm2i$",
   "sol": [
    "$z=\\frac{-2\\pm\\sqrt{4-20}}{2}=\\frac{-2\\pm4i}{2}=-1\\pm2i$",
    "(완전제곱: $(z+1)^2=-4$ → $z+1=\\pm2i$)"
   ]
  },
  {
   "id": "F1-67",
   "lv": 1,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 기본 공식 · 새 문제",
   "q": "$z=-1+i$ 를 극형식 $r(\\cos\\theta+i\\sin\\theta)$ 로 나타내시오. (주편각 $-\\pi\\lt \\theta\\le\\pi$ 사용)",
   "hint": "$r=|z|$. 점 $(-1,1)$ 은 제2사분면이라 $\\tan^{-1}(-1)=-\\frac\\pi4$ 를 그대로 쓰면 안 돼요.",
   "ans": "$z=\\sqrt2\\left(\\cos\\dfrac{3\\pi}4+i\\sin\\dfrac{3\\pi}4\\right)$",
   "sol": [
    "$r=\\sqrt{(-1)^2+1^2}=\\sqrt2$",
    "제2사분면이므로 $\\operatorname{Arg}z=\\pi-\\frac\\pi4=\\frac{3\\pi}4$"
   ]
  },
  {
   "id": "F1-68",
   "lv": 1,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 기본 공식 · 새 문제",
   "q": "$(1-i)^8$ 을 극형식을 이용해 계산하시오.",
   "hint": "$1-i=\\sqrt2\\left(\\cos\\left(-\\frac\\pi4\\right)+i\\sin\\left(-\\frac\\pi4\\right)\\right)$ 에 드 무아브르 정리를 써요.",
   "ans": "$16$",
   "sol": [
    "$|1-i|=\\sqrt2$, $\\ \\operatorname{Arg}(1-i)=-\\frac\\pi4$",
    "$(1-i)^8=(\\sqrt2)^8\\left(\\cos(-2\\pi)+i\\sin(-2\\pi)\\right)=16$"
   ]
  },
  {
   "id": "F1-69",
   "lv": 1,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 기본 공식 · 새 문제",
   "q": "$8i$ 의 세제곱근을 모두 직교형식으로 구하시오.",
   "hint": "$8i=8\\left(\\cos\\frac\\pi2+i\\sin\\frac\\pi2\\right)$. $w_k=2\\left[\\cos\\frac{\\pi/2+2k\\pi}{3}+i\\sin\\frac{\\pi/2+2k\\pi}{3}\\right]$, $k=0,1,2$.",
   "ans": "$\\sqrt3+i,\\ \\ -\\sqrt3+i,\\ \\ -2i$",
   "sol": [
    "$k=0$: $2\\left(\\cos\\frac\\pi6+i\\sin\\frac\\pi6\\right)=\\sqrt3+i$",
    "$k=1$: $2\\left(\\cos\\frac{5\\pi}6+i\\sin\\frac{5\\pi}6\\right)=-\\sqrt3+i$",
    "$k=2$: $2\\left(\\cos\\frac{3\\pi}2+i\\sin\\frac{3\\pi}2\\right)=-2i$"
   ]
  },
  {
   "id": "F1-70",
   "lv": 1,
   "ch": 17,
   "sec": "17.3",
   "type": "17-roots",
   "src": "Zill 17.3 기본 공식 · 새 문제",
   "q": "$|z-i|=|z+i|$ 를 만족하는 점 $z=x+iy$ 의 자취를 구하시오.",
   "hint": "$z=x+iy$ 를 넣고 양변을 제곱해요. 기하적으로는 두 점 $i$, $-i$ 에서 같은 거리에 있는 점이에요.",
   "ans": "실수축 $y=0$",
   "sol": [
    "$x^2+(y-1)^2=x^2+(y+1)^2$ → $-2y=2y$ → $y=0$",
    "$i$ 와 $-i$ 를 잇는 선분의 수직이등분선, 곧 실수축이에요."
   ]
  },
  {
   "id": "F1-71",
   "lv": 1,
   "ch": 17,
   "sec": "17.4",
   "type": "17-cr",
   "src": "Zill 17.4 기본 공식 · 새 문제",
   "q": "$f(z)=z^2$ 을 $f=u(x,y)+iv(x,y)$ 꼴로 나타내고, $f(1+2i)$ 를 구하시오.",
   "hint": "$z=x+iy$ 를 넣어 전개한 뒤 실수부와 허수부를 나눠요.",
   "ans": "$u=x^2-y^2$, $\\ v=2xy$, $\\ f(1+2i)=-3+4i$",
   "sol": [
    "$(x+iy)^2=x^2-y^2+2ixy$ → $u=x^2-y^2$, $v=2xy$",
    "$x=1,\\ y=2$: $u=-3$, $v=4$ → $f(1+2i)=-3+4i$"
   ]
  },
  {
   "id": "F1-72",
   "lv": 1,
   "ch": 17,
   "sec": "17.4",
   "type": "17-cr",
   "src": "Zill 17.4 기본 공식 · 새 문제",
   "q": "$\\displaystyle\\lim_{z\\to i}\\frac{z^2+1}{z-i}$ 를 구하시오.",
   "hint": "$z^2+1=(z-i)(z+i)$ 로 인수분해해 약분해요.",
   "ans": "$2i$",
   "sol": [
    "$\\frac{z^2+1}{z-i}=\\frac{(z-i)(z+i)}{z-i}=z+i\\ (z\\ne i)$",
    "$\\lim_{z\\to i}(z+i)=2i$"
   ]
  },
  {
   "id": "F1-73",
   "lv": 1,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 기본 공식 · 새 문제",
   "q": "$f(z)=\\bar z=x-iy$ 가 어떤 점에서도 미분가능하지 않음을 코시-리만 방정식으로 보이시오.",
   "hint": "$u=x$, $v=-y$ 에서 $u_x$ 와 $v_y$ 를 비교해요.",
   "ans": "$u_x=1\\ne-1=v_y$ → 모든 점에서 C-R 방정식이 성립하지 않아 미분불가능(해석적인 점 없음)",
   "sol": [
    "$u=x$, $v=-y$ → $u_x=1$, $v_y=-1$",
    "$u_x=v_y$ 가 어떤 점에서도 성립하지 않으므로 $f$ 는 모든 점에서 미분불가능해요. (C-R 방정식은 미분가능의 필요조건)"
   ]
  },
  {
   "id": "F1-74",
   "lv": 1,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 기본 공식 · 새 문제",
   "q": "$f(z)=e^x\\cos y+ie^x\\sin y$ 가 모든 점에서 코시-리만 방정식을 만족함을 보이고 $f'(z)$ 를 구하시오.",
   "hint": "$u=e^x\\cos y$, $v=e^x\\sin y$. $f'(z)=u_x+iv_x$.",
   "ans": "$f'(z)=e^x\\cos y+ie^x\\sin y=e^z$",
   "sol": [
    "$u_x=e^x\\cos y=v_y$, $\\ u_y=-e^x\\sin y=-v_x$ → 모든 점에서 성립 (편도함수 연속 → 전해석함수)",
    "$f'(z)=u_x+iv_x=e^x\\cos y+ie^x\\sin y=f(z)=e^z$"
   ]
  },
  {
   "id": "F1-75",
   "lv": 1,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 기본 공식 · 새 문제",
   "q": "$f(z)=(x^2-y^2+2x)+i(2xy+2y)$ 가 해석적임을 보이고 $f'(z)$ 를 $z$ 의 식으로 구하시오.",
   "hint": "$u_x=v_y$, $u_y=-v_x$ 를 확인한 뒤 $f'(z)=u_x+iv_x$ 를 $x+iy$ 로 묶어요.",
   "ans": "$f'(z)=2z+2$ $\\ \\big(f(z)=z^2+2z\\big)$",
   "sol": [
    "$u_x=2x+2=v_y$, $\\ u_y=-2y=-v_x$ → 모든 점에서 C-R 성립, 편도함수 연속 → 해석적",
    "$f'(z)=u_x+iv_x=2x+2+2iy=2(x+iy)+2=2z+2$"
   ]
  },
  {
   "id": "F1-76",
   "lv": 1,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 기본 공식 · 새 문제",
   "q": "$u_1=x^2-y^2$ 과 $u_2=x^2+y^2$ 중 조화함수인 것을 고르고, 그 함수의 조화켤레함수 $v$ ($v(0,0)=0$) 를 구하시오.",
   "hint": "라플라스 방정식 $u_{xx}+u_{yy}=0$ 을 확인해요. 켤레는 $v_y=u_x$, $v_x=-u_y$ 로 구해요.",
   "ans": "$u_1$ 만 조화함수, $\\ v=2xy$",
   "sol": [
    "$u_1$: $u_{xx}+u_{yy}=2-2=0$ → 조화함수.&emsp;$u_2$: $2+2=4\\ne0$ → 조화함수 아님",
    "$v_y=u_x=2x$ → $v=2xy+h(x)$, $\\ v_x=2y+h'(x)=-u_y=2y$ → $h'=0$",
    "$v(0,0)=0$ → $v=2xy$ ($f=u+iv=z^2$)"
   ]
  },
  {
   "id": "F1-77",
   "lv": 1,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 기본 공식 · 새 문제",
   "q": "$u(x,y)=xy$ 의 조화켤레함수 $v(x,y)$ 를 구하시오. ($v(0,0)=0$)",
   "hint": "$v_y=u_x=y$ 를 $y$ 로 적분하고, $v_x=-u_y=-x$ 로 남은 $h(x)$ 를 정해요.",
   "ans": "$v=\\dfrac{y^2-x^2}{2}$ $\\ \\left(f(z)=-\\dfrac i2z^2\\right)$",
   "sol": [
    "$u_{xx}+u_{yy}=0$ → 조화함수",
    "$v=\\int y\\,dy=\\frac{y^2}{2}+h(x)$, $\\ v_x=h'(x)=-x$ → $h=-\\frac{x^2}{2}+C$",
    "$v(0,0)=0$ → $C=0$, $\\ v=\\frac{y^2-x^2}{2}$"
   ]
  },
  {
   "id": "F1-78",
   "lv": 1,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 기본 공식 · 새 문제",
   "q": "$e^{\\ln2+\\frac{\\pi}{3}i}$ 를 $a+bi$ 꼴로 나타내시오.",
   "hint": "$e^{x+iy}=e^x(\\cos y+i\\sin y)$ 예요.",
   "ans": "$1+\\sqrt3\\,i$",
   "sol": [
    "$e^{\\ln2}=2$ 이므로 $e^{\\ln2+\\frac\\pi3i}=2\\left(\\cos\\frac\\pi3+i\\sin\\frac\\pi3\\right)$",
    "$=2\\left(\\frac12+\\frac{\\sqrt3}2i\\right)=1+\\sqrt3\\,i$"
   ]
  },
  {
   "id": "F1-79",
   "lv": 1,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 기본 공식 · 숫자 바꾼 문제",
   "q": "로그의 주값 $\\operatorname{Ln}(-3)$ 와 $\\operatorname{Ln}(\\sqrt3-i)$ 를 구하시오.",
   "hint": "$\\operatorname{Ln}z=\\ln|z|+i\\operatorname{Arg}z$, $\\ -\\pi\\lt \\operatorname{Arg}z\\le\\pi$.",
   "ans": "$\\operatorname{Ln}(-3)=\\ln3+\\pi i$, $\\ \\operatorname{Ln}(\\sqrt3-i)=\\ln2-\\dfrac\\pi6i$",
   "sol": [
    "$|-3|=3$, $\\operatorname{Arg}(-3)=\\pi$ → $\\ln3+\\pi i$",
    "$|\\sqrt3-i|=2$, $\\operatorname{Arg}(\\sqrt3-i)=-\\frac\\pi6$ → $\\ln2-\\frac\\pi6i$"
   ]
  },
  {
   "id": "F1-80",
   "lv": 1,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 기본 공식 · 숫자 바꾼 문제",
   "q": "$\\ln(-i)$ 의 모든 값과 주값 $\\operatorname{Ln}(-i)$ 를 구하시오.",
   "hint": "$\\ln z=\\ln|z|+i(\\operatorname{Arg}z+2n\\pi)$. $|-i|=1$, $\\operatorname{Arg}(-i)=-\\frac\\pi2$.",
   "ans": "$\\ln(-i)=i\\left(-\\dfrac\\pi2+2n\\pi\\right)\\ (n\\in\\mathbb Z)$, $\\ \\operatorname{Ln}(-i)=-\\dfrac{\\pi}{2}i$",
   "sol": [
    "$\\ln|-i|=\\ln1=0$, $\\ \\arg(-i)=-\\frac\\pi2+2n\\pi$",
    "$\\ln(-i)=i\\left(-\\frac\\pi2+2n\\pi\\right)$, 주값은 $n=0$: $-\\frac\\pi2i$"
   ]
  },
  {
   "id": "F1-81",
   "lv": 1,
   "ch": 17,
   "sec": "17.7",
   "type": "17-trans",
   "src": "Zill 17.7 기본 공식 · 숫자 바꾼 문제",
   "q": "(a) $\\cos 2i$ 와 (b) $\\sin\\left(\\dfrac\\pi2+i\\ln3\\right)$ 의 값을 구하시오.",
   "hint": "$\\cos(iy)=\\cosh y$, $\\ \\sin(x+iy)=\\sin x\\cosh y+i\\cos x\\sinh y$, $\\ \\cosh(\\ln3)=\\frac{3+\\frac13}{2}$.",
   "ans": "(a) $\\cosh2=\\dfrac{e^2+e^{-2}}{2}$ $\\quad$ (b) $\\dfrac53$",
   "sol": [
    "(a) $\\cos 2i=\\frac{e^{i\\cdot 2i}+e^{-i\\cdot 2i}}{2}=\\frac{e^{-2}+e^2}{2}=\\cosh2$ (실수이고 $1$ 보다 커요)",
    "(b) $\\sin\\frac\\pi2\\cosh(\\ln3)+i\\cos\\frac\\pi2\\sinh(\\ln3)=\\cosh(\\ln3)=\\frac{3+1/3}{2}=\\frac53$"
   ]
  },
  {
   "id": "F1-82",
   "lv": 1,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 기본 공식 · 새 문제",
   "q": "$C$ 가 $0$ 에서 $1+i$ 까지의 선분일 때 $\\displaystyle\\int_C\\bar z\\,dz$ 를 구하시오.",
   "hint": "$z(t)=(1+i)t\\ (0\\le t\\le1)$ 로 매개화하면 $\\bar z=(1-i)t$, $dz=(1+i)\\,dt$ 예요.",
   "ans": "$1$",
   "sol": [
    "$z(t)=(1+i)t$, $\\ \\bar z=(1-i)t$, $\\ dz=(1+i)\\,dt$",
    "$\\int_C\\bar z\\,dz=\\int_0^1(1-i)(1+i)t\\,dt=\\int_0^12t\\,dt=1$"
   ]
  },
  {
   "id": "F1-83",
   "lv": 1,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 기본 공식 · 새 문제",
   "q": "$C$ 가 $0$ 에서 $2+i$ 까지의 선분일 때 $\\displaystyle\\int_C\\operatorname{Im}(z)\\,dz$ 를 구하시오.",
   "hint": "$z(t)=(2+i)t$ 로 두면 $\\operatorname{Im}z=t$, $dz=(2+i)\\,dt$.",
   "ans": "$1+\\dfrac i2$",
   "sol": [
    "$z(t)=(2+i)t\\ (0\\le t\\le1)$ → $\\operatorname{Im}z=t$, $dz=(2+i)\\,dt$",
    "$\\int_0^1t(2+i)\\,dt=\\frac{2+i}{2}=1+\\frac i2$"
   ]
  },
  {
   "id": "F1-84",
   "lv": 1,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 기본 공식 · 새 문제",
   "q": "양의 방향 원 $C:\\ |z|=2$ 를 $z(t)=2e^{it}\\ (0\\le t\\le2\\pi)$ 로 매개화하여 $\\displaystyle\\oint_C\\frac{dz}{z}$ 를 직접 계산하시오.",
   "hint": "$dz=2ie^{it}\\,dt$ 를 넣으면 피적분함수가 상수가 돼요.",
   "ans": "$2\\pi i$",
   "sol": [
    "$\\frac{dz}{z}=\\frac{2ie^{it}}{2e^{it}}\\,dt=i\\,dt$",
    "$\\oint_C\\frac{dz}{z}=\\int_0^{2\\pi}i\\,dt=2\\pi i$ (반지름과 무관)"
   ]
  },
  {
   "id": "F1-85",
   "lv": 1,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 기본 공식 · 새 문제",
   "q": "$C$ 가 $0$ 에서 $i$ 까지의 선분일 때 $\\displaystyle\\int_C|z|^2\\,dz$ 를 구하시오.",
   "hint": "$z(t)=it\\ (0\\le t\\le1)$ 이면 $|z|^2=t^2$, $dz=i\\,dt$.",
   "ans": "$\\dfrac i3$",
   "sol": [
    "$z(t)=it$ → $|z|^2=t^2$, $dz=i\\,dt$",
    "$\\int_0^1t^2\\cdot i\\,dt=\\frac i3$"
   ]
  },
  {
   "id": "F1-86",
   "lv": 1,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 기본 공식 · 새 문제",
   "q": "양의 방향 단위원 $C:\\ |z|=1$ 에 대하여 (a) $\\displaystyle\\oint_Cz^2\\,dz$ 와 (b) $\\displaystyle\\oint_C\\frac{dz}{z^2}$ 를 $z=e^{it}$ 로 매개화하여 구하시오.",
   "hint": "$z^n\\,dz=e^{int}\\cdot ie^{it}\\,dt=ie^{i(n+1)t}\\,dt$. $n+1\\ne0$ 이면 한 주기 적분은 $0$ 이에요.",
   "ans": "(a) $0$ $\\quad$ (b) $0$",
   "sol": [
    "(a) $\\int_0^{2\\pi}ie^{3it}\\,dt=\\left[\\frac{e^{3it}}{3}\\right]_0^{2\\pi}=0$",
    "(b) $\\int_0^{2\\pi}ie^{-it}\\,dt=\\left[-e^{-it}\\right]_0^{2\\pi}=0$",
    "$\\oint_{|z|=1}z^n\\,dz$ 는 $n=-1$ 일 때만 $2\\pi i$, 나머지 정수 $n$ 에서는 $0$ 이에요."
   ]
  },
  {
   "id": "F1-87",
   "lv": 1,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 기본 공식 · 새 문제",
   "q": "양의 방향 원 $|z|=1$ 에 대하여 $\\displaystyle\\oint\\frac{e^z}{z-3}\\,dz$ 를 구하시오.",
   "hint": "특이점 $z=3$ 이 원 안에 있는지 먼저 봐요.",
   "ans": "$0$",
   "sol": [
    "특이점은 $z=3$ 하나인데 $|3|>1$ 이라 원 밖이에요.",
    "원과 그 내부에서 해석적 → 코시-구르사 정리에 의해 $0$"
   ]
  },
  {
   "id": "F1-88",
   "lv": 1,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 기본 공식 · 새 문제",
   "q": "양의 방향 원 $|z|=1$ 에 대하여 $\\displaystyle\\oint\\frac{z}{z^2+4}\\,dz$ 를 구하시오.",
   "hint": "분모가 $0$ 인 점은 $z=\\pm2i$ 예요.",
   "ans": "$0$",
   "sol": [
    "$z^2+4=0$ → $z=\\pm2i$, $|\\pm2i|=2>1$ → 두 특이점 모두 원 밖",
    "코시-구르사 정리에 의해 $0$"
   ]
  },
  {
   "id": "F1-89",
   "lv": 1,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 경로 변형 · 새 문제",
   "q": "$C$ 가 꼭짓점 $\\pm3\\pm3i$ 인 정사각형(양의 방향)일 때 $\\displaystyle\\oint_C\\frac{dz}{z-1}$ 를 구하시오.",
   "hint": "$z=1$ 은 정사각형 안에 있어요. 경로를 $z=1$ 중심의 작은 원으로 바꿔도 값이 같아요(경로 변형 원리).",
   "ans": "$2\\pi i$",
   "sol": [
    "$\\frac{1}{z-1}$ 은 $z=1$ 을 뺀 곳에서 해석적 → $C$ 를 원 $|z-1|=1$ 로 변형해도 적분값이 같아요.",
    "$\\oint_{|z-1|=1}\\frac{dz}{z-1}=2\\pi i$"
   ]
  },
  {
   "id": "F1-90",
   "lv": 1,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 기본 공식 · 새 문제",
   "q": "$C$ 가 타원 $\\dfrac{x^2}{4}+y^2=1$ (양의 방향)일 때 $\\displaystyle\\oint_C\\left(z^3-2z+e^z\\right)dz$ 를 구하시오.",
   "hint": "다항식과 $e^z$ 는 모든 점에서 해석적이에요. 경로 모양은 상관없어요.",
   "ans": "$0$",
   "sol": [
    "$z^3-2z+e^z$ 는 전해석함수 → 어떤 단순닫힌경로에서도 코시-구르사 정리에 의해 $0$"
   ]
  },
  {
   "id": "F1-91",
   "lv": 1,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 기본 공식 · 새 문제",
   "q": "$1$ 에서 $i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\\displaystyle\\int_C2z\\,dz$ 를 구하시오.",
   "hint": "$2z$ 의 역도함수는 $z^2$ 이에요.",
   "ans": "$-2$",
   "sol": [
    "$2z$ 는 전해석함수 → $\\int_C2z\\,dz=\\left[z^2\\right]_1^i$",
    "$i^2-1^2=-1-1=-2$"
   ]
  },
  {
   "id": "F1-92",
   "lv": 1,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 기본 공식 · 새 문제",
   "q": "$0$ 에서 $i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\\displaystyle\\int_C\\sin z\\,dz$ 를 구하시오.",
   "hint": "역도함수는 $-\\cos z$, $\\ \\cos i=\\cosh1$ 이에요.",
   "ans": "$1-\\cosh1$",
   "sol": [
    "$\\int_C\\sin z\\,dz=\\left[-\\cos z\\right]_0^i=-\\cos i+\\cos0$",
    "$\\cos i=\\cosh1$ → $1-\\cosh1$"
   ]
  },
  {
   "id": "F1-93",
   "lv": 1,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 기본 공식 · 새 문제",
   "q": "$0$ 에서 $1+i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\\displaystyle\\int_C(2z+1)\\,dz$ 를 구하시오.",
   "hint": "역도함수 $z^2+z$ 의 끝점 값을 계산해요. $(1+i)^2=2i$.",
   "ans": "$1+3i$",
   "sol": [
    "$\\int_C(2z+1)\\,dz=\\left[z^2+z\\right]_0^{1+i}$",
    "$(1+i)^2+(1+i)=2i+1+i=1+3i$"
   ]
  },
  {
   "id": "F1-94",
   "lv": 1,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 기본 공식 · 새 문제",
   "q": "$C$ 가 $1$ 에서 $i$ 까지 가는, 원점을 지나지 않는 곡선일 때 $\\displaystyle\\int_C\\frac{dz}{z^2}$ 를 구하시오.",
   "hint": "$\\frac1{z^2}$ 은 $z\\ne0$ 에서 역도함수 $-\\frac1z$ 를 가져요. $\\frac1i=-i$.",
   "ans": "$1+i$",
   "sol": [
    "$z\\ne0$ 인 영역에서 $\\left(-\\frac1z\\right)'=\\frac1{z^2}$ → 원점을 피하는 한 경로에 무관",
    "$\\left[-\\frac1z\\right]_1^i=-\\frac1i+1=i+1$"
   ]
  },
  {
   "id": "F1-95",
   "lv": 1,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 기본 공식 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{\\cos z}{z}\\,dz$ 를 구하시오.",
   "hint": "$f(z)=\\cos z$, $z_0=0$ 인 코시 적분 공식이에요.",
   "ans": "$2\\pi i$",
   "sol": [
    "$z_0=0$ 은 원 안, $f(z)=\\cos z$ 는 전해석함수",
    "$\\oint\\frac{\\cos z}{z}\\,dz=2\\pi i\\cos0=2\\pi i$"
   ]
  },
  {
   "id": "F1-96",
   "lv": 1,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 기본 공식 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{z^2}{z-1}\\,dz$ 를 구하시오.",
   "hint": "$f(z)=z^2$, $z_0=1$. $\\oint\\frac{f(z)}{z-z_0}\\,dz=2\\pi if(z_0)$.",
   "ans": "$2\\pi i$",
   "sol": [
    "$|1|\\lt 2$ → $z_0=1$ 은 원 안, $f(z)=z^2$",
    "$2\\pi if(1)=2\\pi i\\cdot1=2\\pi i$"
   ]
  },
  {
   "id": "F1-97",
   "lv": 1,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 기본 공식 · 새 문제",
   "q": "양의 방향 원 $|z-i|=1$ 에 대하여 $\\displaystyle\\oint\\frac{dz}{z^2+1}$ 를 구하시오.",
   "hint": "$\\frac{1}{z^2+1}=\\frac{1/(z+i)}{z-i}$. 원 안의 특이점은 $z=i$ 뿐이에요.",
   "ans": "$\\pi$",
   "sol": [
    "특이점 $z=\\pm i$ 중 원 $|z-i|=1$ 안에는 $z=i$ 만 있어요 ($|-i-i|=2>1$).",
    "$f(z)=\\frac{1}{z+i}$ 로 두면 $\\oint\\frac{f(z)}{z-i}\\,dz=2\\pi if(i)=2\\pi i\\cdot\\frac{1}{2i}=\\pi$"
   ]
  },
  {
   "id": "F1-98",
   "lv": 1,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 기본 공식 · 새 문제",
   "q": "양의 방향 원 $|z|=1$ 에 대하여 $\\displaystyle\\oint\\frac{e^z}{z^2}\\,dz$ 를 구하시오.",
   "hint": "도함수에 대한 코시 적분 공식: $\\oint\\frac{f(z)}{(z-z_0)^{n+1}}\\,dz=\\frac{2\\pi i}{n!}f^{(n)}(z_0)$, 여기서 $n=1$.",
   "ans": "$2\\pi i$",
   "sol": [
    "$f(z)=e^z$, $z_0=0$, $n=1$",
    "$\\oint\\frac{e^z}{z^2}\\,dz=\\frac{2\\pi i}{1!}f'(0)=2\\pi i\\cdot e^0=2\\pi i$"
   ]
  },
  {
   "id": "F1-99",
   "lv": 1,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 기본 공식 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{\\sin z}{z-\\frac\\pi2}\\,dz$ 를 구하시오.",
   "hint": "$\\frac\\pi2\\approx1.57\\lt 2$ 라 $z_0=\\frac\\pi2$ 는 원 안에 있어요.",
   "ans": "$2\\pi i$",
   "sol": [
    "$z_0=\\frac\\pi2$ 는 원 $|z|=2$ 안, $f(z)=\\sin z$",
    "$2\\pi if\\left(\\frac\\pi2\\right)=2\\pi i\\sin\\frac\\pi2=2\\pi i$"
   ]
  },
  {
   "id": "F1-100",
   "lv": 1,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 기본 공식 · 새 문제",
   "q": "기하급수 $\\displaystyle\\sum_{k=0}^\\infty\\left(\\frac i2\\right)^k$ 의 합을 구하시오.",
   "hint": "$|z|\\lt 1$ 이면 $\\sum_{k=0}^\\infty z^k=\\frac{1}{1-z}$. 여기서 $z=\\frac i2$, $|z|=\\frac12$.",
   "ans": "$\\dfrac{4+2i}{5}$",
   "sol": [
    "$\\left|\\frac i2\\right|=\\frac12\\lt 1$ → 수렴, 합은 $\\frac{1}{1-i/2}=\\frac{2}{2-i}$",
    "$\\frac{2(2+i)}{(2-i)(2+i)}=\\frac{4+2i}{5}$"
   ]
  },
  {
   "id": "F1-101",
   "lv": 1,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 기본 공식 · 새 문제",
   "q": "수열 $z_n=\\dfrac{3n+i}{n+2ni}$ 의 극한을 구하시오.",
   "hint": "분자·분모를 $n$ 으로 나눈 뒤 $n\\to\\infty$. 결과는 $a+bi$ 꼴로 정리해요.",
   "ans": "$\\dfrac{3-6i}{5}$",
   "sol": [
    "$z_n=\\frac{3+i/n}{1+2i}\\to\\frac{3}{1+2i}$",
    "$\\frac{3(1-2i)}{(1+2i)(1-2i)}=\\frac{3-6i}{5}$"
   ]
  },
  {
   "id": "F1-102",
   "lv": 1,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 기본 공식 · 새 문제",
   "q": "멱급수 $\\displaystyle\\sum_{k=0}^\\infty\\frac{z^k}{3^k}$ 의 수렴 반지름을 구하고, 수렴원 안에서의 합을 구하시오.",
   "hint": "비판정법 $\\lim\\left|\\frac{a_{k+1}}{a_k}\\right|=\\frac1R$, 또는 공비 $\\frac z3$ 인 기하급수로 봐요.",
   "ans": "$R=3$, 합 $\\dfrac{3}{3-z}\\ (|z|\\lt 3)$",
   "sol": [
    "공비 $\\frac z3$ 인 기하급수 → $\\left|\\frac z3\\right|\\lt 1$, 곧 $|z|\\lt 3$ 에서 수렴 ($R=3$)",
    "합: $\\frac{1}{1-z/3}=\\frac{3}{3-z}$"
   ]
  },
  {
   "id": "F1-103",
   "lv": 1,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 기본 공식 · 새 문제",
   "q": "멱급수 $\\displaystyle\\sum_{k=1}^\\infty\\frac{(z-1-i)^k}{k\\,2^k}$ 의 수렴원과 수렴 반지름을 구하시오.",
   "hint": "중심은 $z_0=1+i$. 비판정법으로 $\\lim\\left|\\frac{a_{k+1}}{a_k}\\right|=\\frac1R$ 을 구해요.",
   "ans": "수렴원 $|z-1-i|=2$, 수렴 반지름 $R=2$",
   "sol": [
    "$a_k=\\frac{1}{k2^k}$ → $\\left|\\frac{a_{k+1}}{a_k}\\right|=\\frac{k}{2(k+1)}\\to\\frac12$",
    "$R=2$, 중심 $1+i$ → $|z-1-i|\\lt 2$ 에서 절대수렴"
   ]
  },
  {
   "id": "F1-104",
   "lv": 1,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{1+z}$ 의 매클로린 급수와 수렴 반지름을 구하시오.",
   "hint": "$\\frac{1}{1-w}=\\sum w^k$ 에 $w=-z$ 를 넣어요.",
   "ans": "$\\sum_{k=0}^\\infty(-1)^kz^k$, 수렴 반지름 $1$",
   "sol": [
    "$\\frac{1}{1+z}=\\frac{1}{1-(-z)}=\\sum_{k=0}^\\infty(-z)^k=\\sum_{k=0}^\\infty(-1)^kz^k$",
    "$|-z|\\lt 1$ → $|z|\\lt 1$ (특이점 $z=-1$ 까지의 거리)"
   ]
  },
  {
   "id": "F1-105",
   "lv": 1,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 기본 공식 · 새 문제",
   "q": "$f(z)=\\cos2z$ 의 매클로린 급수에서 $0$ 이 아닌 처음 세 항을 구하시오.",
   "hint": "$\\cos w=1-\\frac{w^2}{2!}+\\frac{w^4}{4!}-\\cdots$ 에 $w=2z$ 를 넣어요.",
   "ans": "$1-2z^2+\\dfrac23z^4-\\cdots$",
   "sol": [
    "$\\cos2z=1-\\frac{(2z)^2}{2}+\\frac{(2z)^4}{24}-\\cdots$",
    "$=1-2z^2+\\frac{16}{24}z^4-\\cdots=1-2z^2+\\frac23z^4-\\cdots$"
   ]
  },
  {
   "id": "F1-106",
   "lv": 1,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac1z$ 을 $z_0=1$ 중심의 테일러 급수로 전개하고 수렴 반지름을 구하시오.",
   "hint": "$\\frac1z=\\frac{1}{1+(z-1)}$ 로 쓰고 기하급수로 펼쳐요.",
   "ans": "$\\sum_{k=0}^\\infty(-1)^k(z-1)^k$, 수렴 반지름 $1$",
   "sol": [
    "$\\frac1z=\\frac{1}{1+(z-1)}=\\sum_{k=0}^\\infty(-1)^k(z-1)^k$",
    "$|z-1|\\lt 1$ 에서 수렴 (중심 $1$ 에서 특이점 $0$ 까지의 거리가 $1$)"
   ]
  },
  {
   "id": "F1-107",
   "lv": 1,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z^2+1}$ 을 $z_0=2$ 중심의 테일러 급수로 전개할 때의 수렴 반지름을 (급수를 구하지 않고) 구하시오.",
   "hint": "수렴 반지름은 중심에서 가장 가까운 특이점까지의 거리예요.",
   "ans": "$R=\\sqrt5$",
   "sol": [
    "특이점은 $z=\\pm i$",
    "$|2-i|=|2+i|=\\sqrt{4+1}=\\sqrt5$ → $R=\\sqrt5$"
   ]
  },
  {
   "id": "F1-108",
   "lv": 1,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{e^z}{z^2}$ 의 $0\\lt |z|$ 에서의 로랑 급수의 처음 네 항을 쓰고, 주부(principal part)를 말하시오.",
   "hint": "$e^z=1+z+\\frac{z^2}{2!}+\\frac{z^3}{3!}+\\cdots$ 를 $z^2$ 으로 나눠요.",
   "ans": "$\\dfrac{1}{z^2}+\\dfrac1z+\\dfrac12+\\dfrac z6+\\cdots$, 주부는 $\\dfrac1{z^2}+\\dfrac1z$",
   "sol": [
    "$\\frac{e^z}{z^2}=\\frac{1}{z^2}\\left(1+z+\\frac{z^2}{2}+\\frac{z^3}{6}+\\cdots\\right)=\\frac1{z^2}+\\frac1z+\\frac12+\\frac z6+\\cdots$",
    "음의 거듭제곱 항 $\\frac{1}{z^2}+\\frac1z$ 가 주부예요 (2차 극점)."
   ]
  },
  {
   "id": "F1-109",
   "lv": 1,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z-2}$ 을 $|z|>2$ 에서 로랑 급수로 전개하시오.",
   "hint": "$|z|>2$ 에서는 $\\left|\\frac2z\\right|\\lt 1$ 이에요. $\\frac{1}{z-2}=\\frac1z\\cdot\\frac{1}{1-2/z}$ 로 묶어요.",
   "ans": "$\\sum_{k=0}^\\infty\\dfrac{2^k}{z^{k+1}}=\\dfrac1z+\\dfrac{2}{z^2}+\\dfrac{4}{z^3}+\\cdots$",
   "sol": [
    "$\\frac{1}{z-2}=\\frac1z\\cdot\\frac{1}{1-\\frac2z}=\\frac1z\\sum_{k=0}^\\infty\\left(\\frac2z\\right)^k$",
    "$=\\sum_{k=0}^\\infty\\frac{2^k}{z^{k+1}}$ ($|z|>2$)"
   ]
  },
  {
   "id": "F1-110",
   "lv": 1,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{1-\\cos z}{z^4}$ 의 $0\\lt |z|$ 에서의 로랑 급수의 처음 세 항을 쓰고, $z=0$ 이 몇 차 극점인지 쓰시오.",
   "hint": "$1-\\cos z=\\frac{z^2}{2!}-\\frac{z^4}{4!}+\\frac{z^6}{6!}-\\cdots$ 를 $z^4$ 으로 나눠요.",
   "ans": "$\\dfrac{1}{2z^2}-\\dfrac1{24}+\\dfrac{z^2}{720}-\\cdots$, $\\ z=0$ 은 2차 극점",
   "sol": [
    "$\\frac{1-\\cos z}{z^4}=\\frac{1}{z^4}\\left(\\frac{z^2}{2}-\\frac{z^4}{24}+\\frac{z^6}{720}-\\cdots\\right)=\\frac{1}{2z^2}-\\frac1{24}+\\frac{z^2}{720}-\\cdots$",
    "분모는 $z^4$ 이지만 분자의 2차 영점과 상쇄되어 2차 극점이에요."
   ]
  },
  {
   "id": "F1-111",
   "lv": 1,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 기본 공식 · 숫자 바꾼 문제",
   "q": "$f(z)=\\dfrac{1}{z(z-4)}$ 을 $0\\lt |z-4|\\lt 4$ 에서 로랑 급수로 전개하시오.",
   "hint": "중심이 $z=4$ 예요. $\\frac1z=\\frac{1}{4+(z-4)}=\\frac14\\cdot\\frac{1}{1+\\frac{z-4}{4}}$ 을 $|z-4|\\lt 4$ 에서 기하급수로 펼쳐요.",
   "ans": "$\\dfrac{1}{4(z-4)}-\\dfrac1{16}+\\dfrac{z-4}{64}-\\cdots=\\sum_{k=0}^\\infty\\dfrac{(-1)^k(z-4)^{k-1}}{4^{k+1}}$",
   "sol": [
    "$\\frac{1}{z(z-4)}=\\frac{1}{z-4}\\cdot\\frac{1}{4}\\cdot\\frac{1}{1+\\frac{z-4}{4}}=\\frac{1}{4(z-4)}\\sum_{k=0}^\\infty\\frac{(-1)^k(z-4)^k}{4^k}$",
    "$=\\frac{1}{4(z-4)}-\\frac1{16}+\\frac{z-4}{64}-\\frac{(z-4)^2}{256}+\\cdots$"
   ]
  },
  {
   "id": "F1-112",
   "lv": 1,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4 기본 공식 · 새 문제",
   "q": "$f(z)=z^2\\sin z$ 에서 $z=0$ 은 몇 차 영점인가?",
   "hint": "$\\sin z=z-\\frac{z^3}{3!}+\\cdots$ 를 넣어 가장 낮은 차수를 봐요.",
   "ans": "3차 영점",
   "sol": [
    "$z^2\\sin z=z^2\\left(z-\\frac{z^3}{6}+\\cdots\\right)=z^3-\\frac{z^5}{6}+\\cdots$",
    "가장 낮은 차수가 $z^3$ → 3차 영점 ($f(0)=f'(0)=f''(0)=0$, $f'''(0)=6\\ne0$)"
   ]
  },
  {
   "id": "F1-113",
   "lv": 1,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4 기본 공식 · 숫자 바꾼 문제",
   "q": "다음 함수의 고립 특이점의 종류를 각각 말하시오.<br>(a) $\\dfrac{1-\\cos z}{z^2}$ ($z=0$)&emsp;(b) $\\dfrac{1}{(z+2)^4}$ ($z=-2$)&emsp;(c) $\\sin\\dfrac1z$ ($z=0$)",
   "hint": "로랑 급수의 주부를 봐요: 주부 없음 → 제거가능, 유한 개 → 극점, 무한 개 → 본질적 특이점.",
   "ans": "(a) 제거가능 특이점 $\\quad$ (b) 4차 극점 $\\quad$ (c) 본질적 특이점",
   "sol": [
    "(a) $\\frac{1-\\cos z}{z^2}=\\frac12-\\frac{z^2}{24}+\\cdots$ → 주부 없음 → 제거가능",
    "(b) 주부가 $\\frac{1}{(z+2)^4}$ 한 항 → 4차 극점",
    "(c) $\\sin\\frac1z=\\frac1z-\\frac{1}{3!z^3}+\\frac{1}{5!z^5}-\\cdots$ → 주부가 무한 개 → 본질적 특이점"
   ]
  },
  {
   "id": "F1-114",
   "lv": 1,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{(z^2+4)^2}$ 의 극점과 그 차수를 모두 구하시오.",
   "hint": "$z^2+4=(z-2i)(z+2i)$ 로 인수분해해요.",
   "ans": "$z=2i$, $z=-2i$ 모두 2차 극점",
   "sol": [
    "$(z^2+4)^2=(z-2i)^2(z+2i)^2$",
    "분자는 $1$ 이라 상쇄가 없어요 → $z=\\pm2i$ 가 각각 2차 극점"
   ]
  },
  {
   "id": "F1-115",
   "lv": 1,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z(z-2)}$ 의 $z=0$ 과 $z=2$ 에서의 유수를 각각 구하시오.",
   "hint": "둘 다 1차 극점: $\\operatorname{Res}(f,z_0)=\\lim_{z\\to z_0}(z-z_0)f(z)$.",
   "ans": "$\\operatorname{Res}(f,0)=-\\dfrac12$, $\\ \\operatorname{Res}(f,2)=\\dfrac12$",
   "sol": [
    "$\\operatorname{Res}(f,0)=\\lim_{z\\to0}\\frac{1}{z-2}=-\\frac12$",
    "$\\operatorname{Res}(f,2)=\\lim_{z\\to2}\\frac1z=\\frac12$"
   ]
  },
  {
   "id": "F1-116",
   "lv": 1,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{e^{2z}}{z^2}$ 의 $z=0$ 에서의 유수를 구하시오.",
   "hint": "2차 극점: $\\operatorname{Res}(f,0)=\\lim_{z\\to0}\\frac{d}{dz}\\left[z^2f(z)\\right]$.",
   "ans": "$2$",
   "sol": [
    "$z^2f(z)=e^{2z}$ → $\\frac{d}{dz}e^{2z}=2e^{2z}$",
    "$\\operatorname{Res}(f,0)=2e^0=2$ (급수 $\\frac{1+2z+\\cdots}{z^2}$ 의 $\\frac1z$ 계수와 같아요)"
   ]
  },
  {
   "id": "F1-117",
   "lv": 1,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 기본 공식 · 새 문제",
   "q": "양의 방향 원 $|z|=1$ 에 대하여 $\\displaystyle\\oint\\frac{dz}{z(z-2)}$ 를 유수 정리로 구하시오.",
   "hint": "원 안의 특이점은 $z=0$ 뿐이에요. $\\oint f\\,dz=2\\pi i\\sum\\operatorname{Res}$ (경로 안의 것만).",
   "ans": "$-\\pi i$",
   "sol": [
    "$z=0$ 은 원 안, $z=2$ 는 원 밖",
    "$\\operatorname{Res}(f,0)=\\frac{1}{0-2}=-\\frac12$ → $2\\pi i\\cdot\\left(-\\frac12\\right)=-\\pi i$"
   ]
  },
  {
   "id": "F1-118",
   "lv": 1,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 기본 공식 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{\\sin z}$ 의 $z=0$ 과 $z=\\pi$ 에서의 유수를 구하시오.",
   "hint": "$f=\\frac{g}{h}$ 에서 $z_0$ 가 $h$ 의 1차 영점이면 $\\operatorname{Res}(f,z_0)=\\frac{g(z_0)}{h'(z_0)}$.",
   "ans": "$\\operatorname{Res}(f,0)=1$, $\\ \\operatorname{Res}(f,\\pi)=-1$",
   "sol": [
    "$g=1$, $h=\\sin z$, $h'=\\cos z$. $z=0,\\ \\pi$ 는 $\\sin z$ 의 1차 영점",
    "$\\operatorname{Res}(f,0)=\\frac{1}{\\cos0}=1$, $\\ \\operatorname{Res}(f,\\pi)=\\frac{1}{\\cos\\pi}=-1$"
   ]
  },
  {
   "id": "F1-119",
   "lv": 1,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 기본 공식 · 새 문제",
   "q": "유수 정리를 이용해 $\\displaystyle\\int_{-\\infty}^{\\infty}\\frac{dx}{x^2+2x+2}$ 를 구하시오.",
   "hint": "$z^2+2z+2=0$ 의 근은 $z=-1\\pm i$. 상반평면의 극점 $-1+i$ 만 써요.",
   "ans": "$\\pi$",
   "sol": [
    "극점 $z=-1\\pm i$ 중 상반평면에 있는 것은 $z_0=-1+i$",
    "$\\operatorname{Res}(f,z_0)=\\frac{1}{2z_0+2}=\\frac{1}{2i}$ (1차 극점, $\\frac{1}{h'(z_0)}$)",
    "$\\int_{-\\infty}^\\infty f\\,dx=2\\pi i\\cdot\\frac{1}{2i}=\\pi$ (분모 차수가 분자보다 2 이상 커서 반원 위 적분은 $0$)"
   ]
  },
  {
   "id": "F1-120",
   "lv": 1,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 기본 공식 · 새 문제",
   "q": "유수 정리를 이용해 $\\displaystyle\\int_{-\\infty}^{\\infty}\\frac{dx}{(x^2+1)(x^2+4)}$ 를 구하시오.",
   "hint": "상반평면의 극점은 $z=i$ 와 $z=2i$ 두 개예요. 두 유수를 더해 $2\\pi i$ 를 곱해요.",
   "ans": "$\\dfrac\\pi6$",
   "sol": [
    "$\\operatorname{Res}(f,i)=\\frac{1}{(2i)(i^2+4)}=\\frac{1}{6i}$",
    "$\\operatorname{Res}(f,2i)=\\frac{1}{((2i)^2+1)(4i)}=-\\frac{1}{12i}$",
    "$2\\pi i\\left(\\frac{1}{6i}-\\frac{1}{12i}\\right)=2\\pi\\cdot\\frac1{12}=\\frac\\pi6$"
   ]
  },
  {
   "id": "F2-01",
   "lv": 2,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 · 옛 기말 문제 은행 b12-2 · 숫자 바꾼 문제",
   "q": "구간 $0 \\lt  x \\lt  L$ 에서 $f(x) = (L-x)^2$ 을 푸리에 코사인 급수(FCS)로 전개하고, $x=0$ 과 $x=L$ 을 대입하여 $\\sum_{n=1}^{\\infty} \\frac{1}{n^2}$ 과 $\\sum_{n=1}^{\\infty} \\frac{(-1)^{n-1}}{n^2}$ 의 합을 구하시오.",
   "hint": "우함수로 확장해 $p=L$ 로 계수를 구해요. $u=L-x$ 로 치환하면 $\\cos\\frac{n\\pi x}{L}=(-1)^n\\cos\\frac{n\\pi u}{L}$ 예요. 상수항은 $\\frac{a_0}{2}$ 예요.",
   "ans": "$(L-x)^2\\sim\\frac{L^2}{3}+\\frac{4L^2}{\\pi^2}\\sum_{n=1}^\\infty\\frac{1}{n^2}\\cos\\frac{n\\pi x}{L}$, $\\ \\sum_{n=1}^\\infty\\frac{1}{n^2}=\\frac{\\pi^2}{6}$, $\\ \\sum_{n=1}^\\infty\\frac{(-1)^{n-1}}{n^2}=\\frac{\\pi^2}{12}$",
   "sol": [
    "우함수 확장으로 $a_0 = \\frac{2}{L}\\int_0^L (L-x)^2\\,dx = \\frac{2L^2}{3}$ (상수항 $\\frac{a_0}{2} = \\frac{L^2}{3}$).",
    "$u=L-x$ 로 치환하면 $a_n = \\frac{2}{L}\\int_0^L u^2(-1)^n\\cos\\frac{n\\pi u}{L}\\,du=(-1)^n\\cdot\\frac{4L^2(-1)^n}{n^2\\pi^2}=\\frac{4L^2}{n^2\\pi^2}$.",
    "따라서 $f(x) \\sim \\frac{L^2}{3} + \\frac{4L^2}{\\pi^2}\\sum_{n=1}^{\\infty} \\frac{1}{n^2}\\cos\\frac{n\\pi x}{L}$.",
    "• $x=0$ (연속, $f=L^2$): $L^2 = \\frac{L^2}{3} + \\frac{4L^2}{\\pi^2}\\sum_{n=1}^{\\infty}\\frac{1}{n^2} \\implies \\sum_{n=1}^{\\infty}\\frac{1}{n^2} = \\frac{\\pi^2}{6}$.",
    "• $x=L$ (연속, $f=0$): $0 = \\frac{L^2}{3} + \\frac{4L^2}{\\pi^2}\\sum_{n=1}^{\\infty}\\frac{(-1)^n}{n^2} \\implies \\sum_{n=1}^{\\infty}\\frac{(-1)^{n-1}}{n^2} = \\frac{\\pi^2}{12}$."
   ]
  },
  {
   "id": "F2-02",
   "lv": 2,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 · 옛 기말 문제 은행 b15-1",
   "q": "$a > 0$ 에 대하여 $f(x) = e^{-ax}$ ($x > 0$)의 푸리에 코사인 변환 $\\mathcal{F}_c\\{f(x)\\}$ 와 푸리에 사인 변환 $\\mathcal{F}_s\\{f(x)\\}$ 를 구하시오.",
   "hint": "정의대로 $\\int_0^\\infty e^{-ax}\\cos\\alpha x\\,dx$, $\\int_0^\\infty e^{-ax}\\sin\\alpha x\\,dx$ 를 부분적분(두 번)으로 계산해요.",
   "ans": "$\\mathcal F_c\\{e^{-ax}\\}=\\dfrac{a}{a^2+\\alpha^2}$, $\\ \\mathcal F_s\\{e^{-ax}\\}=\\dfrac{\\alpha}{a^2+\\alpha^2}$",
   "sol": [
    "$\\mathcal{F}_c\\{e^{-ax}\\} = \\int_0^{\\infty} e^{-ax}\\cos(\\alpha x)\\,dx = \\frac{a}{a^2+\\alpha^2}$.",
    "$\\mathcal{F}_s\\{e^{-ax}\\} = \\int_0^{\\infty} e^{-ax}\\sin(\\alpha x)\\,dx = \\frac{\\alpha}{a^2+\\alpha^2}$."
   ]
  },
  {
   "id": "F2-03",
   "lv": 2,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 · 옛 기말 문제 은행 b17-2 · 숫자 바꾼 문제",
   "q": "$f(z) = x^3y + i\\,xy^3$ 에 대하여 코시-리만(C-R) 방정식을 적용해 미분가능한 점과 해석적인 점의 집합을 구하시오.",
   "hint": "$u=x^3y,\\ v=xy^3$ 로 나누고 $u_x=v_y$, $u_y=-v_x$ 를 동시에 만족하는 점을 찾아요. 해석적이려면 그 점의 근방 전체에서 성립해야 해요.",
   "ans": "미분가능: 원점 $z=0$ 한 점 ($f'(0)=0$), 해석적인 점: 없음 (nowhere analytic)",
   "sol": [
    "$u = x^3y$, $v = xy^3$. $u_x = 3x^2y$, $u_y = x^3$, $v_x = y^3$, $v_y = 3xy^2$.",
    "• $u_x = v_y \\implies 3x^2y = 3xy^2 \\implies 3xy(x-y) = 0$.",
    "• $u_y = -v_x \\implies x^3 = -y^3 \\implies y=-x$.",
    "$y=-x$ 를 첫 식에 넣으면 $-3x^2\\cdot2x=0$ → $x=0$. 두 조건을 함께 만족하는 점은 원점뿐이고, 편도함수가 연속이라 $z=0$ 에서 미분가능하며 $f'(0)=u_x+iv_x=0$.",
    "원점의 어떤 열린 근방에서도 다른 점은 미분불가능하므로 <b>해석적인 점은 없음(nowhere analytic)</b>입니다."
   ]
  },
  {
   "id": "F2-04",
   "lv": 2,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 · 옛 개념 정리 예상 문제 18-1(a) · 숫자 바꾼 문제",
   "q": "양의 방향 원 $C: |z - 3i| = 2$에 대하여 $\\displaystyle\\oint_C \\frac{z^2}{z^2 + 16}\\,dz$ 를 계산하시오.",
   "hint": "특이점 $z=\\pm4i$ 와 중심 $3i$ 사이의 거리를 반지름 $2$ 와 비교해 안에 있는 점만 남겨요.",
   "ans": "$-4\\pi$",
   "sol": [
    "특이점 $z = \\pm 4i$ 중 중심 $3i$, 반지름 $2$ 원 내부에 있는 점은 $z = 4i$뿐입니다 ($|-4i - 3i| = 7 > 2$는 외부).",
    "$f(z) = \\frac{z^2}{z+4i}$로 두면 $\\oint_C \\frac{f(z)}{z-4i}\\,dz = 2\\pi i\\,f(4i) = 2\\pi i \\cdot \\frac{-16}{8i} = \\mathbf{-4\\pi}$."
   ]
  },
  {
   "id": "F2-05",
   "lv": 2,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 · 옛 기말 문제 은행 b18-2 · 숫자 바꾼 문제",
   "q": "반시계 방향 원 $|z| = 2$ 위에서 $\\oint_{|z|=2} \\frac{z^2 - 3z + 2}{z - i}\\,dz$ 를 계산하시오.",
   "hint": "$z_0=i$ 가 원 안에 있는지 확인하고, 분자 $f(z)=z^2-3z+2$ 에 코시 적분 공식 $2\\pi i f(z_0)$ 를 써요.",
   "ans": "$6\\pi+2\\pi i$",
   "sol": [
    "$z_0 = i$ 는 $|z|=2$ 내부에 있으며 $f(z) = z^2 - 3z + 2$ 는 해석적입니다.",
    "코시 적분 공식에 의해 적분값은 $2\\pi i f(i) = 2\\pi i(i^2 - 3i + 2) = 2\\pi i(1 - 3i) = 6\\pi + 2\\pi i$ 입니다."
   ]
  },
  {
   "id": "F2-06",
   "lv": 2,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 · 옛 기말 문제 은행 b19-1 · 숫자 바꾼 문제",
   "q": "$f(z) = \\frac{5z+2}{z(1-z)}$ 을 부분분수로 나눈 뒤, (a) $0 \\lt  |z| \\lt  1$ 과 (b) $|z| > 1$ 에서 로랑 급수를 구하시오.",
   "hint": "부분분수 $\\frac2z+\\frac{7}{1-z}$ 로 나눈 뒤, $|z|>1$ 에서는 $\\frac{1}{1-1/z}$ 꼴로 바꿔 공비의 크기가 $1$ 보다 작게 만들어요.",
   "ans": "(a) $\\frac2z+7\\sum_{k=0}^\\infty z^k$ $\\quad$ (b) $-\\frac5z-7\\sum_{k=2}^\\infty\\frac1{z^k}$",
   "sol": [
    "$\\frac{5z+2}{z(1-z)} = \\frac{2}{z} + \\frac{7}{1-z}$ ($z=0$ 과 $z=1$ 을 넣어 계수를 구해요).",
    "• (a) $0 \\lt  |z| \\lt  1$: $|z| \\lt  1$ 이므로 $\\frac{7}{1-z} = 7\\sum_{k=0}^{\\infty} z^k \\implies f(z) = \\frac{2}{z} + 7\\sum_{k=0}^{\\infty} z^k$.",
    "• (b) $|z| > 1$: $\\left|\\frac{1}{z}\\right| \\lt  1$ 이므로 $\\frac{7}{1-z} = -\\frac{7}{z}\\frac{1}{1 - 1/z} = -\\sum_{k=1}^{\\infty} \\frac{7}{z^k}$. 따라서 $f(z) = \\frac{2}{z} - \\sum_{k=1}^{\\infty} \\frac{7}{z^k} = -\\frac{5}{z} - 7\\sum_{k=2}^{\\infty}\\frac{1}{z^k}$."
   ]
  },
  {
   "id": "F2-07",
   "lv": 2,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 예제 유형 · 새 문제",
   "q": "$\\{1,\\ x,\\ \\tfrac12(3x^2-1)\\}$ 은 구간 $[-1,1]$ 에서 직교집합이다. $f(x)=x^2=c_0\\cdot1+c_1x+c_2\\cdot\\tfrac12(3x^2-1)$ 의 계수 $c_0,\\ c_1,\\ c_2$ 를 구하시오.",
   "hint": "일반화된 푸리에 계수 $c_k=\\dfrac{(f,\\phi_k)}{\\|\\phi_k\\|^2}$ 를 써요. 각 내적은 $[-1,1]$ 위의 적분이에요.",
   "ans": "$c_0=\\dfrac13,\\ \\ c_1=0,\\ \\ c_2=\\dfrac23$",
   "sol": [
    "$c_0=\\frac{\\int_{-1}^1x^2dx}{\\int_{-1}^11\\,dx}=\\frac{2/3}{2}=\\frac13$, $\\ c_1=\\frac{\\int x^3dx}{\\int x^2dx}=0$",
    "$(x^2,\\phi_2)=\\int_{-1}^1x^2\\cdot\\frac{3x^2-1}{2}dx=\\frac4{15}$, $\\ \\|\\phi_2\\|^2=\\int_{-1}^1\\frac{(3x^2-1)^2}{4}dx=\\frac25$ → $c_2=\\frac23$",
    "확인: $\\frac13+\\frac23\\cdot\\frac{3x^2-1}{2}=x^2$"
   ]
  },
  {
   "id": "F2-08",
   "lv": 2,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 예제 유형 · 새 문제",
   "q": "$f(x)=x^2\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하고, $x=\\pi$ 를 대입해 $\\displaystyle\\sum_{n=1}^\\infty\\frac1{n^2}$ 의 값을 구하시오.",
   "hint": "우함수라 $b_n=0$. $a_n=\\frac2\\pi\\int_0^\\pi x^2\\cos nx\\,dx$ 는 부분적분 두 번. $x=\\pi$ 에서 주기 확장한 함수는 연속이에요.",
   "ans": "$x^2\\sim\\dfrac{\\pi^2}3+4\\sum_{n=1}^\\infty\\dfrac{(-1)^n}{n^2}\\cos nx$, $\\ \\sum\\dfrac1{n^2}=\\dfrac{\\pi^2}6$",
   "sol": [
    "$a_0=\\frac1\\pi\\int_{-\\pi}^\\pi x^2dx=\\frac{2\\pi^2}3$ → 상수항 $\\frac{\\pi^2}3$, $\\ a_n=\\frac2\\pi\\int_0^\\pi x^2\\cos nx\\,dx=\\frac{4(-1)^n}{n^2}$",
    "$x=\\pi$: $\\pi^2=\\frac{\\pi^2}3+4\\sum\\frac{(-1)^n\\cos n\\pi}{n^2}=\\frac{\\pi^2}{3}+4\\sum\\frac1{n^2}$ → $\\sum\\frac1{n^2}=\\frac{\\pi^2}6$"
   ]
  },
  {
   "id": "F2-09",
   "lv": 2,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 예제 1 유형 (숫자 바꿈) · 새 문제",
   "q": "$f(x)=\\begin{cases}0,&amp;-2\\lt x\\lt 0\\\\2-x,&amp;0\\le x\\lt 2\\end{cases}$ 의 푸리에 급수를 구하시오. ($p=2$)",
   "hint": "$a_0=\\frac12\\int_0^2(2-x)dx$, $a_n=\\frac12\\int_0^2(2-x)\\cos\\frac{n\\pi x}{2}dx$, $b_n=\\frac12\\int_0^2(2-x)\\sin\\frac{n\\pi x}2dx$ 를 부분적분으로 구해요.",
   "ans": "$f(x)\\sim\\dfrac12+\\sum_{n=1}^\\infty\\left[\\dfrac{2(1-(-1)^n)}{n^2\\pi^2}\\cos\\dfrac{n\\pi x}2+\\dfrac{2}{n\\pi}\\sin\\dfrac{n\\pi x}2\\right]$",
   "sol": [
    "$a_0=\\frac12\\int_0^2(2-x)dx=1$ → 상수항 $\\frac12$",
    "$a_n=\\frac12\\int_0^2(2-x)\\cos\\frac{n\\pi x}2dx=\\frac{2(1-(-1)^n)}{n^2\\pi^2}$",
    "$b_n=\\frac12\\int_0^2(2-x)\\sin\\frac{n\\pi x}2dx=\\frac{2}{n\\pi}$"
   ]
  },
  {
   "id": "F2-10",
   "lv": 2,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 예제 유형 · 새 문제",
   "q": "$f(x)=\\pi-x\\ (0\\lt x\\lt \\pi)$ 를 푸리에 사인 급수로 전개하시오.",
   "hint": "기함수로 확장, $p=\\pi$: $b_n=\\frac2\\pi\\int_0^\\pi(\\pi-x)\\sin nx\\,dx$.",
   "ans": "$\\pi-x\\sim2\\sum_{n=1}^\\infty\\dfrac{\\sin nx}{n}$",
   "sol": [
    "$b_n=\\frac2\\pi\\left[-\\frac{(\\pi-x)\\cos nx}{n}\\right]_0^\\pi-\\frac{2}{n\\pi}\\int_0^\\pi\\cos nx\\,dx=\\frac2\\pi\\cdot\\frac\\pi n=\\frac2n$",
    "$\\pi-x\\sim\\sum_{n=1}^\\infty\\frac2n\\sin nx$"
   ]
  },
  {
   "id": "F2-11",
   "lv": 2,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 예제 유형 · 새 문제",
   "q": "$f(x)=x^2\\ (0\\lt x\\lt 1)$ 을 푸리에 사인 급수로 전개할 때 계수 $b_n$ 을 구하시오.",
   "hint": "$p=1$: $b_n=2\\int_0^1x^2\\sin n\\pi x\\,dx$ 를 부분적분 두 번으로 구해요.",
   "ans": "$b_n=\\dfrac{2(-1)^{n+1}}{n\\pi}+\\dfrac{4\\left((-1)^n-1\\right)}{n^3\\pi^3}$",
   "sol": [
    "$\\int_0^1x^2\\sin n\\pi x\\,dx=\\left[-\\frac{x^2\\cos n\\pi x}{n\\pi}\\right]_0^1+\\frac{2}{n\\pi}\\int_0^1x\\cos n\\pi x\\,dx$",
    "$=\\frac{(-1)^{n+1}}{n\\pi}+\\frac{2}{n\\pi}\\cdot\\frac{(-1)^n-1}{n^2\\pi^2}$",
    "$b_n=2\\times(\\text{위 값})=\\frac{2(-1)^{n+1}}{n\\pi}+\\frac{4((-1)^n-1)}{n^3\\pi^3}$"
   ]
  },
  {
   "id": "F2-12",
   "lv": 2,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 예제 1 유형 (숫자 바꿈) · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;|x|\\lt 2\\\\0,&amp;|x|>2\\end{cases}$ 를 푸리에 적분으로 나타내고, 그 적분이 $x=2$ 에서 수렴하는 값을 구하시오.",
   "hint": "우함수라 $B(\\alpha)=0$, $A(\\alpha)=\\int_{-2}^2\\cos\\alpha x\\,dx$. 불연속점에서는 좌·우극한의 평균이에요.",
   "ans": "$f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\sin2\\alpha\\cos\\alpha x}{\\alpha}\\,d\\alpha$, $\\ x=2$ 에서 $\\dfrac12$",
   "sol": [
    "$A(\\alpha)=\\int_{-2}^2\\cos\\alpha x\\,dx=\\frac{2\\sin2\\alpha}{\\alpha}$, $\\ B(\\alpha)=0$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty\\frac{2\\sin2\\alpha}{\\alpha}\\cos\\alpha x\\,d\\alpha$",
    "$x=2$ 는 불연속점 → $\\frac{f(2^-)+f(2^+)}{2}=\\frac{1+0}{2}=\\frac12$"
   ]
  },
  {
   "id": "F2-13",
   "lv": 2,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 예제 유형 · 숫자 바꾼 문제",
   "q": "$f(x)=e^{-5x}\\ (x>0)$ 의 푸리에 사인 적분 표현을 구하고, 이를 이용해 $\\displaystyle\\int_0^\\infty\\frac{\\alpha\\sin\\alpha}{25+\\alpha^2}\\,d\\alpha$ 를 구하시오.",
   "hint": "사인 적분: $f(x)=\\frac2\\pi\\int_0^\\infty B(\\alpha)\\sin\\alpha x\\,d\\alpha$, $B(\\alpha)=\\int_0^\\infty e^{-5x}\\sin\\alpha x\\,dx$. 그다음 $x=1$ 을 넣어요.",
   "ans": "$e^{-5x}=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{25+\\alpha^2}d\\alpha\\ (x>0)$, $\\ \\displaystyle\\int_0^\\infty\\frac{\\alpha\\sin\\alpha}{25+\\alpha^2}d\\alpha=\\frac{\\pi}{2e^5}$",
   "sol": [
    "$B(\\alpha)=\\int_0^\\infty e^{-5x}\\sin\\alpha x\\,dx=\\frac{\\alpha}{25+\\alpha^2}$",
    "$e^{-5x}=\\frac2\\pi\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{25+\\alpha^2}d\\alpha$, $\\ x=1$: $e^{-5}=\\frac2\\pi\\int_0^\\infty\\frac{\\alpha\\sin\\alpha}{25+\\alpha^2}d\\alpha$ → $\\frac{\\pi}{2e^5}$"
   ]
  },
  {
   "id": "F2-14",
   "lv": 2,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 예제 유형 · 새 문제",
   "q": "$f(x)=e^{-|x|}$ 의 푸리에 변환 $F(\\alpha)=\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}dx$ 를 구하고, 역변환 식 $f(x)=\\frac1{2\\pi}\\int_{-\\infty}^\\infty F(\\alpha)e^{-i\\alpha x}d\\alpha$ 에 $x=0$ 을 넣어 $\\displaystyle\\int_{-\\infty}^\\infty\\frac{d\\alpha}{1+\\alpha^2}$ 를 구하시오.",
   "hint": "우함수라 $F(\\alpha)=2\\int_0^\\infty e^{-x}\\cos\\alpha x\\,dx$. $f(0)=1$ 이에요.",
   "ans": "$F(\\alpha)=\\dfrac{2}{1+\\alpha^2}$, $\\ \\displaystyle\\int_{-\\infty}^\\infty\\frac{d\\alpha}{1+\\alpha^2}=\\pi$",
   "sol": [
    "$F(\\alpha)=2\\int_0^\\infty e^{-x}\\cos\\alpha x\\,dx=\\frac{2}{1+\\alpha^2}$",
    "$x=0$: $1=\\frac{1}{2\\pi}\\int_{-\\infty}^\\infty\\frac{2}{1+\\alpha^2}d\\alpha$ → $\\int_{-\\infty}^\\infty\\frac{d\\alpha}{1+\\alpha^2}=\\pi$"
   ]
  },
  {
   "id": "F2-15",
   "lv": 2,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 예제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;0\\lt x\\lt 1\\\\0,&amp;x>1\\end{cases}$ 의 푸리에 코사인 변환 $\\mathcal F_c\\{f\\}$ 를 구하고, 역변환을 이용해 $0\\lt x\\lt 1$ 일 때 $\\displaystyle\\int_0^\\infty\\frac{\\sin\\alpha\\cos\\alpha x}{\\alpha}\\,d\\alpha$ 를 구하시오.",
   "hint": "$\\mathcal F_c\\{f\\}=\\int_0^1\\cos\\alpha x\\,dx$, 역변환 $f(x)=\\frac2\\pi\\int_0^\\infty\\mathcal F_c\\{f\\}\\cos\\alpha x\\,d\\alpha$.",
   "ans": "$\\mathcal F_c\\{f\\}=\\dfrac{\\sin\\alpha}{\\alpha}$, $\\ $ 적분값 $\\dfrac\\pi2$",
   "sol": [
    "$\\mathcal F_c\\{f\\}=\\int_0^1\\cos\\alpha x\\,dx=\\frac{\\sin\\alpha}\\alpha$",
    "$0\\lt x\\lt 1$ 에서 $f(x)=1=\\frac2\\pi\\int_0^\\infty\\frac{\\sin\\alpha}{\\alpha}\\cos\\alpha x\\,d\\alpha$ → 적분값 $\\frac\\pi2$"
   ]
  },
  {
   "id": "F2-16",
   "lv": 2,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 예제 유형 · 새 문제",
   "q": "$-27$ 의 세제곱근을 모두 직교형식으로 구하시오.",
   "hint": "$-27=27(\\cos\\pi+i\\sin\\pi)$, 세제곱근은 $3\\left[\\cos\\frac{\\pi+2k\\pi}3+i\\sin\\frac{\\pi+2k\\pi}3\\right]\\ (k=0,1,2)$.",
   "ans": "$\\dfrac32+\\dfrac{3\\sqrt3}2i,\\ \\ -3,\\ \\ \\dfrac32-\\dfrac{3\\sqrt3}2i$",
   "sol": [
    "$k=0$: $3\\left(\\cos\\frac\\pi3+i\\sin\\frac\\pi3\\right)=\\frac32+\\frac{3\\sqrt3}2i$",
    "$k=1$: $3(\\cos\\pi+i\\sin\\pi)=-3$, $\\ k=2$: $3\\left(\\cos\\frac{5\\pi}3+i\\sin\\frac{5\\pi}3\\right)=\\frac32-\\frac{3\\sqrt3}2i$"
   ]
  },
  {
   "id": "F2-17",
   "lv": 2,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 예제 유형 · 새 문제",
   "q": "$f(z)=x^2+iy^2$ 이 미분가능한 점의 집합과 해석적인 점의 집합을 구하고, 미분가능한 점에서 $f'(z)$ 를 구하시오.",
   "hint": "$u=x^2,\\ v=y^2$ 로 C-R 방정식을 세워요. 해석적이려면 한 점의 근방 전체에서 미분가능해야 해요.",
   "ans": "미분가능: 직선 $y=x$ 위, $\\ f'(z)=2x$. 해석적인 점은 없음 (nowhere analytic)",
   "sol": [
    "$u_x=2x,\\ v_y=2y$ → $u_x=v_y\\iff y=x$, $\\ u_y=0=-v_x$ 는 항상 성립",
    "편도함수가 연속이라 직선 $y=x$ 위에서 미분가능, $f'(z)=u_x+iv_x=2x$",
    "직선은 열린 집합을 포함하지 않으므로 어떤 점에서도 해석적이지 않아요."
   ]
  },
  {
   "id": "F2-18",
   "lv": 2,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 예제 유형 · 새 문제",
   "q": "$u(x,y)=x^2-y^2+3x$ 의 조화켤레함수 $v$ 를 구하고, $f(0)=0$ 인 해석함수 $f(z)=u+iv$ 를 $z$ 의 식으로 나타내시오.",
   "hint": "$v_y=u_x=2x+3$ 을 $y$ 로 적분하고 $v_x=-u_y=2y$ 와 비교해요.",
   "ans": "$v=2xy+3y$, $\\ f(z)=z^2+3z$",
   "sol": [
    "$v=\\int(2x+3)\\,dy=2xy+3y+h(x)$, $\\ v_x=2y+h'(x)=-u_y=2y$ → $h$ 는 상수",
    "$f(0)=0$ → $h=0$, $\\ f=x^2-y^2+3x+i(2xy+3y)=z^2+3z$"
   ]
  },
  {
   "id": "F2-19",
   "lv": 2,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 예제 유형 · 새 문제",
   "q": "복소 거듭제곱 $i^i$ 의 모든 값과 주값을 구하시오.",
   "hint": "$z^\\alpha=e^{\\alpha\\ln z}$, $\\ \\ln i=i\\left(\\frac\\pi2+2n\\pi\\right)$.",
   "ans": "모든 값 $e^{-\\pi/2-2n\\pi}\\ (n\\in\\mathbb Z)$, 주값 $e^{-\\pi/2}$",
   "sol": [
    "$\\ln i=\\ln1+i\\left(\\frac\\pi2+2n\\pi\\right)=i\\left(\\frac\\pi2+2n\\pi\\right)$",
    "$i^i=e^{i\\ln i}=e^{-\\pi/2-2n\\pi}$ (모두 양의 실수), 주값($n=0$, $\\operatorname{Ln}i$) $e^{-\\pi/2}$"
   ]
  },
  {
   "id": "F2-20",
   "lv": 2,
   "ch": 17,
   "sec": "17.7",
   "type": "17-trans",
   "src": "Zill 17.7 예제 유형 · 새 문제",
   "q": "$\\sinh z=i$ 를 만족하는 복소수 $z$ 를 모두 구하시오.",
   "hint": "$z=x+iy$ 이면 $\\sinh z=\\sinh x\\cos y+i\\cosh x\\sin y$ 예요. 실수부·허수부를 비교해요.",
   "ans": "$z=i\\left(\\dfrac\\pi2+2n\\pi\\right)\\ (n\\in\\mathbb Z)$",
   "sol": [
    "$\\sinh x\\cos y=0$, $\\ \\cosh x\\sin y=1$",
    "$\\cos y=0$ 이면 $\\sin y=\\pm1$ 이고 $\\cosh x\\ge1$ 이므로 $\\sin y=1,\\ \\cosh x=1$ → $x=0$, $y=\\frac\\pi2+2n\\pi$",
    "$\\sinh x=0$ 이면 $x=0$, $\\sin y=1$ 로 같은 해 → $z=i\\left(\\frac\\pi2+2n\\pi\\right)$"
   ]
  },
  {
   "id": "F2-21",
   "lv": 2,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 예제 유형 · 새 문제",
   "q": "양의 방향 단위원 $C:\\ |z|=1$ 에 대하여 $\\displaystyle\\oint_C\\bar z\\,dz$ 를 구하시오.",
   "hint": "$\\bar z$ 는 해석적이 아니라 $z(t)=e^{it}\\ (0\\le t\\le2\\pi)$ 로 매개화해요.",
   "ans": "$2\\pi i$",
   "sol": [
    "$z=e^{it}$, $\\ \\bar z=e^{-it}$, $\\ dz=ie^{it}dt$",
    "$\\oint\\bar z\\,dz=\\int_0^{2\\pi}e^{-it}\\cdot ie^{it}dt=2\\pi i$ (닫힌 경로인데 $0$ 이 아님 — $\\bar z$ 는 해석적이 아니에요)"
   ]
  },
  {
   "id": "F2-22",
   "lv": 2,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 예제 유형 · 새 문제",
   "q": "$0$ 에서 $\\pi+2i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\\displaystyle\\int_C\\cos z\\,dz$ 를 구하시오.",
   "hint": "$\\cos z$ 는 전해석함수, 역도함수 $\\sin z$. $\\sin(\\pi+w)=-\\sin w$, $\\sin(iy)=i\\sinh y$.",
   "ans": "$-i\\sinh2$",
   "sol": [
    "$\\int_C\\cos z\\,dz=\\sin(\\pi+2i)-\\sin0=-\\sin(2i)$",
    "$\\sin(2i)=i\\sinh2$ → $-i\\sinh2$"
   ]
  },
  {
   "id": "F2-23",
   "lv": 2,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 예제 유형 · 새 문제",
   "q": "$C$ 는 단위원의 오른쪽 반 ($-i$ 에서 $1$ 을 지나 $i$ 까지)이다. $\\displaystyle\\int_C\\frac{dz}{z}$ 를 구하시오.",
   "hint": "$C$ 를 포함하는 오른쪽 반평면에서 $\\operatorname{Ln}z$ 가 $\\frac1z$ 의 역도함수예요.",
   "ans": "$\\pi i$",
   "sol": [
    "$\\operatorname{Re}z>0$ 인 영역(단순연결)에서 $\\frac1z$ 의 역도함수는 $\\operatorname{Ln}z$",
    "$\\int_C\\frac{dz}z=\\operatorname{Ln}i-\\operatorname{Ln}(-i)=\\frac{\\pi i}2-\\left(-\\frac{\\pi i}2\\right)=\\pi i$"
   ]
  },
  {
   "id": "F2-24",
   "lv": 2,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 예제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=3$ 에 대하여 $\\displaystyle\\oint\\frac{2z+1}{z(z-1)}\\,dz$ 를 구하시오.",
   "hint": "특이점 $0,\\ 1$ 이 모두 원 안에 있어요. 부분분수 $\\frac{2z+1}{z(z-1)}=\\frac{a}{z}+\\frac{b}{z-1}$ 로 나눠요.",
   "ans": "$4\\pi i$",
   "sol": [
    "$\\frac{2z+1}{z(z-1)}=-\\frac1z+\\frac3{z-1}$",
    "$\\oint=-2\\pi i+3\\cdot2\\pi i=4\\pi i$"
   ]
  },
  {
   "id": "F2-25",
   "lv": 2,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z(z-3)}$ 을 $|z|>3$ 에서 로랑 급수로 전개하시오.",
   "hint": "$|z|>3$ 이면 $\\left|\\frac3z\\right|\\lt 1$. $\\frac{1}{z-3}=\\frac1z\\cdot\\frac{1}{1-3/z}$ 로 바꿔요.",
   "ans": "$\\sum_{k=0}^\\infty\\dfrac{3^k}{z^{k+2}}$",
   "sol": [
    "$\\frac1{z-3}=\\frac1z\\sum_{k=0}^\\infty\\left(\\frac3z\\right)^k$ $\\ (|z|>3)$",
    "$f(z)=\\frac1z\\cdot\\frac1z\\sum\\frac{3^k}{z^k}=\\sum_{k=0}^\\infty\\frac{3^k}{z^{k+2}}$"
   ]
  },
  {
   "id": "F2-26",
   "lv": 2,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 예제 유형 · 새 문제",
   "q": "$f(z)=e^{2z}$ 을 $z_0=1$ 중심의 테일러 급수로 전개하고 수렴 반지름을 쓰시오.",
   "hint": "$e^{2z}=e^2e^{2(z-1)}$ 로 쓰고 $e^w=\\sum\\frac{w^k}{k!}$ 에 $w=2(z-1)$.",
   "ans": "$e^{2z}=e^2\\sum_{k=0}^\\infty\\dfrac{2^k}{k!}(z-1)^k$, 수렴 반지름 $\\infty$",
   "sol": [
    "$e^{2z}=e^{2}e^{2(z-1)}=e^2\\sum_{k=0}^\\infty\\frac{2^k(z-1)^k}{k!}$",
    "$e^{2z}$ 는 전해석함수라 수렴 반지름은 $\\infty$"
   ]
  },
  {
   "id": "F2-27",
   "lv": 2,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 예제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{z}{(z-1)(z+3)}\\,dz$ 를 유수 정리로 구하시오.",
   "hint": "원 안의 극점은 $z=1$ 뿐이에요($|-3|>2$).",
   "ans": "$\\dfrac{\\pi i}{2}$",
   "sol": [
    "원 안의 극점 $z=1$ (1차), $\\ \\operatorname{Res}(f,1)=\\frac{1}{1+3}=\\frac14$",
    "$\\oint=2\\pi i\\cdot\\frac14=\\frac{\\pi i}2$"
   ]
  },
  {
   "id": "F2-28",
   "lv": 2,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z^2(z-1)}$ 에 대하여 $\\operatorname{Res}(f,0)$, $\\operatorname{Res}(f,1)$ 을 구하고, 양의 방향 원 $|z|=\\frac12$ 위의 적분 $\\displaystyle\\oint f(z)\\,dz$ 를 구하시오.",
   "hint": "$z=0$ 은 2차 극점: $\\operatorname{Res}=\\lim_{z\\to0}\\frac{d}{dz}\\left[z^2f(z)\\right]$. 원 $|z|=\\frac12$ 안에는 $z=0$ 만 있어요.",
   "ans": "$\\operatorname{Res}(f,0)=-1$, $\\ \\operatorname{Res}(f,1)=1$, $\\ \\oint_{|z|=1/2}f\\,dz=-2\\pi i$",
   "sol": [
    "$\\operatorname{Res}(f,0)=\\frac{d}{dz}\\frac1{z-1}\\Big|_{z=0}=-\\frac1{(z-1)^2}\\Big|_0=-1$",
    "$\\operatorname{Res}(f,1)=\\frac1{1^2}=1$",
    "$|z|=\\frac12$ 안에는 $z=0$ 만 → $2\\pi i\\cdot(-1)=-2\\pi i$"
   ]
  },
  {
   "id": "F2-29",
   "lv": 2,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 예제 유형 · 새 문제",
   "q": "복소적분을 이용해 $\\displaystyle\\int_0^{2\\pi}\\frac{d\\theta}{2+\\cos\\theta}$ 를 구하시오.",
   "hint": "$z=e^{i\\theta}$: $\\cos\\theta=\\frac{z+z^{-1}}2$, $d\\theta=\\frac{dz}{iz}$ 로 단위원 위의 적분으로 바꿔요.",
   "ans": "$\\dfrac{2\\pi}{\\sqrt3}=\\dfrac{2\\sqrt3\\,\\pi}{3}$",
   "sol": [
    "$\\int_0^{2\\pi}\\frac{d\\theta}{2+\\cos\\theta}=\\oint_{|z|=1}\\frac{2\\,dz}{i(z^2+4z+1)}$",
    "$z^2+4z+1=0$ → $z=-2\\pm\\sqrt3$, 단위원 안은 $z_1=-2+\\sqrt3$",
    "$\\operatorname{Res}=\\frac{2}{i(2z_1+4)}=\\frac{2}{2\\sqrt3\\,i}$ → $2\\pi i\\cdot\\frac1{\\sqrt3\\,i}=\\frac{2\\pi}{\\sqrt3}$"
   ]
  },
  {
   "id": "F2-30",
   "lv": 2,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 예제 유형 · 새 문제",
   "q": "유수 정리를 이용해 $\\displaystyle\\int_{-\\infty}^{\\infty}\\frac{dx}{(x^2+1)^2}$ 을 구하시오.",
   "hint": "상반평면의 극점 $z=i$ 는 2차 극점이에요. $\\operatorname{Res}=\\frac{d}{dz}\\left[\\frac{1}{(z+i)^2}\\right]_{z=i}$.",
   "ans": "$\\dfrac\\pi2$",
   "sol": [
    "$\\frac{1}{(z^2+1)^2}=\\frac{1}{(z-i)^2(z+i)^2}$, 상반평면 극점 $z=i$ (2차)",
    "$\\operatorname{Res}=-\\frac{2}{(z+i)^3}\\Big|_{z=i}=-\\frac{2}{(2i)^3}=\\frac{1}{4i}$",
    "$\\int_{-\\infty}^\\infty\\frac{dx}{(x^2+1)^2}=2\\pi i\\cdot\\frac1{4i}=\\frac\\pi2$"
   ]
  },
  {
   "id": "F2-31",
   "lv": 2,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 예제 유형 · 새 문제",
   "q": "구간 $[0,\\pi]$ 에서 $f_1(x)=\\cos x$ 와 $f_2(x)=\\sin^2x$ 가 직교함을 보이고, $\\|f_1\\|$ 과 $\\|f_2\\|$ 를 구하시오.",
   "hint": "$\\cos x\\sin^2x$ 는 $u=\\sin x$ 치환. $\\sin^4x=\\left(\\frac{1-\\cos2x}{2}\\right)^2$ 으로 차수를 낮춰요.",
   "ans": "$(f_1,f_2)=0$, $\\ \\|f_1\\|=\\sqrt{\\dfrac\\pi2}$, $\\ \\|f_2\\|=\\sqrt{\\dfrac{3\\pi}8}$",
   "sol": [
    "$(f_1,f_2)=\\int_0^\\pi\\sin^2x\\cos x\\,dx=\\left[\\frac{\\sin^3x}{3}\\right]_0^\\pi=0$",
    "$\\|f_1\\|^2=\\int_0^\\pi\\cos^2x\\,dx=\\frac\\pi2$",
    "$\\|f_2\\|^2=\\int_0^\\pi\\sin^4x\\,dx=\\int_0^\\pi\\left(\\frac38-\\frac{\\cos2x}{2}+\\frac{\\cos4x}{8}\\right)dx=\\frac{3\\pi}{8}$"
   ]
  },
  {
   "id": "F2-32",
   "lv": 2,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "숙제 12.1 #11 유형 · 새 문제",
   "q": "집합 $\\left\\{1,\\ \\cos\\dfrac{n\\pi x}{3}\\right\\}\\ (n=1,2,3,\\dots)$ 이 구간 $[0,3]$ 에서 직교집합임을 보이고, 각 함수의 노름을 구하시오.",
   "hint": "$\\cos a\\cos b=\\frac12[\\cos(a-b)+\\cos(a+b)]$ 로 바꿔 적분해요. $m\\ne n$ 이면 $\\sin(m\\pm n)\\pi=0$.",
   "ans": "서로 다른 두 함수의 내적은 모두 $0$, $\\ \\|1\\|=\\sqrt3$, $\\ \\left\\|\\cos\\dfrac{n\\pi x}{3}\\right\\|=\\sqrt{\\dfrac32}$",
   "sol": [
    "$\\left(1,\\cos\\frac{n\\pi x}3\\right)=\\int_0^3\\cos\\frac{n\\pi x}{3}\\,dx=\\frac{3}{n\\pi}\\sin n\\pi=0$",
    "$m\\ne n$: $\\int_0^3\\cos\\frac{m\\pi x}3\\cos\\frac{n\\pi x}{3}\\,dx=\\frac12\\left[\\frac{3\\sin(m-n)\\pi}{(m-n)\\pi}+\\frac{3\\sin(m+n)\\pi}{(m+n)\\pi}\\right]=0$",
    "$\\|1\\|^2=\\int_0^3dx=3$, $\\ \\left\\|\\cos\\frac{n\\pi x}{3}\\right\\|^2=\\int_0^3\\frac{1+\\cos\\frac{2n\\pi x}3}{2}\\,dx=\\frac32$"
   ]
  },
  {
   "id": "F2-33",
   "lv": 2,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 예제 유형 · 새 문제",
   "q": "$P_1(x)=x$ 와 $P_3(x)=\\tfrac12(5x^3-3x)$ 는 구간 $[-1,1]$ 에서 직교한다. $x^3=c_1P_1(x)+c_3P_3(x)$ 의 계수 $c_1,\\ c_3$ 를 일반화된 푸리에 계수 공식으로 구하시오.",
   "hint": "$c_n=\\dfrac{(f,P_n)}{\\|P_n\\|^2}$. $\\|P_1\\|^2=\\frac23$, $\\|P_3\\|^2=\\frac27$ 이에요.",
   "ans": "$c_1=\\dfrac35$, $\\ c_3=\\dfrac25$",
   "sol": [
    "$(x^3,P_1)=\\int_{-1}^1x^4\\,dx=\\frac25$ → $c_1=\\frac{2/5}{2/3}=\\frac35$",
    "$(x^3,P_3)=\\frac12\\int_{-1}^1(5x^6-3x^4)\\,dx=\\frac12\\left(\\frac{10}7-\\frac65\\right)=\\frac4{35}$ → $c_3=\\frac{4/35}{2/7}=\\frac25$",
    "확인: $\\frac35x+\\frac25\\cdot\\frac{5x^3-3x}{2}=x^3$"
   ]
  },
  {
   "id": "F2-34",
   "lv": 2,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 예제 유형 · 새 문제",
   "q": "구간 $[-1,1]$ 에서 $f_1(x)=x$ 와 $f_2(x)=x+cx^3$ 이 직교하도록 상수 $c$ 를 정하시오.",
   "hint": "$(f_1,f_2)=\\int_{-1}^1(x^2+cx^4)\\,dx=0$ 을 $c$ 에 대해 풀어요.",
   "ans": "$c=-\\dfrac53$",
   "sol": [
    "$\\int_{-1}^1(x^2+cx^4)\\,dx=\\frac23+\\frac{2c}{5}$",
    "$\\frac23+\\frac{2c}5=0$ → $c=-\\frac53$ ($f_2=x-\\frac53x^3$ 은 $P_3$ 의 상수배)"
   ]
  },
  {
   "id": "F2-35",
   "lv": 2,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 예제 유형 · 새 문제",
   "q": "직교집합 $\\left\\{1,\\ \\cos\\dfrac{n\\pi x}{2},\\ \\sin\\dfrac{n\\pi x}{2}\\right\\}_{n\\ge1}$ (구간 $[-2,2]$) 의 각 함수의 노름을 구하고, 정규직교집합으로 바꾸시오.",
   "hint": "각 함수를 자기 노름으로 나누면 돼요. $\\int_{-p}^{p}\\cos^2\\frac{n\\pi x}{p}\\,dx=p$.",
   "ans": "$\\|1\\|=2$, $\\ \\left\\|\\cos\\frac{n\\pi x}2\\right\\|=\\left\\|\\sin\\frac{n\\pi x}2\\right\\|=\\sqrt2$ → $\\left\\{\\dfrac12,\\ \\dfrac{1}{\\sqrt2}\\cos\\dfrac{n\\pi x}{2},\\ \\dfrac{1}{\\sqrt2}\\sin\\dfrac{n\\pi x}{2}\\right\\}$",
   "sol": [
    "$\\|1\\|^2=\\int_{-2}^2dx=4$ → $\\|1\\|=2$",
    "$\\left\\|\\cos\\frac{n\\pi x}{2}\\right\\|^2=\\int_{-2}^2\\frac{1+\\cos n\\pi x}{2}\\,dx=2$, 사인도 같아요 → 노름 $\\sqrt2$",
    "각 함수를 노름으로 나눠 $\\frac12,\\ \\frac{1}{\\sqrt2}\\cos\\frac{n\\pi x}2,\\ \\frac1{\\sqrt2}\\sin\\frac{n\\pi x}{2}$"
   ]
  },
  {
   "id": "F2-36",
   "lv": 2,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 예제 1 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}0,&amp;-1\\lt x\\lt 0\\\\x,&amp;0\\le x\\lt 1\\end{cases}$ 의 푸리에 급수를 구하시오. ($p=1$)",
   "hint": "$a_0=\\int_{-1}^1f\\,dx$, $a_n=\\int_0^1x\\cos n\\pi x\\,dx$, $b_n=\\int_0^1x\\sin n\\pi x\\,dx$ 를 각각 부분적분해요.",
   "ans": "$f(x)\\sim\\dfrac14+\\sum_{n=1}^\\infty\\left[\\dfrac{(-1)^n-1}{n^2\\pi^2}\\cos n\\pi x+\\dfrac{(-1)^{n+1}}{n\\pi}\\sin n\\pi x\\right]$",
   "sol": [
    "$a_0=\\int_0^1x\\,dx=\\frac12$ → 상수항 $\\frac14$",
    "$a_n=\\left[\\frac{x\\sin n\\pi x}{n\\pi}\\right]_0^1+\\left[\\frac{\\cos n\\pi x}{n^2\\pi^2}\\right]_0^1=\\frac{(-1)^n-1}{n^2\\pi^2}$",
    "$b_n=\\left[-\\frac{x\\cos n\\pi x}{n\\pi}\\right]_0^1+\\left[\\frac{\\sin n\\pi x}{n^2\\pi^2}\\right]_0^1=\\frac{(-1)^{n+1}}{n\\pi}$"
   ]
  },
  {
   "id": "F2-37",
   "lv": 2,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 예제 유형 · 새 문제",
   "q": "$f(x)=x^2\\ (-1\\lt x\\lt 1)$ 의 푸리에 급수를 구하고, $x=0$ 을 대입해 $\\displaystyle\\sum_{n=1}^\\infty\\frac{(-1)^{n+1}}{n^2}$ 의 값을 구하시오.",
   "hint": "우함수, $p=1$: $a_0=2\\int_0^1x^2\\,dx$, $a_n=2\\int_0^1x^2\\cos n\\pi x\\,dx$ (부분적분 두 번).",
   "ans": "$x^2\\sim\\dfrac13+\\dfrac{4}{\\pi^2}\\sum_{n=1}^\\infty\\dfrac{(-1)^n}{n^2}\\cos n\\pi x$, $\\ \\sum_{n=1}^\\infty\\dfrac{(-1)^{n+1}}{n^2}=\\dfrac{\\pi^2}{12}$",
   "sol": [
    "$a_0=\\frac23$ → 상수항 $\\frac13$, $\\ b_n=0$",
    "$a_n=2\\left[\\frac{2x\\cos n\\pi x}{n^2\\pi^2}\\right]_0^1=\\frac{4(-1)^n}{n^2\\pi^2}$ (나머지 경계항은 $\\sin n\\pi=0$)",
    "$x=0$ (연속): $0=\\frac13+\\frac4{\\pi^2}\\sum\\frac{(-1)^n}{n^2}$ → $\\sum\\frac{(-1)^{n+1}}{n^2}=\\frac{\\pi^2}{12}$"
   ]
  },
  {
   "id": "F2-38",
   "lv": 2,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 예제 유형 · 새 문제",
   "q": "$f(x)=\\pi^2-x^2\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하시오.",
   "hint": "우함수라 $b_n=0$. $a_n=\\frac2\\pi\\int_0^\\pi(\\pi^2-x^2)\\cos nx\\,dx$ 에서 $\\pi^2\\cos nx$ 부분은 적분하면 $0$ 이에요.",
   "ans": "$\\pi^2-x^2\\sim\\dfrac{2\\pi^2}{3}+4\\sum_{n=1}^\\infty\\dfrac{(-1)^{n+1}}{n^2}\\cos nx$",
   "sol": [
    "$a_0=\\frac2\\pi\\left(\\pi^3-\\frac{\\pi^3}{3}\\right)=\\frac{4\\pi^2}{3}$ → 상수항 $\\frac{2\\pi^2}{3}$",
    "$a_n=-\\frac2\\pi\\int_0^\\pi x^2\\cos nx\\,dx=-\\frac2\\pi\\cdot\\frac{2\\pi(-1)^n}{n^2}=\\frac{4(-1)^{n+1}}{n^2}$"
   ]
  },
  {
   "id": "F2-39",
   "lv": 2,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 수렴 정리 · 새 문제",
   "q": "$f(x)=\\begin{cases}-x,&amp;-2\\lt x\\lt 0\\\\1,&amp;0\\le x\\lt 2\\end{cases}$ 의 푸리에 급수(주기 $4$)가 $x=0$, $x=1$, $x=2$ 에서 수렴하는 값을 각각 구하시오.",
   "hint": "연속인 점은 함숫값, 불연속점은 좌·우극한의 평균. $x=2$ 에서는 $f(2-)$ 와 $f(-2+)$ 를 써요.",
   "ans": "$x=0$: $\\dfrac12$,&emsp;$x=1$: $1$,&emsp;$x=2$: $\\dfrac32$",
   "sol": [
    "$x=0$: $f(0-)=0$, $f(0+)=1$ → $\\frac12$",
    "$x=1$: 연속 → $f(1)=1$",
    "$x=2$: $f(2-)=1$, 주기 확장으로 $f(2+)=f(-2+)=2$ → $\\frac{1+2}{2}=\\frac32$"
   ]
  },
  {
   "id": "F2-40",
   "lv": 2,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 예제 유형 · 새 문제",
   "q": "$f(x)=\\cos^2x\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하시오.",
   "hint": "적분하지 않아도 돼요. 반각공식 $\\cos^2x=\\frac{1+\\cos2x}{2}$ 가 곧 푸리에 급수예요.",
   "ans": "$\\cos^2x=\\dfrac12+\\dfrac12\\cos2x$ $\\ (a_0=1,\\ a_2=\\tfrac12$, 나머지 계수 $0)$",
   "sol": [
    "$\\cos^2x=\\frac12+\\frac12\\cos2x$ 는 이미 유한한 삼각급수",
    "푸리에 급수는 유일하므로 $\\frac{a_0}{2}=\\frac12$, $a_2=\\frac12$, 그 밖의 $a_n=b_n=0$"
   ]
  },
  {
   "id": "F2-41",
   "lv": 2,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 예제 유형 · 새 문제",
   "q": "$f(x)=x^2+x\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하시오.",
   "hint": "우함수 부분 $x^2$ 은 코사인 항만, 기함수 부분 $x$ 는 사인 항만 만들어요. 따로 구해 더해요.",
   "ans": "$x^2+x\\sim\\dfrac{\\pi^2}{3}+\\sum_{n=1}^\\infty\\left[\\dfrac{4(-1)^n}{n^2}\\cos nx+\\dfrac{2(-1)^{n+1}}{n}\\sin nx\\right]$",
   "sol": [
    "$x^2$: $a_0=\\frac2\\pi\\int_0^\\pi x^2\\,dx=\\frac{2\\pi^2}{3}$, $\\ a_n=\\frac2\\pi\\int_0^\\pi x^2\\cos nx\\,dx=\\frac{4(-1)^n}{n^2}$",
    "$x$: $b_n=\\frac2\\pi\\int_0^\\pi x\\sin nx\\,dx=\\frac{2(-1)^{n+1}}{n}$",
    "선형성으로 두 급수를 더해요."
   ]
  },
  {
   "id": "F2-42",
   "lv": 2,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 예제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}-1,&amp;-\\pi\\lt x\\lt 0\\\\1,&amp;0\\lt x\\lt \\pi\\end{cases}$ 의 푸리에 급수 $\\dfrac4\\pi\\displaystyle\\sum_{k=0}^\\infty\\frac{\\sin(2k+1)x}{2k+1}$ 에 $x=\\dfrac\\pi2$ 를 대입해 $\\displaystyle\\sum_{k=0}^\\infty\\frac{(-1)^k}{2k+1}$ 의 값을 구하시오.",
   "hint": "$x=\\frac\\pi2$ 는 연속인 점이라 급수의 합이 $f\\left(\\frac\\pi2\\right)=1$ 이에요. $\\sin\\frac{(2k+1)\\pi}{2}=(-1)^k$.",
   "ans": "$\\dfrac\\pi4$",
   "sol": [
    "$x=\\frac\\pi2$ 에서 $f$ 는 연속 → $1=\\frac4\\pi\\sum_{k=0}^\\infty\\frac{\\sin\\frac{(2k+1)\\pi}2}{2k+1}=\\frac4\\pi\\sum_{k=0}^\\infty\\frac{(-1)^k}{2k+1}$",
    "$\\sum_{k=0}^\\infty\\frac{(-1)^k}{2k+1}=1-\\frac13+\\frac15-\\cdots=\\frac\\pi4$"
   ]
  },
  {
   "id": "F2-43",
   "lv": 2,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 예제 유형 · 새 문제",
   "q": "$f(x)=\\pi-x\\ (0\\lt x\\lt \\pi)$ 를 푸리에 코사인 급수로 전개하시오.",
   "hint": "$a_0=\\frac2\\pi\\int_0^\\pi(\\pi-x)\\,dx$, $\\ a_n=\\frac2\\pi\\int_0^\\pi(\\pi-x)\\cos nx\\,dx$.",
   "ans": "$\\pi-x\\sim\\dfrac\\pi2+\\dfrac2\\pi\\sum_{n=1}^\\infty\\dfrac{1-(-1)^n}{n^2}\\cos nx=\\dfrac\\pi2+\\dfrac4\\pi\\sum_{k=1}^\\infty\\dfrac{\\cos(2k-1)x}{(2k-1)^2}$",
   "sol": [
    "$a_0=\\frac2\\pi\\cdot\\frac{\\pi^2}{2}=\\pi$ → 상수항 $\\frac\\pi2$",
    "$a_n=\\frac2\\pi\\left[\\frac{(\\pi-x)\\sin nx}{n}\\right]_0^\\pi+\\frac{2}{n\\pi}\\int_0^\\pi\\sin nx\\,dx=\\frac{2(1-(-1)^n)}{\\pi n^2}$",
    "홀수 $n$ 만 남아 $\\frac{4}{\\pi n^2}$"
   ]
  },
  {
   "id": "F2-44",
   "lv": 2,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 예제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;0\\lt x\\lt \\frac12\\\\0,&amp;\\frac12\\lt x\\lt 1\\end{cases}$ 을 푸리에 코사인 급수로 전개하시오.",
   "hint": "$L=1$: $a_n=2\\int_0^1f(x)\\cos n\\pi x\\,dx=2\\int_0^{1/2}\\cos n\\pi x\\,dx$.",
   "ans": "$f(x)\\sim\\dfrac12+\\dfrac2\\pi\\sum_{n=1}^\\infty\\dfrac{\\sin\\frac{n\\pi}{2}}{n}\\cos n\\pi x$",
   "sol": [
    "$a_0=2\\int_0^{1/2}dx=1$ → 상수항 $\\frac12$",
    "$a_n=2\\left[\\frac{\\sin n\\pi x}{n\\pi}\\right]_0^{1/2}=\\frac{2}{n\\pi}\\sin\\frac{n\\pi}2$ (짝수 $n$ 은 $0$, 홀수 $n$ 은 $\\pm\\frac{2}{n\\pi}$)"
   ]
  },
  {
   "id": "F2-45",
   "lv": 2,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 예제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;0\\lt x\\lt \\frac12\\\\0,&amp;\\frac12\\lt x\\lt 1\\end{cases}$ 을 푸리에 사인 급수로 전개하시오.",
   "hint": "$b_n=2\\int_0^{1/2}\\sin n\\pi x\\,dx$.",
   "ans": "$f(x)\\sim\\dfrac2\\pi\\sum_{n=1}^\\infty\\dfrac{1-\\cos\\frac{n\\pi}{2}}{n}\\sin n\\pi x$",
   "sol": [
    "$b_n=2\\left[-\\frac{\\cos n\\pi x}{n\\pi}\\right]_0^{1/2}=\\frac{2}{n\\pi}\\left(1-\\cos\\frac{n\\pi}{2}\\right)$",
    "$n=1,2,3,4$ 에서 $1-\\cos\\frac{n\\pi}2=1,\\ 2,\\ 1,\\ 0$ 이 반복돼요."
   ]
  },
  {
   "id": "F2-46",
   "lv": 2,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 반구간 전개 · 새 문제",
   "q": "$f(x)=x\\ (0\\lt x\\lt \\pi)$ 를 주기 $\\pi$ 인 푸리에 급수(코사인·사인을 모두 쓰는 반구간 전개)로 나타내시오.",
   "hint": "주기 $2p=\\pi$ → $p=\\frac\\pi2$. 구간 $(0,\\pi)$ 에서 $a_n=\\frac2\\pi\\int_0^\\pi x\\cos2nx\\,dx$, $b_n=\\frac2\\pi\\int_0^\\pi x\\sin2nx\\,dx$.",
   "ans": "$x\\sim\\dfrac\\pi2-\\sum_{n=1}^\\infty\\dfrac{\\sin2nx}{n}$",
   "sol": [
    "$a_0=\\frac2\\pi\\int_0^\\pi x\\,dx=\\pi$ → 상수항 $\\frac\\pi2$",
    "$a_n=\\frac2\\pi\\left[\\frac{x\\sin2nx}{2n}+\\frac{\\cos2nx}{4n^2}\\right]_0^\\pi=0$",
    "$b_n=\\frac2\\pi\\left[-\\frac{x\\cos2nx}{2n}+\\frac{\\sin2nx}{4n^2}\\right]_0^\\pi=\\frac2\\pi\\cdot\\left(-\\frac{\\pi}{2n}\\right)=-\\frac1n$"
   ]
  },
  {
   "id": "F2-47",
   "lv": 2,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 예제 유형 · 새 문제",
   "q": "$f(x)=\\sin x\\ (0\\lt x\\lt \\pi)$ 를 푸리에 코사인 급수로 전개하시오.",
   "hint": "$\\sin x\\cos nx=\\frac12[\\sin(1+n)x+\\sin(1-n)x]$. $n=1$ 은 따로 계산해요.",
   "ans": "$\\sin x\\sim\\dfrac2\\pi-\\dfrac4\\pi\\sum_{k=1}^\\infty\\dfrac{\\cos2kx}{4k^2-1}$",
   "sol": [
    "$a_0=\\frac4\\pi$ → 상수항 $\\frac2\\pi$, $\\ a_1=\\frac1\\pi\\int_0^\\pi\\sin2x\\,dx=0$",
    "$n\\ge2$: $a_n=\\frac1\\pi\\left[-\\frac{\\cos(1+n)x}{1+n}-\\frac{\\cos(1-n)x}{1-n}\\right]_0^\\pi=\\frac{2(1+(-1)^n)}{\\pi(1-n^2)}$",
    "홀수 $n$ 은 $0$, 짝수 $n=2k$ 는 $-\\frac{4}{\\pi(4k^2-1)}$"
   ]
  },
  {
   "id": "F2-48",
   "lv": 2,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 예제 유형 · 새 문제",
   "q": "$f(x)=x\\ (0\\lt x\\lt 2)$ 의 코사인 급수 $x\\sim1-\\dfrac{8}{\\pi^2}\\displaystyle\\sum_{k=1}^\\infty\\frac{1}{(2k-1)^2}\\cos\\frac{(2k-1)\\pi x}{2}$ 에 $x=0$ 을 대입해 $\\displaystyle\\sum_{k=1}^\\infty\\frac{1}{(2k-1)^2}$ 을 구하시오.",
   "hint": "우함수 확장 $|x|$ 는 $x=0$ 에서 연속이라 급수의 합이 $0$ 이에요.",
   "ans": "$\\dfrac{\\pi^2}{8}$",
   "sol": [
    "우함수 확장은 $x=0$ 에서 연속 → $0=1-\\frac{8}{\\pi^2}\\sum_{k=1}^\\infty\\frac{1}{(2k-1)^2}$",
    "$\\sum_{k=1}^\\infty\\frac{1}{(2k-1)^2}=\\frac{\\pi^2}{8}$"
   ]
  },
  {
   "id": "F2-49",
   "lv": 2,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 예제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}x,&amp;0\\lt x\\lt 1\\\\0,&amp;x\\lt 0\\ \\text{또는}\\ x>1\\end{cases}$ 의 푸리에 적분 표현을 구하시오.",
   "hint": "대칭이 없어요. $A(\\alpha)=\\int_0^1x\\cos\\alpha x\\,dx$, $B(\\alpha)=\\int_0^1x\\sin\\alpha x\\,dx$ 를 부분적분으로 구해요.",
   "ans": "$f(x)=\\dfrac1\\pi\\displaystyle\\int_0^\\infty\\left[\\frac{\\alpha\\sin\\alpha+\\cos\\alpha-1}{\\alpha^2}\\cos\\alpha x+\\frac{\\sin\\alpha-\\alpha\\cos\\alpha}{\\alpha^2}\\sin\\alpha x\\right]d\\alpha$",
   "sol": [
    "$A(\\alpha)=\\left[\\frac{x\\sin\\alpha x}{\\alpha}+\\frac{\\cos\\alpha x}{\\alpha^2}\\right]_0^1=\\frac{\\alpha\\sin\\alpha+\\cos\\alpha-1}{\\alpha^2}$",
    "$B(\\alpha)=\\left[-\\frac{x\\cos\\alpha x}{\\alpha}+\\frac{\\sin\\alpha x}{\\alpha^2}\\right]_0^1=\\frac{\\sin\\alpha-\\alpha\\cos\\alpha}{\\alpha^2}$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty[A(\\alpha)\\cos\\alpha x+B(\\alpha)\\sin\\alpha x]\\,d\\alpha$"
   ]
  },
  {
   "id": "F2-50",
   "lv": 2,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 숫자 바꾼 문제",
   "q": "$f(x)=xe^{-3x}\\ (x>0)$ 의 푸리에 코사인 적분 표현을 구하시오.",
   "hint": "$\\int_0^\\infty xe^{-(3-i\\alpha)x}\\,dx=\\frac{1}{(3-i\\alpha)^2}$ 의 실수부를 취하면 편해요.",
   "ans": "$xe^{-3x}=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{9-\\alpha^2}{(9+\\alpha^2)^2}\\cos\\alpha x\\,d\\alpha$",
   "sol": [
    "$A(\\alpha)=\\int_0^\\infty xe^{-3x}\\cos\\alpha x\\,dx=\\operatorname{Re}\\frac{1}{(3-i\\alpha)^2}=\\operatorname{Re}\\frac{(3+i\\alpha)^2}{(9+\\alpha^2)^2}=\\frac{9-\\alpha^2}{(9+\\alpha^2)^2}$",
    "$f(x)=\\frac2\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha$"
   ]
  },
  {
   "id": "F2-51",
   "lv": 2,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 예제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;1\\lt x\\lt 2\\\\0,&amp;0\\lt x\\lt 1\\ \\text{또는}\\ x>2\\end{cases}$ 의 푸리에 코사인 적분 표현을 구하시오.",
   "hint": "$A(\\alpha)=\\int_0^\\infty f(x)\\cos\\alpha x\\,dx=\\int_1^2\\cos\\alpha x\\,dx$.",
   "ans": "$f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\sin2\\alpha-\\sin\\alpha}{\\alpha}\\cos\\alpha x\\,d\\alpha$",
   "sol": [
    "$A(\\alpha)=\\left[\\frac{\\sin\\alpha x}{\\alpha}\\right]_1^2=\\frac{\\sin2\\alpha-\\sin\\alpha}{\\alpha}$",
    "$f(x)=\\frac2\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha$ ($x=1,\\ 2$ 에서는 $\\frac12$ 로 수렴)"
   ]
  },
  {
   "id": "F2-52",
   "lv": 2,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 예제 유형 · 새 문제",
   "q": "$f(x)=e^{-3|x|}$ 의 푸리에 적분 표현을 구하고, 이를 이용해 $\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha}{9+\\alpha^2}\\,d\\alpha$ 를 구하시오.",
   "hint": "우함수: $A(\\alpha)=2\\int_0^\\infty e^{-3x}\\cos\\alpha x\\,dx$. 표현식에 $x=1$ 을 넣어요.",
   "ans": "$e^{-3|x|}=\\dfrac6\\pi\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha x}{9+\\alpha^2}\\,d\\alpha$, $\\ \\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha}{9+\\alpha^2}\\,d\\alpha=\\dfrac{\\pi}{6e^3}$",
   "sol": [
    "$A(\\alpha)=2\\cdot\\frac{3}{9+\\alpha^2}=\\frac{6}{9+\\alpha^2}$, $B(\\alpha)=0$",
    "$e^{-3|x|}=\\frac1\\pi\\int_0^\\infty\\frac{6\\cos\\alpha x}{9+\\alpha^2}\\,d\\alpha$",
    "$x=1$: $e^{-3}=\\frac6\\pi\\int_0^\\infty\\frac{\\cos\\alpha}{9+\\alpha^2}\\,d\\alpha$ → $\\frac{\\pi}{6e^3}$"
   ]
  },
  {
   "id": "F2-53",
   "lv": 2,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 예제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;|x|\\lt 2\\\\0,&amp;|x|>2\\end{cases}$ 의 푸리에 적분 표현 $f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\sin2\\alpha\\cos\\alpha x}{\\alpha}\\,d\\alpha$ 를 이용해 $\\displaystyle\\int_0^\\infty\\frac{\\sin2\\alpha\\cos\\alpha}{\\alpha}\\,d\\alpha$ 를 구하시오.",
   "hint": "$x=1$ 은 $f$ 가 연속인 점이고 $f(1)=1$ 이에요.",
   "ans": "$\\dfrac\\pi2$",
   "sol": [
    "$x=1$: $1=\\frac2\\pi\\int_0^\\infty\\frac{\\sin2\\alpha\\cos\\alpha}{\\alpha}\\,d\\alpha$",
    "$\\int_0^\\infty\\frac{\\sin2\\alpha\\cos\\alpha}{\\alpha}\\,d\\alpha=\\frac\\pi2$"
   ]
  },
  {
   "id": "F2-54",
   "lv": 2,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 예제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;0\\lt x\\lt 2\\\\0,&amp;x>2\\end{cases}$ 의 푸리에 사인 적분 표현을 구하고, $x=1$ 을 대입해 $\\displaystyle\\int_0^\\infty\\frac{(1-\\cos2\\alpha)\\sin\\alpha}{\\alpha}\\,d\\alpha$ 를 구하시오.",
   "hint": "$B(\\alpha)=\\int_0^2\\sin\\alpha x\\,dx$. $x=1$ 은 연속인 점이에요.",
   "ans": "$f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{1-\\cos2\\alpha}{\\alpha}\\sin\\alpha x\\,d\\alpha$, 적분값 $\\dfrac\\pi2$",
   "sol": [
    "$B(\\alpha)=\\left[-\\frac{\\cos\\alpha x}{\\alpha}\\right]_0^2=\\frac{1-\\cos2\\alpha}{\\alpha}$",
    "$x=1$: $f(1)=1=\\frac2\\pi\\int_0^\\infty\\frac{(1-\\cos2\\alpha)\\sin\\alpha}{\\alpha}\\,d\\alpha$ → $\\frac\\pi2$"
   ]
  },
  {
   "id": "F2-55",
   "lv": 2,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 예제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}0,&amp;x\\lt 0\\\\e^{-x},&amp;x>0\\end{cases}$ 의 푸리에 적분 표현 $f(x)=\\dfrac1\\pi\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha x+\\alpha\\sin\\alpha x}{1+\\alpha^2}\\,d\\alpha$ 를 이용해 $\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha+\\alpha\\sin\\alpha}{1+\\alpha^2}\\,d\\alpha$ 를 구하시오.",
   "hint": "$x=1$ 을 대입해요. $f(1)=e^{-1}$.",
   "ans": "$\\dfrac\\pi e$",
   "sol": [
    "$x=1$ (연속): $e^{-1}=\\frac1\\pi\\int_0^\\infty\\frac{\\cos\\alpha+\\alpha\\sin\\alpha}{1+\\alpha^2}\\,d\\alpha$",
    "적분값 $=\\pi e^{-1}=\\frac\\pi e$"
   ]
  },
  {
   "id": "F2-56",
   "lv": 2,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 예제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1-|x|,&amp;|x|\\lt 1\\\\0,&amp;|x|>1\\end{cases}$ 의 푸리에 적분 표현을 구하고, $x=0$ 을 대입해 $\\displaystyle\\int_0^\\infty\\frac{1-\\cos\\alpha}{\\alpha^2}\\,d\\alpha$ 를 구하시오.",
   "hint": "우함수: $A(\\alpha)=2\\int_0^1(1-x)\\cos\\alpha x\\,dx$. $f(0)=1$.",
   "ans": "$f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{1-\\cos\\alpha}{\\alpha^2}\\cos\\alpha x\\,d\\alpha$, 적분값 $\\dfrac\\pi2$",
   "sol": [
    "$A(\\alpha)=2\\left[\\frac{(1-x)\\sin\\alpha x}{\\alpha}\\right]_0^1+\\frac2\\alpha\\int_0^1\\sin\\alpha x\\,dx=\\frac{2(1-\\cos\\alpha)}{\\alpha^2}$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha=\\frac2\\pi\\int_0^\\infty\\frac{1-\\cos\\alpha}{\\alpha^2}\\cos\\alpha x\\,d\\alpha$",
    "$x=0$: $1=\\frac2\\pi\\int_0^\\infty\\frac{1-\\cos\\alpha}{\\alpha^2}\\,d\\alpha$ → $\\frac\\pi2$"
   ]
  },
  {
   "id": "F2-57",
   "lv": 2,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 예제 유형 · 새 문제",
   "q": "$f(x)=xe^{-x}\\ (x>0)$ 의 푸리에 사인 변환 $\\mathcal F_s\\{f(x)\\}$ 를 구하시오.",
   "hint": "$\\int_0^\\infty xe^{-(1-i\\alpha)x}\\,dx=\\frac{1}{(1-i\\alpha)^2}$ 의 허수부를 취해요.",
   "ans": "$\\mathcal F_s\\{xe^{-x}\\}=\\dfrac{2\\alpha}{(1+\\alpha^2)^2}$",
   "sol": [
    "$\\int_0^\\infty xe^{-x}e^{i\\alpha x}\\,dx=\\frac{1}{(1-i\\alpha)^2}=\\frac{(1+i\\alpha)^2}{(1+\\alpha^2)^2}=\\frac{1-\\alpha^2+2i\\alpha}{(1+\\alpha^2)^2}$",
    "허수부: $\\mathcal F_s\\{xe^{-x}\\}=\\frac{2\\alpha}{(1+\\alpha^2)^2}$"
   ]
  },
  {
   "id": "F2-58",
   "lv": 2,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 예제 유형 · 새 문제",
   "q": "교재 정의 $\\mathcal F\\{f(x)\\}=\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}\\,dx$ 로 $f(x)=xe^{-|x|}$ 의 푸리에 변환을 구하시오.",
   "hint": "$f$ 는 기함수라 $\\cos\\alpha x$ 부분은 $0$, $\\ \\mathcal F\\{f\\}=2i\\int_0^\\infty xe^{-x}\\sin\\alpha x\\,dx$ 예요.",
   "ans": "$\\mathcal F\\{xe^{-|x|}\\}=\\dfrac{4i\\alpha}{(1+\\alpha^2)^2}$",
   "sol": [
    "기함수 × $\\cos\\alpha x$ 의 적분은 $0$ → $\\mathcal F\\{f\\}=i\\int_{-\\infty}^\\infty f(x)\\sin\\alpha x\\,dx=2i\\int_0^\\infty xe^{-x}\\sin\\alpha x\\,dx$",
    "$\\int_0^\\infty xe^{-x}\\sin\\alpha x\\,dx=\\frac{2\\alpha}{(1+\\alpha^2)^2}$ → $\\frac{4i\\alpha}{(1+\\alpha^2)^2}$ (기함수의 변환은 순허수)"
   ]
  },
  {
   "id": "F2-59",
   "lv": 2,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "적분방정식 $\\displaystyle\\int_0^\\infty f(x)\\cos\\alpha x\\,dx=e^{-\\alpha}\\ (\\alpha>0)$ 을 만족하는 $f(x)$ 를 구하시오.",
   "hint": "좌변은 $\\mathcal F_c\\{f\\}$ 예요. 코사인 역변환 $f(x)=\\frac2\\pi\\int_0^\\infty F(\\alpha)\\cos\\alpha x\\,d\\alpha$ 를 써요.",
   "ans": "$f(x)=\\dfrac{2}{\\pi(1+x^2)}$",
   "sol": [
    "$F(\\alpha)=\\mathcal F_c\\{f\\}=e^{-\\alpha}$",
    "$f(x)=\\frac2\\pi\\int_0^\\infty e^{-\\alpha}\\cos\\alpha x\\,d\\alpha=\\frac2\\pi\\cdot\\frac{1}{1+x^2}$"
   ]
  },
  {
   "id": "F2-60",
   "lv": 2,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.3 연습문제 유형 · 숫자 바꾼 문제",
   "q": "적분방정식 $\\displaystyle\\int_0^\\infty f(x)\\sin\\alpha x\\,dx=\\begin{cases}2,&amp;0\\lt \\alpha\\lt 3\\\\0,&amp;\\alpha>3\\end{cases}$ 을 만족하는 $f(x)$ 를 구하시오.",
   "hint": "좌변은 $\\mathcal F_s\\{f\\}$. 사인 역변환 $f(x)=\\frac2\\pi\\int_0^\\infty F(\\alpha)\\sin\\alpha x\\,d\\alpha$ 에서 $F=2$ 인 구간만 적분해요.",
   "ans": "$f(x)=\\dfrac{4(1-\\cos3x)}{\\pi x}$",
   "sol": [
    "$f(x)=\\frac2\\pi\\int_0^3 2\\sin\\alpha x\\,d\\alpha=\\frac4\\pi\\left[-\\frac{\\cos\\alpha x}{x}\\right]_0^3$",
    "$=\\frac{4(1-\\cos3x)}{\\pi x}$"
   ]
  },
  {
   "id": "F2-61",
   "lv": 2,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 연산 성질 · 새 문제",
   "q": "성질 $\\mathcal F_s\\{f''(x)\\}=-\\alpha^2F(\\alpha)+\\alpha f(0)$ ($F=\\mathcal F_s\\{f\\}$) 를 이용해 $f(x)=e^{-2x}$ 의 푸리에 사인 변환을 구하시오.",
   "hint": "$f''=4f$ 이므로 좌변은 $4F(\\alpha)$ 예요. $f(0)=1$.",
   "ans": "$\\mathcal F_s\\{e^{-2x}\\}=\\dfrac{\\alpha}{\\alpha^2+4}$",
   "sol": [
    "$f''(x)=4e^{-2x}=4f(x)$ → $\\mathcal F_s\\{f''\\}=4F(\\alpha)$",
    "$4F=-\\alpha^2F+\\alpha\\cdot1$ → $(\\alpha^2+4)F=\\alpha$ → $F(\\alpha)=\\frac{\\alpha}{\\alpha^2+4}$"
   ]
  },
  {
   "id": "F2-62",
   "lv": 2,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 예제 유형 · 새 문제",
   "q": "교재 정의 $\\mathcal F\\{f(x)\\}=\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}\\,dx$ 로 $f(x)=\\begin{cases}1,&amp;0\\lt x\\lt 2\\\\0,&amp;\\text{그 밖}\\end{cases}$ 의 푸리에 변환을 구하고, 실수부와 허수부로 나누어 쓰시오.",
   "hint": "$\\int_0^2e^{i\\alpha x}\\,dx$ 를 그대로 적분한 뒤 $e^{2i\\alpha}=\\cos2\\alpha+i\\sin2\\alpha$ 를 넣어요.",
   "ans": "$\\mathcal F\\{f\\}=\\dfrac{e^{2i\\alpha}-1}{i\\alpha}=\\dfrac{\\sin2\\alpha}{\\alpha}+i\\,\\dfrac{1-\\cos2\\alpha}{\\alpha}$",
   "sol": [
    "$\\int_0^2e^{i\\alpha x}\\,dx=\\left[\\frac{e^{i\\alpha x}}{i\\alpha}\\right]_0^2=\\frac{e^{2i\\alpha}-1}{i\\alpha}$",
    "$\\frac{\\cos2\\alpha-1+i\\sin2\\alpha}{i\\alpha}=\\frac{\\sin2\\alpha}{\\alpha}+i\\frac{1-\\cos2\\alpha}{\\alpha}$ (우함수가 아니라 허수부가 남아요)"
   ]
  },
  {
   "id": "F2-63",
   "lv": 2,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 예제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1-x,&amp;0\\lt x\\lt 1\\\\0,&amp;x>1\\end{cases}$ 의 푸리에 코사인 변환 $\\mathcal F_c\\{f(x)\\}$ 를 구하시오.",
   "hint": "$\\int_0^1(1-x)\\cos\\alpha x\\,dx$ 를 부분적분해요 ($u=1-x$).",
   "ans": "$\\mathcal F_c\\{f\\}=\\dfrac{1-\\cos\\alpha}{\\alpha^2}$",
   "sol": [
    "$\\int_0^1(1-x)\\cos\\alpha x\\,dx=\\left[\\frac{(1-x)\\sin\\alpha x}{\\alpha}\\right]_0^1+\\frac1\\alpha\\int_0^1\\sin\\alpha x\\,dx$",
    "$=0+\\frac{1-\\cos\\alpha}{\\alpha^2}$"
   ]
  },
  {
   "id": "F2-64",
   "lv": 2,
   "ch": 17,
   "sec": "17.1",
   "type": "17-roots",
   "src": "Zill 17.1 예제 유형 · 새 문제",
   "q": "$\\dfrac{1+2i}{3-4i}+\\dfrac{2-i}{5i}$ 를 $a+bi$ 꼴로 간단히 하시오.",
   "hint": "각 분수의 분모를 실수로 만들어요: 첫째는 $3+4i$, 둘째는 $-i$ 를 분자·분모에 곱해요.",
   "ans": "$-\\dfrac25$",
   "sol": [
    "$\\frac{1+2i}{3-4i}=\\frac{(1+2i)(3+4i)}{25}=\\frac{-5+10i}{25}=\\frac{-1+2i}{5}$",
    "$\\frac{2-i}{5i}=\\frac{(2-i)(-i)}{5}=\\frac{-1-2i}{5}$",
    "합: $\\frac{-1+2i-1-2i}{5}=-\\frac25$"
   ]
  },
  {
   "id": "F2-65",
   "lv": 2,
   "ch": 17,
   "sec": "17.1",
   "type": "17-roots",
   "src": "Zill 17.1 연습문제 유형 · 새 문제",
   "q": "방정식 $2z+i\\bar z=3$ 을 만족하는 복소수 $z$ 를 구하시오.",
   "hint": "$z=x+iy$, $\\bar z=x-iy$ 를 넣고 실수부와 허수부를 각각 비교해요.",
   "ans": "$z=2-i$",
   "sol": [
    "$2(x+iy)+i(x-iy)=(2x+y)+i(2y+x)=3$",
    "실수부 $2x+y=3$, 허수부 $x+2y=0$ → $x=2$, $y=-1$"
   ]
  },
  {
   "id": "F2-66",
   "lv": 2,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 예제 유형 · 새 문제",
   "q": "$(\\sqrt3-i)^6$ 을 극형식을 이용해 계산하시오.",
   "hint": "$|\\sqrt3-i|=2$, $\\operatorname{Arg}(\\sqrt3-i)=-\\frac\\pi6$ 이에요.",
   "ans": "$-64$",
   "sol": [
    "$\\sqrt3-i=2\\left(\\cos\\left(-\\frac\\pi6\\right)+i\\sin\\left(-\\frac\\pi6\\right)\\right)$",
    "$(\\sqrt3-i)^6=2^6\\left(\\cos(-\\pi)+i\\sin(-\\pi)\\right)=-64$"
   ]
  },
  {
   "id": "F2-67",
   "lv": 2,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 예제 유형 · 새 문제",
   "q": "$-16$ 의 네제곱근을 모두 직교형식으로 구하시오.",
   "hint": "$-16=16(\\cos\\pi+i\\sin\\pi)$. $w_k=2\\left[\\cos\\frac{\\pi+2k\\pi}{4}+i\\sin\\frac{\\pi+2k\\pi}{4}\\right]$, $k=0,1,2,3$.",
   "ans": "$\\sqrt2+\\sqrt2i,\\ \\ -\\sqrt2+\\sqrt2i,\\ \\ -\\sqrt2-\\sqrt2i,\\ \\ \\sqrt2-\\sqrt2i$",
   "sol": [
    "$16^{1/4}=2$, 편각은 $\\frac\\pi4,\\ \\frac{3\\pi}4,\\ \\frac{5\\pi}4,\\ \\frac{7\\pi}4$",
    "$2\\left(\\pm\\frac{\\sqrt2}{2}\\pm\\frac{\\sqrt2}{2}i\\right)=\\pm\\sqrt2\\pm\\sqrt2i$ (네 가지 부호 조합)"
   ]
  },
  {
   "id": "F2-68",
   "lv": 2,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 연습문제 유형 · 새 문제",
   "q": "$-3+4i$ 의 제곱근을 모두 직교형식으로 구하시오.",
   "hint": "$(x+iy)^2=-3+4i$ 로 두면 $x^2-y^2=-3$, $2xy=4$. 여기에 $x^2+y^2=|{-3+4i}|=5$ 를 함께 써요.",
   "ans": "$\\pm(1+2i)$",
   "sol": [
    "$x^2-y^2=-3$, $x^2+y^2=5$ → $x^2=1$, $y^2=4$",
    "$2xy=4>0$ 이라 $x,\\ y$ 는 같은 부호 → $(x,y)=(1,2),\\ (-1,-2)$",
    "제곱근은 $1+2i$ 와 $-1-2i$"
   ]
  },
  {
   "id": "F2-69",
   "lv": 2,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 예제 유형 · 새 문제",
   "q": "$-1+i$ 의 세제곱근을 모두 극형식으로 구하고, $k=0$ 인 근(주 세제곱근)을 직교형식으로 쓰시오.",
   "hint": "$-1+i=\\sqrt2\\left(\\cos\\frac{3\\pi}4+i\\sin\\frac{3\\pi}4\\right)$. 크기는 $(\\sqrt2)^{1/3}=2^{1/6}$.",
   "ans": "$w_k=2^{1/6}\\left[\\cos\\left(\\dfrac\\pi4+\\dfrac{2k\\pi}3\\right)+i\\sin\\left(\\dfrac\\pi4+\\dfrac{2k\\pi}3\\right)\\right]\\ (k=0,1,2)$, $\\ w_0=\\dfrac{1+i}{\\sqrt[3]2}$",
   "sol": [
    "$r=\\sqrt2$, $\\theta=\\frac{3\\pi}4$ → $w_k=2^{1/6}\\left[\\cos\\frac{3\\pi/4+2k\\pi}{3}+i\\sin\\frac{3\\pi/4+2k\\pi}{3}\\right]$",
    "편각은 $\\frac\\pi4,\\ \\frac{11\\pi}{12},\\ \\frac{19\\pi}{12}$",
    "$w_0=2^{1/6}\\cdot\\frac{1+i}{\\sqrt2}=2^{-1/3}(1+i)=\\frac{1+i}{\\sqrt[3]{2}}$"
   ]
  },
  {
   "id": "F2-70",
   "lv": 2,
   "ch": 17,
   "sec": "17.3",
   "type": "17-roots",
   "src": "Zill 17.3 연습문제 유형 · 새 문제",
   "q": "$\\operatorname{Im}\\left(\\dfrac1z\\right)=1$ 을 만족하는 점 $z$ 의 자취를 구하시오.",
   "hint": "$\\frac1z=\\frac{\\bar z}{|z|^2}=\\frac{x-iy}{x^2+y^2}$ 의 허수부를 $1$ 로 놓고 완전제곱으로 정리해요.",
   "ans": "중심 $-\\dfrac i2$, 반지름 $\\dfrac12$ 인 원 $x^2+\\left(y+\\dfrac12\\right)^2=\\dfrac14$ (원점 제외)",
   "sol": [
    "$\\operatorname{Im}\\frac1z=\\frac{-y}{x^2+y^2}=1$ → $x^2+y^2+y=0$",
    "$x^2+\\left(y+\\frac12\\right)^2=\\frac14$: 중심 $\\left(0,-\\frac12\\right)$, 반지름 $\\frac12$ 인 원",
    "$z=0$ 에서는 $\\frac1z$ 이 정의되지 않으므로 원점은 빼요."
   ]
  },
  {
   "id": "F2-71",
   "lv": 2,
   "ch": 17,
   "sec": "17.4",
   "type": "17-cr",
   "src": "Zill 17.4 예제 유형 · 새 문제",
   "q": "$\\displaystyle\\lim_{z\\to0}\\frac{\\bar z}{z}$ 가 존재하지 않음을 보이시오.",
   "hint": "실수축($y=0$)과 허수축($x=0$)을 따라 접근했을 때의 값을 비교해요.",
   "ans": "실수축을 따라 $1$, 허수축을 따라 $-1$ → 경로에 따라 값이 달라 극한이 존재하지 않아요.",
   "sol": [
    "실수축 $z=x$: $\\frac{\\bar z}{z}=\\frac xx=1$",
    "허수축 $z=iy$: $\\frac{\\bar z}{z}=\\frac{-iy}{iy}=-1$",
    "두 경로의 극한이 다르므로 $\\lim_{z\\to0}\\frac{\\bar z}{z}$ 는 존재하지 않아요."
   ]
  },
  {
   "id": "F2-72",
   "lv": 2,
   "ch": 17,
   "sec": "17.4",
   "type": "17-cr",
   "src": "Zill 17.4 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{2z+1}{z-i}$ 의 도함수 $f'(z)$ 와 $f'(0)$ 을 구하고, $f$ 가 해석적이지 않은 점을 쓰시오.",
   "hint": "몫의 미분법은 실함수와 같아요. 마지막에 $(-i)^2=-1$ 을 써요.",
   "ans": "$f'(z)=-\\dfrac{1+2i}{(z-i)^2}$, $\\ f'(0)=1+2i$, $\\ z=i$ 에서 해석적이지 않아요.",
   "sol": [
    "$f'(z)=\\frac{2(z-i)-(2z+1)}{(z-i)^2}=\\frac{-2i-1}{(z-i)^2}$",
    "$f'(0)=\\frac{-(1+2i)}{(-i)^2}=\\frac{-(1+2i)}{-1}=1+2i$",
    "유리함수는 분모가 $0$ 인 점 $z=i$ 를 뺀 모든 점에서 해석적"
   ]
  },
  {
   "id": "F2-73",
   "lv": 2,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 예제 유형 · 숫자 바꾼 문제",
   "q": "$f(z)=\\bar z^{\\,2}$ 이 미분가능한 점과 해석적인 점을 모두 구하시오.",
   "hint": "$\\bar z^{\\,2}=(x-iy)^2$ 을 $u+iv$ 로 나누고 C-R 방정식이 성립하는 점을 찾아요. 해석적이려면 그 점의 근방 전체에서 미분가능해야 해요.",
   "ans": "미분가능: $z=0$ 한 점뿐 ($f'(0)=0$),&emsp;해석적인 점: 없음",
   "sol": [
    "$\\bar z^{\\,2}=(x-iy)^2=(x^2-y^2)-2ixy$ → $u=x^2-y^2$, $v=-2xy$",
    "$u_x=2x$, $v_y=-2x$ → $x=0$. $\\ u_y=-2y$, $-v_x=2y$ → $y=0$. C-R 은 원점에서만 성립",
    "편도함수가 연속이므로 $z=0$ 에서 미분가능, $f'(0)=u_x+iv_x=0$",
    "원점의 어떤 근방에서도 다른 점은 미분불가능 → 해석적인 점은 없어요."
   ]
  },
  {
   "id": "F2-74",
   "lv": 2,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 예제 유형 · 숫자 바꾼 문제",
   "q": "$f(z)=(x^2+2y)+i(3y^2-2x)$ 가 미분가능한 점의 집합을 구하고, 그 위에서 $f'(z)$ 를 구하시오. 또 $f$ 가 해석적인 점이 있는지 말하시오.",
   "hint": "C-R 두 식 중 하나는 항상 성립하고, 다른 하나가 조건을 줘요.",
   "ans": "직선 $x=3y$ 위에서만 미분가능, $f'(z)=2x-2i$, 해석적인 점은 없음",
   "sol": [
    "$u_y=2=-v_x$ → 항상 성립.&emsp;$u_x=2x$, $v_y=6y$ → $2x=6y$, 곧 $x=3y$",
    "직선 $x=3y$ 위에서 $f'(z)=u_x+iv_x=2x-2i$",
    "직선은 어떤 점의 근방(원판)도 포함하지 못하므로 해석적인 점은 없어요."
   ]
  },
  {
   "id": "F2-75",
   "lv": 2,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 연습문제 유형 · 새 문제",
   "q": "$f(z)=(3x+y)+i(bx+cy)$ 가 모든 점에서 해석적이 되도록 실수 $b,\\ c$ 를 정하고, $f(z)$ 를 $z$ 의 식으로 나타내시오.",
   "hint": "$u_x=v_y$ 에서 $c$, $u_y=-v_x$ 에서 $b$ 가 정해져요.",
   "ans": "$b=-1$, $c=3$, $\\ f(z)=(3-i)z$",
   "sol": [
    "$u_x=3=v_y=c$ → $c=3$",
    "$u_y=1=-v_x=-b$ → $b=-1$",
    "$f=3x+y+i(3y-x)=(3-i)(x+iy)=(3-i)z$"
   ]
  },
  {
   "id": "F2-76",
   "lv": 2,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 예제 유형 · 숫자 바꾼 문제",
   "q": "$u(x,y)=x^3-3xy^2+6xy$ 가 조화함수임을 보이고, $v(0,0)=0$ 인 조화켤레함수 $v$ 와 해석함수 $f=u+iv$ 를 $z$ 의 식으로 구하시오.",
   "hint": "$v_y=u_x$ 를 $y$ 로 적분 → $v_x=-u_y$ 로 $h(x)$ 결정. $z^3=(x^3-3xy^2)+i(3x^2y-y^3)$, $z^2=(x^2-y^2)+2ixy$ 를 기억해요.",
   "ans": "$v=3x^2y-y^3+3y^2-3x^2$, $\\ f(z)=z^3-3iz^2$",
   "sol": [
    "$u_{xx}=6x$, $u_{yy}=-6x$ → $u_{xx}+u_{yy}=0$",
    "$v=\\int(3x^2-3y^2+6y)\\,dy=3x^2y-y^3+3y^2+h(x)$",
    "$v_x=6xy+h'(x)=-u_y=6xy-6x$ → $h(x)=-3x^2$ ($v(0,0)=0$)",
    "$f=(x^3-3xy^2)+i(3x^2y-y^3)+6xy-3i(x^2-y^2)=z^3-3iz^2$"
   ]
  },
  {
   "id": "F2-77",
   "lv": 2,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 예제 유형 · 새 문제",
   "q": "$u(x,y)=e^x\\sin y$ 의 조화켤레함수 $v$ 를 구하고(적분상수는 $0$), $f=u+iv$ 를 $z$ 의 식으로 나타내시오.",
   "hint": "$v_y=u_x=e^x\\sin y$ 를 적분해요. $e^z=e^x\\cos y+ie^x\\sin y$ 에 무엇을 곱하면 실수부가 $e^x\\sin y$ 가 되는지 생각해요.",
   "ans": "$v=-e^x\\cos y$, $\\ f(z)=-ie^z$",
   "sol": [
    "$v=\\int e^x\\sin y\\,dy=-e^x\\cos y+h(x)$",
    "$v_x=-e^x\\cos y+h'(x)=-u_y=-e^x\\cos y$ → $h'=0$",
    "$f=e^x\\sin y-ie^x\\cos y=-i(e^x\\cos y+ie^x\\sin y)=-ie^z$"
   ]
  },
  {
   "id": "F2-78",
   "lv": 2,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 예제 유형 · 새 문제",
   "q": "$u(x,y)=2x(1-y)$ 의 조화켤레함수 $v$ ($v(0,0)=0$) 를 구하고, $f=u+iv$ 를 $z$ 의 식으로 나타내시오.",
   "hint": "$u_x=2-2y$, $u_y=-2x$. $v_y=u_x$, $v_x=-u_y$.",
   "ans": "$v=x^2-y^2+2y$, $\\ f(z)=2z+iz^2$",
   "sol": [
    "$v=\\int(2-2y)\\,dy=2y-y^2+h(x)$",
    "$v_x=h'(x)=-u_y=2x$ → $h=x^2$",
    "$f=(2x-2xy)+i(x^2-y^2+2y)=2(x+iy)+i(x+iy)^2=2z+iz^2$"
   ]
  },
  {
   "id": "F2-79",
   "lv": 2,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 예제 유형 · 새 문제",
   "q": "복소 거듭제곱 $(1+i)^i$ 의 주값을 구하시오.",
   "hint": "$z^\\alpha=e^{\\alpha\\operatorname{Ln}z}$ (주값). $\\operatorname{Ln}(1+i)=\\frac12\\ln2+\\frac\\pi4i$.",
   "ans": "$e^{-\\pi/4}\\left[\\cos\\left(\\dfrac{\\ln2}{2}\\right)+i\\sin\\left(\\dfrac{\\ln2}{2}\\right)\\right]$",
   "sol": [
    "$i\\operatorname{Ln}(1+i)=i\\left(\\frac12\\ln2+\\frac\\pi4i\\right)=-\\frac\\pi4+\\frac{\\ln2}{2}i$",
    "$(1+i)^i=e^{-\\pi/4}e^{i\\frac{\\ln2}{2}}=e^{-\\pi/4}\\left[\\cos\\frac{\\ln2}2+i\\sin\\frac{\\ln2}2\\right]$"
   ]
  },
  {
   "id": "F2-80",
   "lv": 2,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 연습문제 유형 · 새 문제",
   "q": "$e^{z-1}=-ie^3$ 을 만족하는 복소수 $z$ 를 모두 구하시오.",
   "hint": "$z-1=\\ln(-ie^3)=\\ln|{-ie^3}|+i(\\operatorname{Arg}(-ie^3)+2n\\pi)$.",
   "ans": "$z=4+i\\left(-\\dfrac\\pi2+2n\\pi\\right)\\ (n\\in\\mathbb Z)$",
   "sol": [
    "$|-ie^3|=e^3$, $\\operatorname{Arg}(-ie^3)=-\\frac\\pi2$",
    "$z-1=3+i\\left(-\\frac\\pi2+2n\\pi\\right)$ → $z=4+i\\left(-\\frac\\pi2+2n\\pi\\right)$"
   ]
  },
  {
   "id": "F2-81",
   "lv": 2,
   "ch": 17,
   "sec": "17.7",
   "type": "17-trans",
   "src": "Zill 17.7 예제 유형 · 숫자 바꾼 문제",
   "q": "방정식 $\\sin z=3$ 을 만족하는 복소수 $z$ 를 모두 구하시오.",
   "hint": "$\\sin z=\\frac{e^{iz}-e^{-iz}}{2i}=3$ 에서 $w=e^{iz}$ 로 두면 $w^2-6iw-1=0$ 이에요.",
   "ans": "$z=\\dfrac\\pi2+2n\\pi\\pm i\\ln(3+2\\sqrt2)\\ (n\\in\\mathbb Z)$",
   "sol": [
    "$w=e^{iz}$: $w-\\frac1w=6i$ → $w^2-6iw-1=0$ → $w=\\frac{6i\\pm\\sqrt{-32}}{2}=(3\\pm2\\sqrt2)i$",
    "$iz=\\ln(3\\pm2\\sqrt2)+i\\left(\\frac\\pi2+2n\\pi\\right)$ → $z=\\frac\\pi2+2n\\pi-i\\ln(3\\pm2\\sqrt2)$",
    "$(3-2\\sqrt2)(3+2\\sqrt2)=1$ 이라 $\\ln(3-2\\sqrt2)=-\\ln(3+2\\sqrt2)$ → $z=\\frac\\pi2+2n\\pi\\pm i\\ln(3+2\\sqrt2)$ (실수해는 없어요)"
   ]
  },
  {
   "id": "F2-82",
   "lv": 2,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 예제 1 유형 · 새 문제",
   "q": "$C$ 가 포물선 $y=x^2$ 을 따라 $0$ 에서 $1+i$ 까지 가는 곡선일 때 $\\displaystyle\\int_C\\bar z\\,dz$ 를 구하시오.",
   "hint": "$z(t)=t+it^2\\ (0\\le t\\le1)$ → $\\bar z=t-it^2$, $dz=(1+2it)\\,dt$.",
   "ans": "$1+\\dfrac i3$",
   "sol": [
    "$\\bar z\\,dz=(t-it^2)(1+2it)\\,dt=\\left[(t+2t^3)+it^2\\right]dt$",
    "$\\int_0^1(t+2t^3)\\,dt+i\\int_0^1t^2\\,dt=\\left(\\frac12+\\frac12\\right)+\\frac i3=1+\\frac i3$",
    "(선분을 따라가면 $1$ 이었어요. $\\bar z$ 는 해석적이 아니라 경로에 따라 값이 달라요.)"
   ]
  },
  {
   "id": "F2-83",
   "lv": 2,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 예제 유형 · 새 문제",
   "q": "$C$ 가 $1$ 에서 $i$ 까지의 선분일 때 $\\displaystyle\\int_C(x^2+iy^3)\\,dz$ 를 구하시오.",
   "hint": "$z(t)=(1-t)+it\\ (0\\le t\\le1)$ → $x=1-t$, $y=t$, $dz=(-1+i)\\,dt$.",
   "ans": "$-\\dfrac7{12}+\\dfrac{i}{12}$",
   "sol": [
    "$\\int_0^1\\left[(1-t)^2+it^3\\right](-1+i)\\,dt=(-1+i)\\left(\\frac13+\\frac i4\\right)$",
    "$=-\\frac13-\\frac i4+\\frac i3+\\frac{i^2}{4}=-\\frac7{12}+\\frac i{12}$"
   ]
  },
  {
   "id": "F2-84",
   "lv": 2,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 예제 유형 · 새 문제",
   "q": "$C$ 가 원 $|z|=2$ 의 위쪽 반($2$ 에서 $-2$ 까지, 반시계 방향)일 때 $\\displaystyle\\int_C\\bar z\\,dz$ 를 구하시오.",
   "hint": "$z=2e^{i\\theta}\\ (0\\le\\theta\\le\\pi)$ → $\\bar z=2e^{-i\\theta}$, $dz=2ie^{i\\theta}\\,d\\theta$.",
   "ans": "$4\\pi i$",
   "sol": [
    "$\\bar z\\,dz=2e^{-i\\theta}\\cdot2ie^{i\\theta}\\,d\\theta=4i\\,d\\theta$",
    "$\\int_0^\\pi4i\\,d\\theta=4\\pi i$"
   ]
  },
  {
   "id": "F2-85",
   "lv": 2,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 예제 (ML 부등식) 유형 · 새 문제",
   "q": "$C$ 가 원 $|z|=3$ 일 때 ML 부등식으로 $\\left|\\displaystyle\\oint_C\\frac{e^z}{z+1}\\,dz\\right|$ 의 상계를 구하시오.",
   "hint": "$|e^z|=e^x\\le e^3$, 삼각부등식 $|z+1|\\ge|z|-1$, 길이 $L=2\\pi\\cdot3$.",
   "ans": "$\\left|\\displaystyle\\oint_C\\frac{e^z}{z+1}\\,dz\\right|\\le3\\pi e^3$",
   "sol": [
    "원 위에서 $|e^z|=e^{x}\\le e^3$, $\\ |z+1|\\ge|z|-1=2$ → $\\left|\\frac{e^z}{z+1}\\right|\\le\\frac{e^3}{2}=M$",
    "$L=6\\pi$ → $ML=\\frac{e^3}{2}\\cdot6\\pi=3\\pi e^3$",
    "(실제 값은 코시 적분 공식으로 $2\\pi ie^{-1}$, 크기 $\\frac{2\\pi}{e}$ 로 상계보다 훨씬 작아요.)"
   ]
  },
  {
   "id": "F2-86",
   "lv": 2,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 예제 유형 · 새 문제",
   "q": "$C$ 가 $0$ 에서 $1$ 까지, 이어서 $1$ 에서 $1+i$ 까지 가는 꺾은선일 때 $\\displaystyle\\int_C\\operatorname{Re}(z)\\,dz$ 를 구하고, 선분 $0\\to1+i$ 를 따라간 값 $\\dfrac{1+i}2$ 와 비교하시오.",
   "hint": "두 선분을 따로 매개화해요: $z=t$ 와 $z=1+it$ ($0\\le t\\le1$).",
   "ans": "$\\dfrac12+i$ — 선분을 따라간 값 $\\dfrac{1+i}{2}$ 와 달라요 (경로 의존).",
   "sol": [
    "$C_1$: $z=t$, $\\operatorname{Re}z=t$, $dz=dt$ → $\\int_0^1t\\,dt=\\frac12$",
    "$C_2$: $z=1+it$, $\\operatorname{Re}z=1$, $dz=i\\,dt$ → $\\int_0^1i\\,dt=i$",
    "합 $\\frac12+i\\ne\\frac{1+i}{2}$: $\\operatorname{Re}z$ 는 해석적이 아니라 적분이 경로에 따라 달라요."
   ]
  },
  {
   "id": "F2-87",
   "lv": 2,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 예제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{dz}{z^2+z}$ 를 부분분수와 $\\displaystyle\\oint\\frac{dz}{z-z_0}=2\\pi i$ ($z_0$ 가 경로 안)를 이용해 구하시오.",
   "hint": "$\\frac{1}{z(z+1)}=\\frac1z-\\frac{1}{z+1}$. 두 특이점 $0$, $-1$ 이 모두 원 안에 있어요.",
   "ans": "$0$",
   "sol": [
    "$\\frac{1}{z^2+z}=\\frac1z-\\frac{1}{z+1}$",
    "$z=0$, $z=-1$ 모두 $|z|=2$ 안 → $\\oint\\frac{dz}{z}-\\oint\\frac{dz}{z+1}=2\\pi i-2\\pi i=0$",
    "특이점이 안에 있어도 적분이 $0$ 일 수 있어요 (코시-구르사의 역은 성립하지 않음)."
   ]
  },
  {
   "id": "F2-88",
   "lv": 2,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 예제 4 유형 · 새 문제",
   "q": "$\\displaystyle\\oint_C\\frac{4z-2}{z^2-z-2}\\,dz$ 를 (a) $C:\\ |z-2|=1$, (b) $C:\\ |z|=3$ (모두 양의 방향)에 대하여 구하시오.",
   "hint": "$\\frac{4z-2}{(z-2)(z+1)}=\\frac{2}{z-2}+\\frac{2}{z+1}$. 경로마다 안에 들어오는 특이점이 달라요.",
   "ans": "(a) $4\\pi i$ $\\quad$ (b) $8\\pi i$",
   "sol": [
    "부분분수: $\\frac{4z-2}{(z-2)(z+1)}=\\frac{2}{z-2}+\\frac{2}{z+1}$",
    "(a) $|z-2|=1$ 안에는 $z=2$ 만 → $2\\cdot2\\pi i+0=4\\pi i$",
    "(b) $|z|=3$ 안에는 $z=2,\\ -1$ 모두 → $2\\cdot2\\pi i+2\\cdot2\\pi i=8\\pi i$"
   ]
  },
  {
   "id": "F2-89",
   "lv": 2,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 예제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\left(e^z+\\frac2z-\\frac{3}{z^2}\\right)dz$ 를 구하시오.",
   "hint": "항별로 나눠요. $\\oint\\frac{dz}{z^n}$ 은 $n=1$ 일 때만 $2\\pi i$, 그 밖의 정수 $n$ 은 $0$.",
   "ans": "$4\\pi i$",
   "sol": [
    "$\\oint e^z\\,dz=0$ (전해석함수)",
    "$\\oint\\frac{2}{z}\\,dz=2\\cdot2\\pi i=4\\pi i$, $\\ \\oint\\frac{3}{z^2}\\,dz=0$",
    "합: $4\\pi i$"
   ]
  },
  {
   "id": "F2-90",
   "lv": 2,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 예제 유형 · 새 문제",
   "q": "$0$ 에서 $1+i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\\displaystyle\\int_Cze^{z^2}\\,dz$ 를 구하시오.",
   "hint": "$\\left(\\frac12e^{z^2}\\right)'=ze^{z^2}$. $(1+i)^2=2i$.",
   "ans": "$\\dfrac{e^{2i}-1}{2}=\\dfrac{\\cos2-1}{2}+\\dfrac{\\sin2}{2}i$",
   "sol": [
    "$ze^{z^2}$ 은 전해석함수, 역도함수 $\\frac12e^{z^2}$",
    "$\\left[\\frac12e^{z^2}\\right]_0^{1+i}=\\frac12\\left(e^{2i}-1\\right)$"
   ]
  },
  {
   "id": "F2-91",
   "lv": 2,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 예제 유형 · 새 문제",
   "q": "$1$ 에서 $1+i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\\displaystyle\\int_Cz^3\\,dz$ 를 구하시오.",
   "hint": "역도함수 $\\frac{z^4}{4}$. $(1+i)^2=2i$ 이므로 $(1+i)^4=-4$.",
   "ans": "$-\\dfrac54$",
   "sol": [
    "$\\int_Cz^3\\,dz=\\left[\\frac{z^4}{4}\\right]_1^{1+i}=\\frac{(1+i)^4-1}{4}$",
    "$(1+i)^4=(2i)^2=-4$ → $\\frac{-4-1}{4}=-\\frac54$"
   ]
  },
  {
   "id": "F2-92",
   "lv": 2,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 예제 유형 · 새 문제",
   "q": "$0$ 에서 $i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\\displaystyle\\int_Cze^z\\,dz$ 를 구하시오.",
   "hint": "부분적분으로 역도함수 $(z-1)e^z$ 를 구해요.",
   "ans": "$(i-1)e^i+1=(1-\\cos1-\\sin1)+i(\\cos1-\\sin1)$",
   "sol": [
    "$\\int ze^z\\,dz=ze^z-e^z=(z-1)e^z$",
    "$\\left[(z-1)e^z\\right]_0^i=(i-1)e^i-(-1)=(i-1)e^i+1$",
    "$e^i=\\cos1+i\\sin1$ 을 넣으면 $(1-\\cos1-\\sin1)+i(\\cos1-\\sin1)$"
   ]
  },
  {
   "id": "F2-93",
   "lv": 2,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 예제 유형 · 새 문제",
   "q": "$C$ 가 오른쪽 반평면 $\\operatorname{Re}z>0$ 안에서 $1$ 부터 $1+i$ 까지 가는 곡선일 때 $\\displaystyle\\int_C\\frac{dz}{z}$ 를 구하시오.",
   "hint": "$\\operatorname{Re}z>0$ 에서 $\\operatorname{Ln}z$ 는 해석적이고 $\\frac1z$ 의 역도함수예요.",
   "ans": "$\\dfrac12\\ln2+\\dfrac\\pi4i$",
   "sol": [
    "오른쪽 반평면은 주가지의 절단(음의 실수축)을 만나지 않아요 → $\\int_C\\frac{dz}{z}=\\operatorname{Ln}(1+i)-\\operatorname{Ln}1$",
    "$\\operatorname{Ln}(1+i)=\\ln\\sqrt2+\\frac\\pi4i=\\frac12\\ln2+\\frac\\pi4i$"
   ]
  },
  {
   "id": "F2-94",
   "lv": 2,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 예제 유형 · 새 문제",
   "q": "양의 방향 원 $|z-1|=2$ 에 대하여 $\\displaystyle\\oint\\frac{e^z}{z-2}\\,dz$ 를 구하시오.",
   "hint": "중심이 $1$ 인 원이에요. $|2-1|=1\\lt 2$ 인지 확인해요.",
   "ans": "$2\\pi e^2i$",
   "sol": [
    "$|2-1|=1\\lt 2$ → $z_0=2$ 는 원 안, $f(z)=e^z$",
    "$\\oint\\frac{e^z}{z-2}\\,dz=2\\pi if(2)=2\\pi e^2i$"
   ]
  },
  {
   "id": "F2-95",
   "lv": 2,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 예제 유형 · 새 문제",
   "q": "양의 방향 원 $|z+i|=1$ 에 대하여 $\\displaystyle\\oint\\frac{z+1}{z^2+1}\\,dz$ 를 구하시오.",
   "hint": "원 안의 특이점은 $z=-i$ 뿐이에요. $f(z)=\\frac{z+1}{z-i}$ 로 두고 $2\\pi if(-i)$.",
   "ans": "$-\\pi+\\pi i$",
   "sol": [
    "$z^2+1=(z-i)(z+i)$, 원 $|z+i|=1$ 안에는 $z=-i$ 만 있어요.",
    "$f(z)=\\frac{z+1}{z-i}$ → $f(-i)=\\frac{1-i}{-2i}=\\frac{(1-i)i}{2}=\\frac{1+i}{2}$",
    "$2\\pi i\\cdot\\frac{1+i}{2}=\\pi i(1+i)=-\\pi+\\pi i$"
   ]
  },
  {
   "id": "F2-96",
   "lv": 2,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 예제 (도함수 공식) 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=1$ 에 대하여 $\\displaystyle\\oint\\frac{z+1}{z^4-2z^3}\\,dz$ 를 구하시오.",
   "hint": "$z^4-2z^3=z^3(z-2)$. $f(z)=\\frac{z+1}{z-2}$ 로 두면 $\\oint\\frac{f(z)}{z^3}\\,dz=\\frac{2\\pi i}{2!}f''(0)$.",
   "ans": "$-\\dfrac{3\\pi i}{4}$",
   "sol": [
    "원 안의 특이점은 $z=0$ (3중), $z=2$ 는 원 밖. $f(z)=\\frac{z+1}{z-2}$",
    "$f'(z)=\\frac{-3}{(z-2)^2}$, $\\ f''(z)=\\frac{6}{(z-2)^3}$ → $f''(0)=-\\frac34$",
    "$\\frac{2\\pi i}{2!}\\cdot\\left(-\\frac34\\right)=-\\frac{3\\pi i}{4}$"
   ]
  },
  {
   "id": "F2-97",
   "lv": 2,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 예제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{e^{2z}}{(z-1)^2}\\,dz$ 를 구하시오.",
   "hint": "$\\oint\\frac{f(z)}{(z-z_0)^2}\\,dz=2\\pi if'(z_0)$. $f(z)=e^{2z}$.",
   "ans": "$4\\pi e^2i$",
   "sol": [
    "$f(z)=e^{2z}$, $f'(z)=2e^{2z}$, $z_0=1$ (원 안)",
    "$2\\pi if'(1)=2\\pi i\\cdot2e^2=4\\pi e^2i$"
   ]
  },
  {
   "id": "F2-98",
   "lv": 2,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 예제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{z}{z^2-1}\\,dz$ 를 구하시오.",
   "hint": "특이점 $z=1$, $z=-1$ 이 모두 원 안에 있어요. 각 점을 도는 작은 원으로 나눠 코시 적분 공식을 두 번 써요.",
   "ans": "$2\\pi i$",
   "sol": [
    "$z=1$ 둘레: $f(z)=\\frac{z}{z+1}$, $2\\pi if(1)=2\\pi i\\cdot\\frac12=\\pi i$",
    "$z=-1$ 둘레: $f(z)=\\frac{z}{z-1}$, $2\\pi if(-1)=2\\pi i\\cdot\\frac{-1}{-2}=\\pi i$",
    "합: $\\pi i+\\pi i=2\\pi i$"
   ]
  },
  {
   "id": "F2-99",
   "lv": 2,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 예제 유형 · 새 문제",
   "q": "양의 방향 원 $|z-1|=1$ 에 대하여 $\\displaystyle\\oint\\frac{z^3+2}{(z-1)^3}\\,dz$ 를 구하시오.",
   "hint": "$n=2$: $\\oint\\frac{f(z)}{(z-z_0)^3}\\,dz=\\frac{2\\pi i}{2!}f''(z_0)$.",
   "ans": "$6\\pi i$",
   "sol": [
    "$f(z)=z^3+2$, $f''(z)=6z$, $z_0=1$",
    "$\\frac{2\\pi i}{2!}f''(1)=\\pi i\\cdot6=6\\pi i$"
   ]
  },
  {
   "id": "F2-100",
   "lv": 2,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 예제 유형 · 숫자 바꾼 문제",
   "q": "급수 $\\displaystyle\\sum_{k=1}^\\infty\\frac{(2+i)^k}{4^k}$ 가 수렴함을 보이고 합을 구하시오.",
   "hint": "공비 $z=\\frac{2+i}{4}$ 인 기하급수예요. $k=1$ 부터 시작하니 합은 $\\frac{z}{1-z}$.",
   "ans": "$\\dfrac{3+4i}{5}$",
   "sol": [
    "$|z|=\\frac{\\sqrt5}{4}\\lt 1$ → 수렴",
    "$\\frac{z}{1-z}=\\frac{(2+i)/4}{(2-i)/4}=\\frac{2+i}{2-i}=\\frac{(2+i)^2}{5}=\\frac{3+4i}{5}$"
   ]
  },
  {
   "id": "F2-101",
   "lv": 2,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 예제 유형 · 새 문제",
   "q": "멱급수 $\\displaystyle\\sum_{k=0}^\\infty(3+4i)^k(z-1+i)^k$ 의 수렴 중심과 수렴 반지름을 구하시오.",
   "hint": "근판정법 $\\lim\\sqrt[k]{|a_k|}=\\frac1R$. $|3+4i|=5$.",
   "ans": "중심 $z_0=1-i$, 수렴 반지름 $R=\\dfrac15$",
   "sol": [
    "$(z-1+i)^k=(z-(1-i))^k$ → 중심 $1-i$",
    "$\\sqrt[k]{|a_k|}=|3+4i|=5$ → $R=\\frac15$, $\\ |z-1+i|\\lt \\frac15$ 에서 수렴"
   ]
  },
  {
   "id": "F2-102",
   "lv": 2,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 예제 (비판정법) 유형 · 새 문제",
   "q": "비판정법으로 다음 급수의 수렴·발산을 판정하시오.<br>(a) $\\displaystyle\\sum_{k=1}^\\infty k\\left(\\frac i2\\right)^k$&emsp;(b) $\\displaystyle\\sum_{k=1}^\\infty\\frac{(1-i)^k}{k^2}$",
   "hint": "$L=\\lim\\left|\\frac{z_{k+1}}{z_k}\\right|$ 이 $1$ 보다 작으면 절대수렴, 크면 발산이에요.",
   "ans": "(a) $L=\\dfrac12\\lt 1$ → 수렴 $\\quad$ (b) $L=\\sqrt2>1$ → 발산",
   "sol": [
    "(a) $\\left|\\frac{z_{k+1}}{z_k}\\right|=\\frac{k+1}{k}\\cdot\\frac12\\to\\frac12\\lt 1$ → 절대수렴",
    "(b) $\\left|\\frac{z_{k+1}}{z_k}\\right|=|1-i|\\cdot\\frac{k^2}{(k+1)^2}\\to\\sqrt2>1$ → 발산"
   ]
  },
  {
   "id": "F2-103",
   "lv": 2,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 예제 유형 · 숫자 바꾼 문제",
   "q": "$\\dfrac{1}{1-z}=\\displaystyle\\sum_{k=0}^\\infty z^k$ 를 항별로 두 번 미분해 $f(z)=\\dfrac{1}{(1-z)^3}$ 의 매클로린 급수를 구하시오.",
   "hint": "멱급수는 수렴원 안에서 항별 미분이 돼요. $\\left(\\frac{1}{1-z}\\right)''=\\frac{2}{(1-z)^3}$.",
   "ans": "$\\dfrac{1}{(1-z)^3}=\\sum_{k=0}^\\infty\\dfrac{(k+1)(k+2)}{2}z^k=1+3z+6z^2+\\cdots\\ \\ (|z|\\lt 1)$",
   "sol": [
    "$\\frac{d^2}{dz^2}\\sum_{k=0}^\\infty z^k=\\sum_{k=2}^\\infty k(k-1)z^{k-2}$ 이고 좌변은 $\\frac{2}{(1-z)^3}$",
    "지수를 맞추면($k\\to k+2$) $\\frac{2}{(1-z)^3}=\\sum_{k=0}^\\infty(k+2)(k+1)z^k$ → 양변을 $2$ 로 나눠요. 수렴 반지름은 그대로 $1$"
   ]
  },
  {
   "id": "F2-104",
   "lv": 2,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{1-z}$ 을 $z_0=i$ 중심의 테일러 급수로 전개하고 수렴 반지름을 구하시오.",
   "hint": "$1-z=(1-i)-(z-i)$ 로 쓰고 $(1-i)$ 로 묶어 기하급수를 만들어요.",
   "ans": "$\\sum_{k=0}^\\infty\\dfrac{(z-i)^k}{(1-i)^{k+1}}$, 수렴 반지름 $\\sqrt2$",
   "sol": [
    "$\\frac{1}{1-z}=\\frac{1}{(1-i)-(z-i)}=\\frac{1}{1-i}\\cdot\\frac{1}{1-\\frac{z-i}{1-i}}=\\sum_{k=0}^\\infty\\frac{(z-i)^k}{(1-i)^{k+1}}$",
    "$\\left|\\frac{z-i}{1-i}\\right|\\lt 1$ → $|z-i|\\lt \\sqrt2$ (중심 $i$ 에서 특이점 $1$ 까지의 거리)"
   ]
  },
  {
   "id": "F2-105",
   "lv": 2,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 예제 유형 · 새 문제",
   "q": "$f(z)=\\sin^2z$ 의 매클로린 급수에서 $0$ 이 아닌 처음 세 항을 구하시오.",
   "hint": "$\\sin^2z=\\frac{1-\\cos2z}{2}$ 로 바꾸고 $\\cos2z$ 의 급수를 써요.",
   "ans": "$z^2-\\dfrac{z^4}{3}+\\dfrac{2z^6}{45}-\\cdots$",
   "sol": [
    "$\\cos2z=1-2z^2+\\frac23z^4-\\frac{4}{45}z^6+\\cdots$",
    "$\\sin^2z=\\frac{1-\\cos2z}{2}=z^2-\\frac{z^4}{3}+\\frac{2z^6}{45}-\\cdots$"
   ]
  },
  {
   "id": "F2-106",
   "lv": 2,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{e^z}{1-z}$ 의 매클로린 급수를 $z^3$ 항까지 구하시오.",
   "hint": "$e^z=1+z+\\frac{z^2}{2}+\\frac{z^3}{6}+\\cdots$ 와 $\\frac{1}{1-z}=1+z+z^2+z^3+\\cdots$ 를 곱해 같은 차수끼리 모아요.",
   "ans": "$1+2z+\\dfrac52z^2+\\dfrac83z^3+\\cdots$",
   "sol": [
    "$z^n$ 의 계수는 $e^z$ 의 계수를 $0$ 차부터 $n$ 차까지 더한 값: $c_n=\\sum_{j=0}^n\\frac1{j!}$",
    "$c_0=1$, $c_1=2$, $c_2=\\frac52$, $c_3=\\frac52+\\frac16=\\frac83$"
   ]
  },
  {
   "id": "F2-107",
   "lv": 2,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z(z+2)}$ 을 $0\\lt |z|\\lt 2$ 에서 로랑 급수로 전개하시오.",
   "hint": "$\\frac{1}{z+2}=\\frac12\\cdot\\frac{1}{1+z/2}$ 를 $|z|\\lt 2$ 에서 기하급수로 펼친 뒤 $\\frac1z$ 을 곱해요.",
   "ans": "$\\sum_{k=0}^\\infty\\dfrac{(-1)^k}{2^{k+1}}z^{k-1}=\\dfrac{1}{2z}-\\dfrac14+\\dfrac z8-\\dfrac{z^2}{16}+\\cdots$",
   "sol": [
    "$\\frac{1}{z+2}=\\frac12\\sum_{k=0}^\\infty\\left(-\\frac z2\\right)^k=\\sum_{k=0}^\\infty\\frac{(-1)^kz^k}{2^{k+1}}$ ($|z|\\lt 2$)",
    "$\\frac1z$ 을 곱하면 $\\frac{1}{2z}-\\frac14+\\frac z8-\\cdots$"
   ]
  },
  {
   "id": "F2-108",
   "lv": 2,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z(z+2)}$ 을 $|z|>2$ 에서 로랑 급수로 전개하시오.",
   "hint": "$|z|>2$ 에서는 $\\left|\\frac2z\\right|\\lt 1$. $\\frac{1}{z+2}=\\frac1z\\cdot\\frac{1}{1+2/z}$ 로 묶어요.",
   "ans": "$\\sum_{k=0}^\\infty\\dfrac{(-1)^k2^k}{z^{k+2}}=\\dfrac{1}{z^2}-\\dfrac{2}{z^3}+\\dfrac{4}{z^4}-\\cdots$",
   "sol": [
    "$\\frac{1}{z+2}=\\frac1z\\sum_{k=0}^\\infty\\left(-\\frac2z\\right)^k=\\sum_{k=0}^\\infty\\frac{(-1)^k2^k}{z^{k+1}}$",
    "$\\frac1z$ 을 곱하면 $\\sum_{k=0}^\\infty\\frac{(-1)^k2^k}{z^{k+2}}$ (같은 함수라도 영역이 바뀌면 급수가 달라져요)"
   ]
  },
  {
   "id": "F2-109",
   "lv": 2,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{(z-1)(z-3)}$ 을 환형 영역 $1\\lt |z|\\lt 3$ 에서 로랑 급수로 전개하시오.",
   "hint": "부분분수 $-\\frac12\\cdot\\frac{1}{z-1}+\\frac12\\cdot\\frac{1}{z-3}$. $|z|>1$ 이라 앞은 $\\frac1z$ 의 거듭제곱, $|z|\\lt 3$ 이라 뒤는 $z$ 의 거듭제곱으로 펼쳐요.",
   "ans": "$-\\dfrac12\\sum_{k=0}^\\infty\\dfrac{1}{z^{k+1}}-\\dfrac16\\sum_{k=0}^\\infty\\dfrac{z^k}{3^k}$",
   "sol": [
    "$\\frac{1}{z-1}=\\frac1z\\cdot\\frac{1}{1-1/z}=\\sum_{k=0}^\\infty\\frac{1}{z^{k+1}}$ ($|z|>1$)",
    "$\\frac{1}{z-3}=-\\frac13\\cdot\\frac{1}{1-z/3}=-\\frac13\\sum_{k=0}^\\infty\\frac{z^k}{3^k}$ ($|z|\\lt 3$)",
    "$f(z)=-\\frac12\\sum\\frac{1}{z^{k+1}}-\\frac16\\sum\\frac{z^k}{3^k}$"
   ]
  },
  {
   "id": "F2-110",
   "lv": 2,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 예제 유형 · 숫자 바꾼 문제",
   "q": "$f(z)=e^{-1/z^3}$ 의 $0\\lt |z|$ 에서의 로랑 급수를 구하고, $z=0$ 의 특이점 종류와 $\\operatorname{Res}(f,0)$ 을 쓰시오.",
   "hint": "$e^w=\\sum\\frac{w^k}{k!}$ 에 $w=-\\frac{1}{z^3}$ 을 넣어요.",
   "ans": "$\\sum_{k=0}^\\infty\\dfrac{(-1)^k}{k!\\,z^{3k}}=1-\\dfrac{1}{z^3}+\\dfrac{1}{2z^6}-\\cdots$, 본질적 특이점, $\\operatorname{Res}(f,0)=0$",
   "sol": [
    "$e^{-1/z^3}=1-\\frac{1}{z^3}+\\frac{1}{2!z^6}-\\frac{1}{3!z^9}+\\cdots$",
    "음의 거듭제곱 항이 무한히 많아 본질적 특이점",
    "$\\frac1z$ 항이 없으므로(차수가 모두 $3$ 의 배수) 유수는 $0$"
   ]
  },
  {
   "id": "F2-111",
   "lv": 2,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z^2(z-1)}$ 을 $0\\lt |z-1|\\lt 1$ 에서 로랑 급수로 전개하시오.",
   "hint": "$\\frac{1}{z^2}=\\frac{1}{(1+(z-1))^2}$. $\\frac{1}{(1+w)^2}=\\sum_{k=0}^\\infty(-1)^k(k+1)w^k$ ($|w|\\lt 1$) 를 써요.",
   "ans": "$\\sum_{k=0}^\\infty(-1)^k(k+1)(z-1)^{k-1}=\\dfrac{1}{z-1}-2+3(z-1)-4(z-1)^2+\\cdots$",
   "sol": [
    "$w=z-1$: $\\frac{1}{z^2}=\\frac{1}{(1+w)^2}=1-2w+3w^2-4w^3+\\cdots$",
    "$\\frac1w$ 을 곱하면 $\\frac{1}{z-1}-2+3(z-1)-4(z-1)^2+\\cdots$"
   ]
  },
  {
   "id": "F2-112",
   "lv": 2,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4 예제 유형 · 숫자 바꾼 문제",
   "q": "$z=0$ 이 다음 함수의 몇 차 영점인지 구하시오.<br>(a) $f(z)=e^z-1-z$&emsp;(b) $g(z)=(1-\\cos z)\\sin z$",
   "hint": "매클로린 급수의 가장 낮은 차수 항을 찾아요. 곱이면 두 인수의 차수를 더해요.",
   "ans": "(a) 2차 영점 $\\quad$ (b) 3차 영점",
   "sol": [
    "(a) $e^z-1-z=\\frac{z^2}{2!}+\\frac{z^3}{3!}+\\cdots$ → 가장 낮은 차수 $z^2$ → 2차",
    "(b) $1-\\cos z=\\frac{z^2}{2}-\\cdots$ (2차), $\\sin z=z-\\cdots$ (1차) → 곱은 $\\frac{z^3}{2}-\\cdots$ → 3차"
   ]
  },
  {
   "id": "F2-113",
   "lv": 2,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{\\sin z}{z^2(z-\\pi)}$ 의 특이점 $z=0$ 과 $z=\\pi$ 를 각각 분류하시오.",
   "hint": "분자 $\\sin z$ 는 $z=0$ 과 $z=\\pi$ 에서 1차 영점이에요. 분모의 영점 차수에서 분자의 영점 차수를 빼요.",
   "ans": "$z=0$: 1차 극점(단순극),&emsp;$z=\\pi$: 제거가능 특이점",
   "sol": [
    "$z=0$: 분모 2차 영점, 분자 1차 영점 → $2-1=1$ 차 극점 ($\\lim_{z\\to0}zf(z)=-\\frac1\\pi\\ne0$)",
    "$z=\\pi$: 분모 1차 영점, 분자 1차 영점 → 상쇄되어 제거가능 ($\\lim_{z\\to\\pi}f(z)=-\\frac{1}{\\pi^2}$)"
   ]
  },
  {
   "id": "F2-114",
   "lv": 2,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{z-1}{(z^2-1)^2}$ 의 극점과 그 차수를 구하시오.",
   "hint": "$(z^2-1)^2=(z-1)^2(z+1)^2$. 분자와 약분되는 인수를 먼저 정리해요.",
   "ans": "$z=1$: 1차 극점,&emsp;$z=-1$: 2차 극점",
   "sol": [
    "$f(z)=\\frac{z-1}{(z-1)^2(z+1)^2}=\\frac{1}{(z-1)(z+1)^2}$",
    "$z=1$ 은 1차 극점(분자의 영점과 한 번 상쇄), $z=-1$ 은 2차 극점"
   ]
  },
  {
   "id": "F2-115",
   "lv": 2,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{2z+6}{z^2+4}$ 의 두 극점에서의 유수를 각각 구하시오.",
   "hint": "$f=\\frac{g}{h}$, 1차 극점이면 $\\operatorname{Res}=\\frac{g(z_0)}{h'(z_0)}=\\frac{2z_0+6}{2z_0}$.",
   "ans": "$\\operatorname{Res}(f,2i)=1-\\dfrac32i$, $\\ \\operatorname{Res}(f,-2i)=1+\\dfrac32i$",
   "sol": [
    "극점 $z=\\pm2i$ (1차), $\\operatorname{Res}(f,z_0)=\\frac{2z_0+6}{2z_0}=1+\\frac{3}{z_0}$",
    "$z_0=2i$: $1+\\frac{3}{2i}=1-\\frac32i$",
    "$z_0=-2i$: $1-\\frac{3}{2i}=1+\\frac32i$"
   ]
  },
  {
   "id": "F2-116",
   "lv": 2,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 예제 2 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{(z-2)^2(z+1)}$ 의 $z=2$ 와 $z=-1$ 에서의 유수를 구하시오.",
   "hint": "$z=2$ 는 2차 극점: $\\operatorname{Res}=\\lim_{z\\to2}\\frac{d}{dz}\\left[(z-2)^2f(z)\\right]$.",
   "ans": "$\\operatorname{Res}(f,2)=-\\dfrac19$, $\\ \\operatorname{Res}(f,-1)=\\dfrac19$",
   "sol": [
    "$z=2$: $\\frac{d}{dz}\\frac{1}{z+1}=-\\frac{1}{(z+1)^2}$ → $z=2$ 에서 $-\\frac19$",
    "$z=-1$ (1차): $\\lim_{z\\to-1}\\frac{1}{(z-2)^2}=\\frac19$"
   ]
  },
  {
   "id": "F2-117",
   "lv": 2,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 예제 유형 · 숫자 바꾼 문제",
   "q": "양의 방향 원 $|z-2i|=2$ 에 대하여 $\\displaystyle\\oint\\frac{3z+2}{z^2+9}\\,dz$ 를 유수 정리로 구하시오.",
   "hint": "극점 $\\pm3i$ 중 원 $|z-2i|=2$ 안에 있는 것만 써요: $|3i-2i|=1$, $|-3i-2i|=5$.",
   "ans": "$\\dfrac{2\\pi}{3}+3\\pi i$",
   "sol": [
    "$z=3i$ 는 원 안($1\\lt 2$), $z=-3i$ 는 원 밖($5>2$)",
    "$\\operatorname{Res}(f,3i)=\\frac{9i+2}{6i}=\\frac32-\\frac{i}{3}$",
    "$2\\pi i\\left(\\frac32-\\frac i3\\right)=3\\pi i+\\frac{2\\pi}3$"
   ]
  },
  {
   "id": "F2-118",
   "lv": 2,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 예제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=1$ 에 대하여 $\\displaystyle\\oint\\frac{e^z}{z^3+2z^2}\\,dz$ 를 유수 정리로 구하시오.",
   "hint": "$z^3+2z^2=z^2(z+2)$. 원 안의 특이점은 2차 극점 $z=0$ 뿐이에요.",
   "ans": "$\\dfrac{\\pi i}{2}$",
   "sol": [
    "$z=0$ (2차 극점)만 원 안, $z=-2$ 는 원 밖",
    "$\\operatorname{Res}(f,0)=\\lim_{z\\to0}\\frac{d}{dz}\\frac{e^z}{z+2}=\\lim_{z\\to0}\\frac{e^z(z+1)}{(z+2)^2}=\\frac14$",
    "$2\\pi i\\cdot\\frac14=\\frac{\\pi i}2$"
   ]
  },
  {
   "id": "F2-119",
   "lv": 2,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 예제 유형 · 새 문제",
   "q": "복소적분을 이용해 $\\displaystyle\\int_0^{2\\pi}\\frac{d\\theta}{5+4\\sin\\theta}$ 를 구하시오.",
   "hint": "$z=e^{i\\theta}$: $\\sin\\theta=\\frac{z-z^{-1}}{2i}$, $d\\theta=\\frac{dz}{iz}$. 정리하면 $\\oint_{|z|=1}\\frac{dz}{2z^2+5iz-2}$.",
   "ans": "$\\dfrac{2\\pi}{3}$",
   "sol": [
    "$\\frac{1}{5+\\frac{2}{i}(z-z^{-1})}\\cdot\\frac{dz}{iz}=\\frac{dz}{5iz+2z^2-2}$",
    "$2z^2+5iz-2=0$ → $z=\\frac{-5i\\pm3i}{4}=-\\frac i2,\\ -2i$. 단위원 안에는 $z=-\\frac i2$ 만",
    "$\\operatorname{Res}=\\frac{1}{4z+5i}\\Big|_{z=-i/2}=\\frac{1}{3i}$ → $2\\pi i\\cdot\\frac{1}{3i}=\\frac{2\\pi}{3}$"
   ]
  },
  {
   "id": "F2-120",
   "lv": 2,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 예제 유형 · 새 문제",
   "q": "유수 정리를 이용해 $\\displaystyle\\int_{-\\infty}^{\\infty}\\frac{x^2}{(x^2+1)(x^2+9)}\\,dx$ 를 구하시오.",
   "hint": "분모 차수가 분자보다 2 크므로 상반평면 반원을 써요. 상반평면 극점은 $z=i$, $z=3i$.",
   "ans": "$\\dfrac\\pi4$",
   "sol": [
    "$\\operatorname{Res}(f,i)=\\frac{i^2}{(2i)(i^2+9)}=\\frac{-1}{16i}$",
    "$\\operatorname{Res}(f,3i)=\\frac{(3i)^2}{((3i)^2+1)(6i)}=\\frac{-9}{-48i}=\\frac{3}{16i}$",
    "$2\\pi i\\left(-\\frac{1}{16i}+\\frac{3}{16i}\\right)=2\\pi\\cdot\\frac18=\\frac\\pi4$"
   ]
  },
  {
   "id": "F3-01",
   "lv": 3,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 · 직교집합의 정의 · 숫자 바꾼 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$\\{\\phi_1, \\phi_2, \\dots\\}$ 가 구간 $[a,b]$ 에서 직교집합이면, 각 함수에 $0$ 이 아닌 상수 $c_n$ 을 곱한 $\\{c_1\\phi_1, c_2\\phi_2, \\dots\\}$ 도 $[a,b]$ 에서 직교집합이다.",
   "hint": "$m\\ne n$ 일 때 $(c_m\\phi_m, c_n\\phi_n)$ 을 내적의 성질로 정리해 봐요.",
   "ans": "참 (T)",
   "sol": [
    "$m\\ne n$ 이면 $(c_m\\phi_m,c_n\\phi_n)=\\int_a^bc_mc_n\\phi_m\\phi_n\\,dx=c_mc_n(\\phi_m,\\phi_n)=0$ 이므로 여전히 직교해요.",
    "$c_n\\ne0$ 이라 함수가 $0$ 이 되지도 않아요. 정규화($c_n=\\frac{1}{\\|\\phi_n\\|}$)도 이 성질의 한 경우예요."
   ]
  },
  {
   "id": "F3-02",
   "lv": 3,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 · 옛 기말 문제 은행 b12-3",
   "q": "주기 $2\\pi$ 인 함수 $f(x)$ 가 $-\\pi \\lt  x \\lt  0$ 에서 $-1$, $0 \\lt  x \\lt  \\pi$ 에서 $1$ 일 때, 푸리에 급수가 $x = 0, \\pm\\pi$ 에서 수렴하는 값을 각각 구하시오.",
   "hint": "디리클레 정리: 불연속점에서는 좌극한과 우극한의 평균으로 수렴해요. $x=\\pm\\pi$ 는 주기 확장한 그림에서 봐요.",
   "ans": "$x=0$ 에서 $0$, $x=\\pm\\pi$ 에서 $0$",
   "sol": [
    "디리클레 정리에 따라 각 점에서의 급수 합은 좌·우극한의 평균 $\\frac{f(x^+)+f(x^-)}{2}$ 입니다.",
    "• $x = 0$: $\\frac{1 + (-1)}{2} = 0$.",
    "• $x = \\pm\\pi$ (주기 $2\\pi$이므로 $x=-\\pi^-$ 는 $x=\\pi^-$ 와 같고, $x=\\pi^+$ 는 $x=-\\pi^+$ 와 같음): $\\frac{1 + (-1)}{2} = 0$."
   ]
  },
  {
   "id": "F3-03",
   "lv": 3,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 · 옛 기말 문제 은행 b15-2 (개념 정리 예상 문제 15-1)",
   "q": "앞 문항의 결과를 바탕으로 $x > 0, a > 0$ 일 때 이상적분 $\\int_0^{\\infty} \\frac{\\cos(\\alpha x)}{a^2+\\alpha^2}\\,d\\alpha$ 를 구하시오.",
   "hint": "코사인 역변환 $f(x)=\\frac2\\pi\\int_0^\\infty\\mathcal F_c\\{f\\}\\cos\\alpha x\\,d\\alpha$ 에 $\\mathcal F_c\\{e^{-ax}\\}=\\frac{a}{a^2+\\alpha^2}$ 를 넣어요.",
   "ans": "$\\dfrac{\\pi}{2a}e^{-ax}$",
   "sol": [
    "코사인 역변환 공식 $e^{-ax} = \\frac{2}{\\pi}\\int_0^{\\infty} \\mathcal{F}_c\\{f\\}\\cos(\\alpha x)\\,d\\alpha = \\frac{2}{\\pi}\\int_0^{\\infty} \\frac{a}{a^2+\\alpha^2}\\cos(\\alpha x)\\,d\\alpha$ 에서 양변을 $a$ 로 나누면",
    "$$\\int_0^{\\infty} \\frac{\\cos(\\alpha x)}{a^2+\\alpha^2}\\,d\\alpha = \\frac{\\pi}{2a}e^{-ax}$$"
   ]
  },
  {
   "id": "F3-04",
   "lv": 3,
   "ch": 17,
   "sec": "17.4",
   "type": "17-cr",
   "src": "Zill 17.4 · 해석성의 정의 · 숫자 바꾼 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>함수 $f$ 가 한 점 $z_0$ 에서 미분가능하면 $f$ 는 $z_0$ 에서 해석적(analytic)이다.",
   "hint": "해석성의 정의(그 점의 근방 전체에서 미분가능)와 비교하고, 한 점에서만 미분가능한 함수를 떠올려 봐요.",
   "ans": "거짓 (F)",
   "sol": [
    "$z_0$ 에서 해석적이려면 $z_0$ 의 어떤 근방의 모든 점에서 미분가능해야 해요. 한 점에서의 미분가능성만으로는 부족해요.",
    "반례: $f(z)=|z|^2$ 은 $u=x^2+y^2$, $v=0$ 이라 C-R 방정식이 원점에서만 성립해요. $z=0$ 에서 미분가능하지만 해석적인 점은 없어요."
   ]
  },
  {
   "id": "F3-05",
   "lv": 3,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 · 옛 기말 문제 은행 b17-3 (개념 정리 실전 3번과 같은 문제)",
   "q": "$u(x,y) = e^x(x\\cos y - y\\sin y)$ 가 조화함수임을 보이고, $f(0)=0$ 인 해석함수 $f(z) = u+iv$ 를 구하시오.",
   "hint": "$u_{xx}+u_{yy}=0$ 을 확인한 뒤, $v_y=u_x$ 를 $y$ 로 적분하고 $v_x=-u_y$ 로 $h(x)$ 를 정해요.",
   "ans": "$f(z)=ze^z$",
   "sol": [
    "$u_x = e^x(x\\cos y - y\\sin y + \\cos y)$, $u_y = e^x(-x\\sin y - \\sin y - y\\cos y)$.",
    "C-R 방정식 $v_y = u_x$ 를 $y$ 로 적분하면 $v(x,y) = e^x(y\\cos y + x\\sin y) + h(x)$.",
    "$v_x = e^x(y\\cos y + x\\sin y + \\sin y) + h'(x) = -u_y$ 에서 $h'(x) = 0$, $f(0)=0$ 이므로 $h(x)=0$.",
    "정리하면 $f(z) = e^x[(x+iy)(\\cos y + i\\sin y)] = z e^z$ 입니다."
   ]
  },
  {
   "id": "F3-06",
   "lv": 3,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 · 조화함수의 정의 · 숫자 바꾼 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>실함수 $u(x,y) = e^{-y}\\sin x$ 는 모든 점에서 조화함수(harmonic function)이다.",
   "hint": "$u_{xx}+u_{yy}$ 를 직접 계산하거나, 전해석함수 $e^{iz}$ 의 허수부와 비교해요.",
   "ans": "참 (T)",
   "sol": [
    "$u_{xx}=-e^{-y}\\sin x$, $u_{yy}=e^{-y}\\sin x$ → $u_{xx}+u_{yy}=0$ 이고 2계 편도함수가 연속이에요.",
    "실제로 $e^{iz}=e^{-y}(\\cos x+i\\sin x)$ 의 허수부라서 조화함수예요."
   ]
  },
  {
   "id": "F3-07",
   "lv": 3,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 · 로그의 주값 · 숫자 바꾼 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$0$이 아닌 임의의 복소수 $z$에 대해 $\\operatorname{Ln}\\bar z = \\overline{\\operatorname{Ln}z}$ 가 항상 성립한다.",
   "hint": "$z=-1$ 처럼 $\\operatorname{Arg}z=\\pi$ 인 음의 실수를 넣어 봐요. 주편각의 범위는 $-\\pi\\lt \\operatorname{Arg}z\\le\\pi$ 예요.",
   "ans": "거짓 (F)",
   "sol": [
    "$\\operatorname{Ln}z=\\ln|z|+i\\operatorname{Arg}z$ 이고 $|\\bar z|=|z|$ 이므로, 성립하려면 $\\operatorname{Arg}\\bar z=-\\operatorname{Arg}z$ 여야 해요.",
    "음의 실수에서는 깨져요. 반례 $z=-1$: $\\operatorname{Ln}\\bar z=\\operatorname{Ln}(-1)=\\pi i$ 이지만 $\\overline{\\operatorname{Ln}(-1)}=-\\pi i$. (음의 실수축 밖에서는 성립해요.)"
   ]
  },
  {
   "id": "F3-08",
   "lv": 3,
   "ch": 17,
   "sec": "17.7",
   "type": "17-trans",
   "src": "Zill 17.7 · 옛 기말 문제 은행 b17-4 · 숫자 바꾼 문제",
   "q": "방정식 $\\cos z = 5$ 를 만족하는 모든 복소수 $z$ 를 구하시오.",
   "hint": "$\\cos z=\\frac{e^{iz}+e^{-iz}}{2}$ 에서 $t=e^{iz}$ 로 두면 $t^2-10t+1=0$ 이에요.",
   "ans": "$z=2n\\pi\\pm i\\ln(5+2\\sqrt{6})\\ (n\\in\\mathbb Z)$",
   "sol": [
    "$\\frac{e^{iz}+e^{-iz}}{2} = 5 \\implies (e^{iz})^2 - 10(e^{iz}) + 1 = 0$.",
    "$e^{iz} = 5 \\pm 2\\sqrt{6}$ (두 근의 곱이 $1$ 이므로 서로 역수 관계).",
    "$iz = \\ln(5 \\pm 2\\sqrt{6}) + 2n\\pi i \\implies z = 2n\\pi \\mp i\\ln(5 + 2\\sqrt{6})$ ($n \\in \\mathbb{Z}$), 부호 정리 시 $z = 2n\\pi \\pm i\\ln(5 + 2\\sqrt{6})$ 입니다."
   ]
  },
  {
   "id": "F3-09",
   "lv": 3,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 · 옛 개념 정리 참·거짓 TF-4",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>영역 $D$에서 연속인 함수 $f$가 역도함수 $F$를 가지면, $D$가 단순연결영역이 아니더라도 $\\int_C f(z)\\,dz$는 경로에 무관하다.",
   "hint": "복소 선적분의 기본정리가 쓰는 조건(연속 · 역도함수 존재)에 단순연결이 들어가는지 확인해요.",
   "ans": "참 (T)",
   "sol": [
    "복소 선적분의 기본정리는 일반 영역 + 연속 + 역도함수 존재만으로 성립함."
   ]
  },
  {
   "id": "F3-10",
   "lv": 3,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 · 옛 기말 문제 은행 b18-3 (개념 정리 예상 문제 18-1(b)와 같은 문제)",
   "q": "반시계 방향 원 $|z| = 2$ 위에서 $\\oint_{|z|=2} \\frac{e^{2z}}{(z-1)^3(z-5)}\\,dz$ 를 계산하시오.",
   "hint": "원 밖의 특이점 $z=5$ 는 $f(z)=\\frac{e^{2z}}{z-5}$ 로 분자에 올리고, $(z-1)^3$ 이므로 $n=2$ 인 고계 도함수 공식을 써요.",
   "ans": "$-\\dfrac{41}{32}\\pi e^2 i$",
   "sol": [
    "$z=5$ 는 $|z|=2$ 외부이므로 $f(z) = \\frac{e^{2z}}{z-5}$ 로 두면 $|z|=2$ 내부에서 해석적입니다. $z_0 = 1$ ($n=2$, 분모 $(z-1)^{2+1}$)에 고계 도함수 공식을 적용하면",
    "$$\\oint_{|z|=2} \\frac{f(z)}{(z-1)^3}\\,dz = \\frac{2\\pi i}{2!} f''(1) = \\pi i f''(1)$$",
    "$f'(z) = \\frac{e^{2z}(2z-11)}{(z-5)^2}$, $f''(z) = \\frac{e^{2z}(4z^2 - 44z + 122)}{(z-5)^3}$ 이므로 $f''(1) = \\frac{e^2(4 - 44 + 122)}{(-4)^3} = -\\frac{41}{32}e^2$.",
    "따라서 적분값은 $\\pi i\\cdot\\left(-\\frac{41}{32}e^2\\right) = -\\frac{41}{32}\\pi e^2 i$ 예요."
   ]
  },
  {
   "id": "F3-11",
   "lv": 3,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 · 로랑 급수의 주부 · 숫자 바꾼 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>함수 $f(z) = \\dfrac{e^z}{z^2(z-1)}$를 $0 \\lt  |z| \\lt  1$에서 로랑 급수로 전개하면 주부(principal part)는 항이 정확히 두 개다.",
   "hint": "$\\frac{e^z}{z-1}=-e^z\\cdot\\frac{1}{1-z}$ 의 매클로린 급수를 처음 몇 항만 구한 뒤 $z^2$ 으로 나눠요.",
   "ans": "참 (T)",
   "sol": [
    "$\\frac{e^z}{1-z}=\\left(1+z+\\frac{z^2}{2}+\\cdots\\right)(1+z+z^2+\\cdots)=1+2z+\\frac52z^2+\\cdots$",
    "$f(z)=-\\frac{1}{z^2}\\cdot\\frac{e^z}{1-z}=-\\frac{1}{z^2}-\\frac{2}{z}-\\frac52-\\cdots$ → 주부는 $-\\frac1{z^2}-\\frac2z$ 두 항이고, 해석부도 있어요."
   ]
  },
  {
   "id": "F3-12",
   "lv": 3,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4 · 옛 기말 문제 은행 b19-2",
   "q": "$g(z) = \\frac{z^2 - 1}{(z - 1)^2}$ 의 $z = 1$ 에서 특이점 종류와 유수 $\\text{Res}(g, 1)$ 를 구하시오.",
   "hint": "분자도 $z=1$ 에서 $0$ 이에요. 공통 인수 $(z-1)$ 을 먼저 약분하고 극점의 차수를 정해요.",
   "ans": "1차 극점, $\\operatorname{Res}(g,1)=2$",
   "sol": [
    "$g(z) = \\frac{(z-1)(z+1)}{(z-1)^2} = \\frac{z+1}{z-1}$ 로 분자·분모의 $(z-1)$ 인수가 1차씩 상쇄됩니다.",
    "따라서 $z=1$ 은 <b>1차 극점(simple pole)</b>이며, $\\text{Res}(g, 1) = \\lim_{z\\to 1}(z-1)\\frac{z+1}{z-1} = 2$ 입니다."
   ]
  },
  {
   "id": "F3-13",
   "lv": 3,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4 · 극점의 차수 · 숫자 바꾼 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>함수 $f(z) = \\dfrac{\\sin^2 z}{z^3}$에 대하여 $z = 0$는 차수(order)가 $3$인 극점(pole)이다.",
   "hint": "분자 $\\sin^2z$ 가 $z=0$ 에서 몇 차 영점인지 먼저 세요.",
   "ans": "거짓 (F)",
   "sol": [
    "분자 $\\sin^2 z$가 $z=0$에서 2차 영점이므로 분모의 3차 영점과 약분되어 <b>1차 극점(simple pole)</b>이 됨.",
    "실제로 $\\frac{\\sin^2z}{z^3}=\\frac{z^2-\\frac{z^4}{3}+\\cdots}{z^3}=\\frac1z-\\frac z3+\\cdots$"
   ]
  },
  {
   "id": "F3-14",
   "lv": 3,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 · 우회 경로 · 숫자 바꾼 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>코시 주값 $\\displaystyle\\text{P.V.}\\int_{-\\infty}^{\\infty} \\frac{x \\sin 2x}{(x-1)(x+3)}\\,dx$ 는 우회 경로와 유수 정리를 이용해 계산할 수 있다.",
   "hint": "분모와 분자의 차수 차이($e^{i\\alpha z}$ 꼴은 분모 차수가 $1$ 만 높아도 큰 반원 위 적분이 $0$ 으로 가요)와, 실축 위 극점이 단순극점인지 봐요.",
   "ans": "참 (T)",
   "sol": [
    "$f(z)=\\frac{ze^{2iz}}{(z-1)(z+3)}$ 로 두면 분모 차수(2) $-$ 분자 차수(1) $=1$ 이고 $\\alpha=2>0$ 이라 큰 반원 위 적분이 $0$ 으로 가요.",
    "실축 위의 $z=1,\\ -3$ 은 단순극점이라 작은 반원으로 우회하면 각각 $\\pi i\\operatorname{Res}$ 만큼 더해져요. 마지막에 허수부를 취하면 돼요."
   ]
  },
  {
   "id": "F3-15",
   "lv": 3,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 연습문제 유형 · 새 문제",
   "q": "구간 $[0,2]$ 에서 $f_1(x)=1$ 과 $f_2(x)=x+c$ 가 직교하도록 상수 $c$ 를 정하고, 그때 $\\|f_2\\|$ 를 구하시오.",
   "hint": "$(f_1,f_2)=\\int_0^2(x+c)\\,dx=0$ 을 풀어요. 노름은 $\\sqrt{\\int_0^2f_2^2\\,dx}$.",
   "ans": "$c=-1$, $\\ \\|f_2\\|=\\dfrac{\\sqrt6}{3}$",
   "sol": [
    "$\\int_0^2(x+c)\\,dx=2+2c=0$ → $c=-1$",
    "$\\|x-1\\|^2=\\int_0^2(x-1)^2dx=\\left[\\frac{(x-1)^3}3\\right]_0^2=\\frac23$ → $\\|f_2\\|=\\sqrt{\\frac23}=\\frac{\\sqrt6}3$"
   ]
  },
  {
   "id": "F3-16",
   "lv": 3,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 연습문제 유형 · 숫자 바꾼 문제",
   "q": "$f(x)=\\pi-2x\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하시오. 또 (a) 급수가 $x=\\pi$ 에서 수렴하는 값과 (b) $x=\\frac\\pi2$ 를 대입해 얻는 $\\displaystyle\\sum_{k=0}^\\infty\\frac{(-1)^k}{2k+1}$ 의 값을 구하시오.",
   "hint": "$\\pi-2x$ 에서 $\\pi$ 는 상수항, $-2x$ 는 기함수 부분이에요. $x=\\pi$ 는 주기 확장의 불연속점이에요.",
   "ans": "$\\pi-2x\\sim\\pi+4\\sum_{n=1}^\\infty\\dfrac{(-1)^{n}}{n}\\sin nx$, $\\ $ (a) $\\pi$ $\\ $ (b) $\\dfrac\\pi4$",
   "sol": [
    "$a_0=\\frac1\\pi\\int_{-\\pi}^\\pi(\\pi-2x)dx=2\\pi$ → 상수항 $\\pi$, $\\ a_n=0$, $\\ b_n=\\frac1\\pi\\int_{-\\pi}^\\pi(-2x)\\sin nx\\,dx=-2\\cdot\\frac{2(-1)^{n+1}}{n}=\\frac{4(-1)^n}{n}$",
    "(a) $x=\\pi$: $\\frac{f(\\pi^-)+f(-\\pi^+)}{2}=\\frac{-\\pi+3\\pi}{2}=\\pi$",
    "(b) $x=\\frac\\pi2$: $f=0$, $n=2k+1$ 에서 $(-1)^n\\sin\\frac{n\\pi}{2}=-(-1)^k$ 이므로 $0=\\pi-4\\left(1-\\frac13+\\frac15-\\cdots\\right)$ → $\\sum_{k=0}^\\infty\\frac{(-1)^k}{2k+1}=\\frac\\pi4$"
   ]
  },
  {
   "id": "F3-17",
   "lv": 3,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=x(\\pi-x)\\ (0\\lt x\\lt \\pi)$ 를 푸리에 코사인 급수로 전개하고, $x=0$ 을 대입해 $\\displaystyle\\sum_{k=1}^\\infty\\frac{1}{k^2}$ 을 구하시오.",
   "hint": "$a_n=\\frac2\\pi\\int_0^\\pi x(\\pi-x)\\cos nx\\,dx$ 는 홀수 $n$ 에서 $0$ 이에요. 우함수 확장은 $x=0$ 에서 연속이에요.",
   "ans": "$x(\\pi-x)\\sim\\dfrac{\\pi^2}6-\\sum_{k=1}^\\infty\\dfrac{\\cos2kx}{k^2}$, $\\ \\sum\\dfrac1{k^2}=\\dfrac{\\pi^2}6$",
   "sol": [
    "$a_0=\\frac2\\pi\\int_0^\\pi x(\\pi-x)dx=\\frac{\\pi^2}3$ → 상수항 $\\frac{\\pi^2}6$",
    "$a_n=-\\frac{2(1+(-1)^n)}{n^2}$: 홀수 $n$ 은 $0$, $n=2k$ 이면 $-\\frac{4}{4k^2}=-\\frac1{k^2}$",
    "$x=0$: $0=\\frac{\\pi^2}6-\\sum\\frac1{k^2}$ → $\\sum_{k=1}^\\infty\\frac1{k^2}=\\frac{\\pi^2}6$"
   ]
  },
  {
   "id": "F3-18",
   "lv": 3,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\cos x\\ (0\\lt x\\lt \\pi)$ 를 푸리에 사인 급수로 전개하시오.",
   "hint": "$b_n=\\frac2\\pi\\int_0^\\pi\\cos x\\sin nx\\,dx$, 곱을 합으로: $\\cos x\\sin nx=\\frac12[\\sin(n+1)x+\\sin(n-1)x]$. $n=1$ 은 따로 계산해요.",
   "ans": "$\\cos x\\sim\\dfrac8\\pi\\sum_{k=1}^\\infty\\dfrac{k\\sin2kx}{4k^2-1}$",
   "sol": [
    "$n=1$: $b_1=\\frac2\\pi\\int_0^\\pi\\cos x\\sin x\\,dx=0$",
    "$n\\ge2$: $b_n=\\frac1\\pi\\left[\\frac{1-\\cos(n+1)\\pi}{n+1}+\\frac{1-\\cos(n-1)\\pi}{n-1}\\right]=\\frac{2n(1+(-1)^n)}{\\pi(n^2-1)}$",
    "홀수 $n$ 은 $0$, $n=2k$ 이면 $b_{2k}=\\frac{8k}{\\pi(4k^2-1)}$"
   ]
  },
  {
   "id": "F3-19",
   "lv": 3,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}-1,&amp;-1\\lt x\\lt 0\\\\1,&amp;0\\lt x\\lt 1\\\\0,&amp;|x|>1\\end{cases}$ 의 푸리에 적분 표현을 구하고, $x=1$ 에서의 수렴값을 이용해 $\\displaystyle\\int_0^\\infty\\frac{(1-\\cos\\alpha)\\sin\\alpha}{\\alpha}\\,d\\alpha$ 를 구하시오.",
   "hint": "기함수라 $A(\\alpha)=0$, $B(\\alpha)=2\\int_0^1\\sin\\alpha x\\,dx$. $x=1$ 은 불연속점이라 평균 $\\frac{1+0}{2}$ 으로 수렴해요.",
   "ans": "$f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{1-\\cos\\alpha}{\\alpha}\\sin\\alpha x\\,d\\alpha$, $\\ $ 적분값 $\\dfrac\\pi4$",
   "sol": [
    "$B(\\alpha)=2\\int_0^1\\sin\\alpha x\\,dx=\\frac{2(1-\\cos\\alpha)}{\\alpha}$ → $f(x)=\\frac1\\pi\\int_0^\\infty B(\\alpha)\\sin\\alpha x\\,d\\alpha$",
    "$x=1$: $\\frac12=\\frac2\\pi\\int_0^\\infty\\frac{(1-\\cos\\alpha)\\sin\\alpha}{\\alpha}d\\alpha$ → $\\frac\\pi4$"
   ]
  },
  {
   "id": "F3-20",
   "lv": 3,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1-x^2,&amp;|x|\\lt 1\\\\0,&amp;|x|>1\\end{cases}$ 의 푸리에 적분 표현을 구하고, 이를 이용해 $\\displaystyle\\int_0^\\infty\\frac{\\sin\\alpha-\\alpha\\cos\\alpha}{\\alpha^3}\\,d\\alpha$ 를 구하시오.",
   "hint": "우함수라 $A(\\alpha)=\\int_{-1}^1(1-x^2)\\cos\\alpha x\\,dx$ (부분적분 두 번). $f$ 는 $x=0$ 에서 연속이고 $f(0)=1$ 이에요.",
   "ans": "$f(x)=\\dfrac4\\pi\\displaystyle\\int_0^\\infty\\frac{\\sin\\alpha-\\alpha\\cos\\alpha}{\\alpha^3}\\cos\\alpha x\\,d\\alpha$, $\\ $ 적분값 $\\dfrac\\pi4$",
   "sol": [
    "$A(\\alpha)=2\\int_0^1(1-x^2)\\cos\\alpha x\\,dx=\\frac{4(\\sin\\alpha-\\alpha\\cos\\alpha)}{\\alpha^3}$, $\\ B(\\alpha)=0$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha$",
    "$x=0$: $1=\\frac4\\pi\\int_0^\\infty\\frac{\\sin\\alpha-\\alpha\\cos\\alpha}{\\alpha^3}d\\alpha$ → $\\frac\\pi4$"
   ]
  },
  {
   "id": "F3-21",
   "lv": 3,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 연습문제 유형 · 새 문제",
   "q": "$\\mathcal F_c\\{e^{-x}\\}=\\dfrac{1}{1+\\alpha^2}$ 과 코사인 역변환 식을 이용해 $\\mathcal F_c\\left\\{\\dfrac{1}{1+x^2}\\right\\}$ 를 구하시오. ($\\alpha>0$)",
   "hint": "역변환 $e^{-x}=\\frac2\\pi\\int_0^\\infty\\frac{\\cos\\alpha x}{1+\\alpha^2}d\\alpha$ 에서 문자 $x$ 와 $\\alpha$ 의 역할을 바꿔 읽어요.",
   "ans": "$\\mathcal F_c\\left\\{\\dfrac1{1+x^2}\\right\\}=\\dfrac\\pi2e^{-\\alpha}$",
   "sol": [
    "$e^{-x}=\\frac2\\pi\\int_0^\\infty\\frac{\\cos\\alpha x}{1+\\alpha^2}d\\alpha$ → $\\int_0^\\infty\\frac{\\cos\\alpha x}{1+\\alpha^2}d\\alpha=\\frac\\pi2e^{-x}\\ (x>0)$",
    "적분 변수와 매개변수의 이름을 바꾸면 $\\int_0^\\infty\\frac{\\cos\\alpha x}{1+x^2}dx=\\frac\\pi2e^{-\\alpha}$, 즉 $\\mathcal F_c\\left\\{\\frac1{1+x^2}\\right\\}=\\frac\\pi2e^{-\\alpha}$"
   ]
  },
  {
   "id": "F3-22",
   "lv": 3,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 연습문제 유형 · 새 문제",
   "q": "성질 $\\mathcal F_c\\{f''(x)\\}=-\\alpha^2F(\\alpha)-f'(0)$ ($F=\\mathcal F_c\\{f\\}$) 를 이용해 $f(x)=e^{-ax}\\ (a>0)$ 의 푸리에 코사인 변환을 구하시오.",
   "hint": "$f''=a^2f$ 이므로 왼쪽은 $a^2F(\\alpha)$, $f'(0)=-a$ 예요. $F$ 에 관한 일차방정식을 풀어요.",
   "ans": "$\\mathcal F_c\\{e^{-ax}\\}=\\dfrac{a}{a^2+\\alpha^2}$",
   "sol": [
    "$f''(x)=a^2e^{-ax}$ → $\\mathcal F_c\\{f''\\}=a^2F(\\alpha)$, $\\ f'(0)=-a$",
    "$a^2F=-\\alpha^2F+a$ → $F(\\alpha)=\\frac{a}{a^2+\\alpha^2}$ (직접 적분한 값과 같아요)"
   ]
  },
  {
   "id": "F3-23",
   "lv": 3,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 연습문제 유형 · 새 문제",
   "q": "방정식 $z^6+64=0$ 의 근을 모두 직교형식으로 구하시오.",
   "hint": "$-64=64(\\cos\\pi+i\\sin\\pi)$, 근은 $2\\left[\\cos\\frac{\\pi+2k\\pi}6+i\\sin\\frac{\\pi+2k\\pi}6\\right]\\ (k=0,\\dots,5)$.",
   "ans": "$\\pm\\sqrt3\\pm i$ (네 개), $\\ \\pm2i$",
   "sol": [
    "$|z|=64^{1/6}=2$, 편각 $\\frac\\pi6,\\ \\frac\\pi2,\\ \\frac{5\\pi}6,\\ \\frac{7\\pi}6,\\ \\frac{3\\pi}2,\\ \\frac{11\\pi}6$",
    "$\\sqrt3+i,\\ 2i,\\ -\\sqrt3+i,\\ -\\sqrt3-i,\\ -2i,\\ \\sqrt3-i$"
   ]
  },
  {
   "id": "F3-24",
   "lv": 3,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=3$ 에 대하여 $\\displaystyle\\oint\\frac{e^z}{z(z-2)}\\,dz$ 를 구하시오.",
   "hint": "두 특이점 $0,\\ 2$ 가 모두 원 안이에요. $\\frac1{z(z-2)}=\\frac12\\left(\\frac1{z-2}-\\frac1z\\right)$ 로 나눠 코시 적분 공식을 두 번 써요.",
   "ans": "$\\pi i(e^2-1)$",
   "sol": [
    "$\\oint\\frac{e^z}{z(z-2)}dz=\\frac12\\oint\\frac{e^z}{z-2}dz-\\frac12\\oint\\frac{e^z}{z}dz$",
    "$=\\frac12\\cdot2\\pi ie^2-\\frac12\\cdot2\\pi i=\\pi i(e^2-1)$"
   ]
  },
  {
   "id": "F3-25",
   "lv": 3,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z-i|=1$ 에 대하여 $\\displaystyle\\oint\\frac{dz}{(z^2+1)^2}$ 을 구하시오.",
   "hint": "원 안의 특이점은 $z=i$ 뿐이에요. $\\frac{1}{(z^2+1)^2}=\\frac{(z+i)^{-2}}{(z-i)^2}$ 로 보고 $n=1$ 인 도함수 공식을 써요.",
   "ans": "$\\dfrac\\pi2$",
   "sol": [
    "$f(z)=(z+i)^{-2}$ 는 원 안에서 해석적, $\\oint\\frac{f(z)}{(z-i)^2}dz=2\\pi if'(i)$",
    "$f'(z)=-2(z+i)^{-3}$, $\\ f'(i)=-\\frac{2}{(2i)^3}=\\frac{1}{4i}$ → $2\\pi i\\cdot\\frac1{4i}=\\frac\\pi2$"
   ]
  },
  {
   "id": "F3-26",
   "lv": 3,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 연습문제 유형 · 새 문제",
   "q": "양의 방향 단위원 $C:\\ |z|=1$ 에 대하여 $\\displaystyle\\oint_C\\operatorname{Im}(z)\\,dz$ 를 구하시오.",
   "hint": "$z=e^{it}$, $\\operatorname{Im}z=\\sin t$, $dz=ie^{it}dt=i(\\cos t+i\\sin t)dt$.",
   "ans": "$-\\pi$",
   "sol": [
    "$\\oint\\operatorname{Im}z\\,dz=\\int_0^{2\\pi}\\sin t\\cdot i(\\cos t+i\\sin t)\\,dt=i\\int_0^{2\\pi}\\sin t\\cos t\\,dt-\\int_0^{2\\pi}\\sin^2t\\,dt$",
    "$=0-\\pi=-\\pi$ ($\\operatorname{Im}z$ 는 해석적이 아니라 닫힌 경로 적분이 $0$ 이 아니에요)"
   ]
  },
  {
   "id": "F3-27",
   "lv": 3,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 연습문제 유형 · 새 문제",
   "q": "$0$ 에서 $\\pi i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\\displaystyle\\int_C z\\sin z\\,dz$ 를 구하시오.",
   "hint": "전해석함수라 경로에 무관해요. 부분적분으로 역도함수 $\\sin z-z\\cos z$ 를 구하고, $\\sin(iy)=i\\sinh y$, $\\cos(iy)=\\cosh y$.",
   "ans": "$i(\\sinh\\pi-\\pi\\cosh\\pi)$",
   "sol": [
    "$\\int z\\sin z\\,dz=-z\\cos z+\\int\\cos z\\,dz=\\sin z-z\\cos z$",
    "$[\\sin z-z\\cos z]_0^{\\pi i}=\\sin(\\pi i)-\\pi i\\cos(\\pi i)=i\\sinh\\pi-\\pi i\\cosh\\pi$"
   ]
  },
  {
   "id": "F3-28",
   "lv": 3,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{(z-1)(z-2)}$ 을 $0\\lt |z-1|\\lt 1$ 에서 로랑 급수로 전개하시오.",
   "hint": "$w=z-1$ 로 두면 $f=\\frac{1}{w(w-1)}=-\\frac1w\\cdot\\frac1{1-w}$, $|w|\\lt 1$.",
   "ans": "$-\\sum_{k=-1}^\\infty(z-1)^k=-\\dfrac{1}{z-1}-1-(z-1)-(z-1)^2-\\cdots$",
   "sol": [
    "$w=z-1$: $\\frac{1}{w(w-1)}=-\\frac1w\\sum_{k=0}^\\infty w^k=-\\sum_{k=0}^\\infty w^{k-1}$",
    "$=-\\frac{1}{z-1}-1-(z-1)-(z-1)^2-\\cdots$"
   ]
  },
  {
   "id": "F3-29",
   "lv": 3,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 연습문제 유형 · 숫자 바꾼 문제",
   "q": "양의 방향 원 $|z|=5$ 에 대하여 $\\displaystyle\\oint\\tan z\\,dz$ 를 구하시오.",
   "hint": "$\\tan z=\\frac{\\sin z}{\\cos z}$ 의 극점은 $\\cos z=0$ 인 $\\frac\\pi2+n\\pi$. $\\frac{3\\pi}2\\approx4.71\\lt 5\\lt \\frac{5\\pi}{2}$ 예요. 단순극점 유수는 $\\frac{g(z_0)}{h'(z_0)}$.",
   "ans": "$-8\\pi i$",
   "sol": [
    "원 안의 극점 $\\pm\\frac\\pi2,\\ \\pm\\frac{3\\pi}2$ (네 개, $\\frac{5\\pi}2>5$ 는 밖), 모두 단순극점",
    "$\\operatorname{Res}=\\frac{\\sin z_0}{-\\sin z_0}=-1$ (네 점 모두)",
    "$\\oint\\tan z\\,dz=2\\pi i\\cdot4\\cdot(-1)=-8\\pi i$"
   ]
  },
  {
   "id": "F3-30",
   "lv": 3,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 연습문제 유형 · 새 문제",
   "q": "유수 정리를 이용해 $\\displaystyle\\int_{-\\infty}^{\\infty}\\frac{\\cos x}{x^2+1}\\,dx$ 를 구하시오.",
   "hint": "$\\cos x$ 대신 $e^{iz}$ 를 써서 $\\oint\\frac{e^{iz}}{z^2+1}dz$ 를 계산하고 실수부를 취해요. 상반평면 극점은 $z=i$.",
   "ans": "$\\dfrac\\pi e$",
   "sol": [
    "$\\operatorname{Res}\\left(\\frac{e^{iz}}{z^2+1},i\\right)=\\frac{e^{-1}}{2i}$",
    "$\\int_{-\\infty}^\\infty\\frac{e^{ix}}{x^2+1}dx=2\\pi i\\cdot\\frac{e^{-1}}{2i}=\\frac\\pi e$ (분모 차수가 분자보다 $1$ 이상 높아 $R\\to\\infty$ 에서 반원 위 적분은 $0$)",
    "실수부: $\\int_{-\\infty}^\\infty\\frac{\\cos x}{x^2+1}dx=\\frac\\pi e$"
   ]
  },
  {
   "id": "F3-31",
   "lv": 3,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 개념 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>두 함수가 구간 $[-\\pi,\\pi]$ 에서 직교하면 구간 $[0,\\pi]$ 에서도 직교한다.",
   "hint": "직교는 구간이 정해져야 의미가 있어요. $f_1=1$, $f_2=x$ 로 두 구간의 내적을 각각 계산해 봐요.",
   "ans": "거짓 (F)",
   "sol": [
    "반례: $f_1=1$, $f_2=x$. $[-\\pi,\\pi]$ 에서는 $\\int_{-\\pi}^{\\pi}x\\,dx=0$ 이라 직교",
    "$[0,\\pi]$ 에서는 $\\int_0^\\pi x\\,dx=\\frac{\\pi^2}{2}\\ne0$ 이라 직교하지 않아요."
   ]
  },
  {
   "id": "F3-32",
   "lv": 3,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 연습문제 유형 · 새 문제",
   "q": "$m\\ne n$ 인 양의 정수에 대하여 $\\displaystyle\\int_0^p\\sin\\frac{m\\pi x}{p}\\sin\\frac{n\\pi x}{p}\\,dx=0$ 임을 보이고, $m=n$ 일 때의 값을 구하시오.",
   "hint": "곱을 합으로: $\\sin a\\sin b=\\frac12[\\cos(a-b)-\\cos(a+b)]$. $m\\pm n$ 이 $0$ 이 아닌 정수이면 $\\sin(m\\pm n)\\pi=0$.",
   "ans": "$m\\ne n$: $0$,&emsp;$m=n$: $\\dfrac p2$",
   "sol": [
    "$\\int_0^p\\frac12\\left[\\cos\\frac{(m-n)\\pi x}{p}-\\cos\\frac{(m+n)\\pi x}{p}\\right]dx=\\frac{p}{2\\pi}\\left[\\frac{\\sin(m-n)\\pi}{m-n}-\\frac{\\sin(m+n)\\pi}{m+n}\\right]=0$",
    "$m=n$: $\\int_0^p\\frac{1-\\cos\\frac{2n\\pi x}{p}}{2}\\,dx=\\frac p2$ → $\\left\\{\\sin\\frac{n\\pi x}{p}\\right\\}$ 는 $[0,p]$ 에서 직교집합, 노름 $\\sqrt{p/2}$"
   ]
  },
  {
   "id": "F3-33",
   "lv": 3,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 연습문제 유형 · 새 문제",
   "q": "$f_3(x)=x^2+c_1x+c_2$ 가 구간 $[-1,1]$ 에서 $f_1(x)=1$, $f_2(x)=x$ 와 모두 직교하도록 상수 $c_1,\\ c_2$ 를 정하시오.",
   "hint": "$(f_3,1)=0$, $(f_3,x)=0$ 두 식을 세워요. 기함수 항은 적분하면 사라져요.",
   "ans": "$c_1=0$, $\\ c_2=-\\dfrac13$ $\\ \\left(f_3=x^2-\\dfrac13\\right)$",
   "sol": [
    "$(f_3,1)=\\int_{-1}^1(x^2+c_2)\\,dx=\\frac23+2c_2=0$ → $c_2=-\\frac13$",
    "$(f_3,x)=\\int_{-1}^1c_1x^2\\,dx=\\frac{2c_1}{3}=0$ → $c_1=0$"
   ]
  },
  {
   "id": "F3-34",
   "lv": 3,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 연습문제 유형 · 새 문제",
   "q": "직교집합 $\\{1,\\cos x,\\cos2x,\\dots\\}$ (구간 $[0,\\pi]$) 로 $f(x)=x^2$ 을 $f(x)=c_0+\\sum_{n=1}^\\infty c_n\\cos nx$ 로 전개할 때 일반화된 푸리에 계수 $c_0$ 과 $c_n$ 을 구하시오.",
   "hint": "$c_n=\\dfrac{(f,\\phi_n)}{\\|\\phi_n\\|^2}$. $\\|1\\|^2=\\pi$, $\\|\\cos nx\\|^2=\\frac\\pi2$.",
   "ans": "$c_0=\\dfrac{\\pi^2}{3}$, $\\ c_n=\\dfrac{4(-1)^n}{n^2}$",
   "sol": [
    "$c_0=\\frac1\\pi\\int_0^\\pi x^2\\,dx=\\frac{\\pi^2}{3}$",
    "$\\int_0^\\pi x^2\\cos nx\\,dx=\\left[\\frac{2x\\cos nx}{n^2}\\right]_0^\\pi=\\frac{2\\pi(-1)^n}{n^2}$ → $c_n=\\frac{2\\pi(-1)^n/n^2}{\\pi/2}=\\frac{4(-1)^n}{n^2}$",
    "(이것이 곧 $x^2$ 의 푸리에 코사인 급수: $c_0=\\frac{a_0}{2}$, $c_n=a_n$)"
   ]
  },
  {
   "id": "F3-35",
   "lv": 3,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 개념 · 새 문제",
   "q": "$\\{\\phi_1,\\phi_2\\}$ 가 구간 $[a,b]$ 에서 정규직교집합일 때 $f=3\\phi_1-4\\phi_2$ 의 노름 $\\|f\\|$ 를 구하시오.",
   "hint": "$\\|f\\|^2=(f,f)$ 를 전개해요. $(\\phi_i,\\phi_j)$ 는 $i=j$ 이면 $1$, 아니면 $0$.",
   "ans": "$\\|f\\|=5$",
   "sol": [
    "$\\|f\\|^2=9(\\phi_1,\\phi_1)-24(\\phi_1,\\phi_2)+16(\\phi_2,\\phi_2)=9+16=25$",
    "$\\|f\\|=5$ (정규직교 전개에서는 $\\|f\\|^2=\\sum c_n^2$, 피타고라스 정리와 같은 꼴)"
   ]
  },
  {
   "id": "F3-36",
   "lv": 3,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}0,&amp;-\\pi\\lt x\\lt 0\\\\x^2,&amp;0\\le x\\lt \\pi\\end{cases}$ 의 푸리에 계수 $a_0,\\ a_n,\\ b_n$ 을 구하시오.",
   "hint": "$\\frac1\\pi\\int_0^\\pi x^2\\cos nx\\,dx$, $\\frac1\\pi\\int_0^\\pi x^2\\sin nx\\,dx$ 를 부분적분 두 번(표 적분)으로 계산해요.",
   "ans": "$a_0=\\dfrac{\\pi^2}{3}$, $\\ a_n=\\dfrac{2(-1)^n}{n^2}$, $\\ b_n=\\dfrac{\\pi(-1)^{n+1}}{n}+\\dfrac{2\\left((-1)^n-1\\right)}{\\pi n^3}$",
   "sol": [
    "$a_0=\\frac1\\pi\\int_0^\\pi x^2\\,dx=\\frac{\\pi^2}{3}$",
    "$a_n=\\frac1\\pi\\left[\\frac{x^2\\sin nx}{n}+\\frac{2x\\cos nx}{n^2}-\\frac{2\\sin nx}{n^3}\\right]_0^\\pi=\\frac{2(-1)^n}{n^2}$",
    "$b_n=\\frac1\\pi\\left[-\\frac{x^2\\cos nx}{n}+\\frac{2x\\sin nx}{n^2}+\\frac{2\\cos nx}{n^3}\\right]_0^\\pi=\\frac{\\pi(-1)^{n+1}}{n}+\\frac{2((-1)^n-1)}{\\pi n^3}$"
   ]
  },
  {
   "id": "F3-37",
   "lv": 3,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 연습문제 유형 (반파 정류) · 새 문제",
   "q": "$f(x)=\\begin{cases}0,&amp;-\\pi\\lt x\\lt 0\\\\\\sin x,&amp;0\\le x\\lt \\pi\\end{cases}$ 의 푸리에 급수를 구하시오.",
   "hint": "$n=1$ 은 따로 계산해요. $\\sin x\\cos nx=\\frac12[\\sin(1+n)x+\\sin(1-n)x]$, $\\sin x\\sin nx=\\frac12[\\cos(1-n)x-\\cos(1+n)x]$.",
   "ans": "$f(x)\\sim\\dfrac1\\pi+\\dfrac12\\sin x-\\dfrac2\\pi\\sum_{k=1}^\\infty\\dfrac{\\cos2kx}{4k^2-1}$",
   "sol": [
    "$a_0=\\frac1\\pi\\int_0^\\pi\\sin x\\,dx=\\frac2\\pi$ → 상수항 $\\frac1\\pi$",
    "$a_1=0$, $\\ n\\ge2$: $a_n=\\frac{1+(-1)^n}{\\pi(1-n^2)}$ → 짝수 $n=2k$ 에서만 $-\\frac{2}{\\pi(4k^2-1)}$",
    "$b_1=\\frac1\\pi\\int_0^\\pi\\sin^2x\\,dx=\\frac12$, $\\ n\\ge2$: $b_n=0$"
   ]
  },
  {
   "id": "F3-38",
   "lv": 3,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\cos\\dfrac x2\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하고, $x=\\pi$ 를 대입해 $\\displaystyle\\sum_{n=1}^\\infty\\frac{1}{4n^2-1}$ 을 구하시오.",
   "hint": "우함수. $\\cos\\frac x2\\cos nx=\\frac12\\left[\\cos\\left(n+\\frac12\\right)x+\\cos\\left(n-\\frac12\\right)x\\right]$, $\\ \\sin\\left(n\\pm\\frac12\\right)\\pi=\\pm(-1)^n$.",
   "ans": "$\\cos\\dfrac x2\\sim\\dfrac2\\pi+\\dfrac4\\pi\\sum_{n=1}^\\infty\\dfrac{(-1)^{n+1}}{4n^2-1}\\cos nx$, $\\ \\sum_{n=1}^\\infty\\dfrac{1}{4n^2-1}=\\dfrac12$",
   "sol": [
    "$a_0=\\frac2\\pi\\int_0^\\pi\\cos\\frac x2\\,dx=\\frac4\\pi$ → 상수항 $\\frac2\\pi$",
    "$a_n=\\frac1\\pi\\left[\\frac{(-1)^n}{n+\\frac12}-\\frac{(-1)^n}{n-\\frac12}\\right]=\\frac{4(-1)^{n+1}}{\\pi(4n^2-1)}$",
    "$x=\\pi$ (주기 확장이 연속): $0=\\frac2\\pi+\\frac4\\pi\\sum\\frac{(-1)^{n+1}(-1)^n}{4n^2-1}=\\frac2\\pi-\\frac4\\pi\\sum\\frac{1}{4n^2-1}$ → 합 $\\frac12$"
   ]
  },
  {
   "id": "F3-39",
   "lv": 3,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 수렴 정리 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f(x)=x\\ (-\\pi\\lt x\\lt \\pi)$ 는 구간 안에서 연속이므로, 그 푸리에 급수는 $x=\\pi$ 에서 $\\pi$ 로 수렴한다.",
   "hint": "급수는 주기 $2\\pi$ 로 확장한 함수를 나타내요. $x=\\pi$ 에서 주기 확장의 좌극한과 우극한을 봐요.",
   "ans": "거짓 (F) — $0$ 으로 수렴해요.",
   "sol": [
    "주기 확장에서 $f(\\pi-)=\\pi$, $f(\\pi+)=f(-\\pi+)=-\\pi$ → $x=\\pi$ 는 불연속점",
    "급수는 평균 $\\frac{\\pi+(-\\pi)}{2}=0$ 으로 수렴 (실제로 $2\\sum\\frac{(-1)^{n+1}}{n}\\sin n\\pi=0$)"
   ]
  },
  {
   "id": "F3-40",
   "lv": 3,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;-1\\lt x\\lt 0\\\\x,&amp;0\\le x\\lt 1\\end{cases}$ 의 푸리에 급수를 구하시오. ($p=1$)",
   "hint": "두 구간으로 나눠 적분해요. $b_n$ 은 두 조각의 $(-1)^n$ 항이 서로 지워져요.",
   "ans": "$f(x)\\sim\\dfrac34+\\sum_{n=1}^\\infty\\left[\\dfrac{(-1)^n-1}{n^2\\pi^2}\\cos n\\pi x-\\dfrac{1}{n\\pi}\\sin n\\pi x\\right]$",
   "sol": [
    "$a_0=\\int_{-1}^01\\,dx+\\int_0^1x\\,dx=\\frac32$ → 상수항 $\\frac34$",
    "$a_n=\\int_{-1}^0\\cos n\\pi x\\,dx+\\int_0^1x\\cos n\\pi x\\,dx=0+\\frac{(-1)^n-1}{n^2\\pi^2}$",
    "$b_n=\\frac{-1+(-1)^n}{n\\pi}+\\frac{(-1)^{n+1}}{n\\pi}=-\\frac{1}{n\\pi}$"
   ]
  },
  {
   "id": "F3-41",
   "lv": 3,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 연습문제 유형 · 새 문제",
   "q": "$f(x)=x\\sin x\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하시오.",
   "hint": "우함수. $x\\sin x\\cos nx=\\frac x2[\\sin(n+1)x-\\sin(n-1)x]$, $\\ \\int_0^\\pi x\\sin mx\\,dx=\\frac{\\pi(-1)^{m+1}}{m}$. $n=1$ 은 따로 계산해요.",
   "ans": "$x\\sin x\\sim1-\\dfrac12\\cos x+2\\sum_{n=2}^\\infty\\dfrac{(-1)^{n+1}}{n^2-1}\\cos nx$",
   "sol": [
    "$a_0=\\frac2\\pi\\int_0^\\pi x\\sin x\\,dx=2$ → 상수항 $1$, $\\ b_n=0$",
    "$a_1=\\frac1\\pi\\int_0^\\pi x\\sin2x\\,dx=-\\frac12$",
    "$n\\ge2$: $a_n=\\frac1\\pi\\left[\\frac{\\pi(-1)^{n}}{n+1}-\\frac{\\pi(-1)^{n}}{n-1}\\right]=\\frac{2(-1)^{n+1}}{n^2-1}$"
   ]
  },
  {
   "id": "F3-42",
   "lv": 3,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 수렴 정리 · 새 문제",
   "q": "$f(x)=x^2\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수가 (a) $x=\\dfrac{3\\pi}2$, (b) $x=5\\pi$ 에서 수렴하는 값을 구하시오.",
   "hint": "급수는 주기 $2\\pi$ 인 확장을 나타내요. 점을 $2\\pi$ 씩 옮겨 $[-\\pi,\\pi]$ 안으로 가져와요. $x^2$ 의 주기 확장은 연속이에요.",
   "ans": "(a) $\\dfrac{\\pi^2}{4}$ $\\quad$ (b) $\\pi^2$",
   "sol": [
    "(a) $\\frac{3\\pi}2-2\\pi=-\\frac\\pi2$ → $\\left(-\\frac\\pi2\\right)^2=\\frac{\\pi^2}{4}$",
    "(b) $5\\pi-4\\pi=\\pi$. 주기 확장에서 $f(\\pi-)=f(-\\pi+)=\\pi^2$ 로 연속 → $\\pi^2$"
   ]
  },
  {
   "id": "F3-43",
   "lv": 3,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=e^x\\ (0\\lt x\\lt 1)$ 을 푸리에 코사인 급수로 전개하시오.",
   "hint": "$\\int e^x\\cos bx\\,dx=\\frac{e^x(\\cos bx+b\\sin bx)}{1+b^2}$ 에 $b=n\\pi$ 를 넣어요.",
   "ans": "$e^x\\sim(e-1)+2\\sum_{n=1}^\\infty\\dfrac{e(-1)^n-1}{1+n^2\\pi^2}\\cos n\\pi x$",
   "sol": [
    "$a_0=2\\int_0^1e^x\\,dx=2(e-1)$ → 상수항 $e-1$",
    "$a_n=2\\left[\\frac{e^x(\\cos n\\pi x+n\\pi\\sin n\\pi x)}{1+n^2\\pi^2}\\right]_0^1=\\frac{2(e(-1)^n-1)}{1+n^2\\pi^2}$"
   ]
  },
  {
   "id": "F3-44",
   "lv": 3,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}x,&amp;0\\lt x\\lt \\frac\\pi2\\\\\\pi-x,&amp;\\frac\\pi2\\le x\\lt \\pi\\end{cases}$ 를 푸리에 사인 급수로 전개하시오.",
   "hint": "두 구간으로 나눠 부분적분해요. 경계항은 서로 지워지고 $\\frac{\\sin(n\\pi/2)}{n^2}$ 꼴만 두 번 남아요.",
   "ans": "$f(x)\\sim\\dfrac4\\pi\\sum_{n=1}^\\infty\\dfrac{\\sin\\frac{n\\pi}{2}}{n^2}\\sin nx=\\dfrac4\\pi\\left(\\sin x-\\dfrac{\\sin3x}{9}+\\dfrac{\\sin5x}{25}-\\cdots\\right)$",
   "sol": [
    "$\\int_0^{\\pi/2}x\\sin nx\\,dx=-\\frac{\\pi}{2n}\\cos\\frac{n\\pi}{2}+\\frac{1}{n^2}\\sin\\frac{n\\pi}2$",
    "$\\int_{\\pi/2}^\\pi(\\pi-x)\\sin nx\\,dx=\\frac{\\pi}{2n}\\cos\\frac{n\\pi}2+\\frac1{n^2}\\sin\\frac{n\\pi}{2}$",
    "$b_n=\\frac2\\pi\\cdot\\frac{2}{n^2}\\sin\\frac{n\\pi}{2}=\\frac{4}{\\pi n^2}\\sin\\frac{n\\pi}2$ (짝수 $n$ 은 $0$)"
   ]
  },
  {
   "id": "F3-45",
   "lv": 3,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\cos x\\ \\left(0\\lt x\\lt \\dfrac\\pi2\\right)$ 를 푸리에 사인 급수로 전개하시오.",
   "hint": "$L=\\frac\\pi2$: $b_n=\\frac4\\pi\\int_0^{\\pi/2}\\cos x\\sin2nx\\,dx$. $\\sin2nx\\cos x=\\frac12[\\sin(2n+1)x+\\sin(2n-1)x]$.",
   "ans": "$\\cos x\\sim\\dfrac8\\pi\\sum_{n=1}^\\infty\\dfrac{n}{4n^2-1}\\sin2nx$",
   "sol": [
    "$b_n=\\frac2\\pi\\left[-\\frac{\\cos(2n+1)x}{2n+1}-\\frac{\\cos(2n-1)x}{2n-1}\\right]_0^{\\pi/2}$",
    "$\\cos\\frac{(2n\\pm1)\\pi}{2}=0$ 이라 위끝은 $0$ → $b_n=\\frac2\\pi\\left(\\frac{1}{2n+1}+\\frac{1}{2n-1}\\right)=\\frac{8n}{\\pi(4n^2-1)}$"
   ]
  },
  {
   "id": "F3-46",
   "lv": 3,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 개념 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f(x)=x\\ (0\\lt x\\lt \\pi)$ 의 코사인 급수와 사인 급수는 $0\\lt x\\lt \\pi$ 에서는 같은 값 $x$ 로 수렴하지만, $x=\\pi$ 에서는 서로 다른 값으로 수렴한다.",
   "hint": "코사인 급수는 우함수 확장 $|x|$, 사인 급수는 기함수 확장 $x$ 의 주기 확장을 나타내요. $x=\\pi$ 에서 각각 연속인지 봐요.",
   "ans": "참 (T) — $x=\\pi$ 에서 코사인 급수는 $\\pi$, 사인 급수는 $0$",
   "sol": [
    "$0\\lt x\\lt \\pi$ 에서는 $f$ 가 연속이라 두 급수 모두 $x$ 로 수렴",
    "우함수 확장 $|x|$ 의 주기 확장은 $x=\\pi$ 에서 연속 → 코사인 급수는 $\\pi$",
    "기함수 확장은 $x=\\pi$ 에서 $\\pi$ 와 $-\\pi$ 로 끊김 → 사인 급수는 평균 $0$ (각 항 $\\sin n\\pi=0$)"
   ]
  },
  {
   "id": "F3-47",
   "lv": 3,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=x^2\\ (0\\lt x\\lt \\pi)$ 을 푸리에 사인 급수로 전개할 때 계수 $b_n$ 을 구하고, $b_1$ 의 값을 쓰시오.",
   "hint": "$b_n=\\frac2\\pi\\int_0^\\pi x^2\\sin nx\\,dx$ 를 부분적분 두 번 해요.",
   "ans": "$b_n=\\dfrac{2\\pi(-1)^{n+1}}{n}+\\dfrac{4\\left((-1)^n-1\\right)}{\\pi n^3}$, $\\ b_1=2\\pi-\\dfrac8\\pi$",
   "sol": [
    "$\\int_0^\\pi x^2\\sin nx\\,dx=\\left[-\\frac{x^2\\cos nx}{n}+\\frac{2x\\sin nx}{n^2}+\\frac{2\\cos nx}{n^3}\\right]_0^\\pi=\\frac{\\pi^2(-1)^{n+1}}{n}+\\frac{2((-1)^n-1)}{n^3}$",
    "$\\frac2\\pi$ 를 곱하면 $b_n=\\frac{2\\pi(-1)^{n+1}}{n}+\\frac{4((-1)^n-1)}{\\pi n^3}$, $\\ n=1$: $2\\pi-\\frac8\\pi$"
   ]
  },
  {
   "id": "F3-48",
   "lv": 3,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "숙제 12.3 #54 유형 · 새 문제",
   "q": "$f(x)=x\\ (0\\lt x\\lt \\pi)$ 의 코사인 급수 계수 $a_n$ 과 사인 급수 계수 $b_n$ 을 구하고, 구간 $-\\pi\\lt x\\lt 0$ 에서 두 급수가 각각 어떤 함수로 수렴하는지 쓰시오.",
   "hint": "코사인 급수는 $f$ 를 우함수로, 사인 급수는 기함수로 확장한 함수를 나타내요. $-\\pi\\lt x\\lt 0$ 에서 확장된 함수의 식을 써 봐요.",
   "ans": "$a_0=\\pi$, $a_n=\\dfrac{2((-1)^n-1)}{\\pi n^2}$, $\\ b_n=\\dfrac{2(-1)^{n+1}}{n}$; $\\ -\\pi\\lt x\\lt 0$ 에서 코사인 급수는 $-x\\ (=|x|)$, 사인 급수는 $x$",
   "sol": [
    "$a_0=\\frac2\\pi\\int_0^\\pi x\\,dx=\\pi$, $\\ a_n=\\frac2\\pi\\int_0^\\pi x\\cos nx\\,dx=\\frac{2((-1)^n-1)}{\\pi n^2}$",
    "$b_n=\\frac2\\pi\\int_0^\\pi x\\sin nx\\,dx=\\frac{2(-1)^{n+1}}{n}$",
    "우함수 확장: $f(-x)=f(x)$ → $-\\pi\\lt x\\lt 0$ 에서 $f(x)=-x$.&emsp;기함수 확장: $f(-x)=-f(x)$ → $-\\pi\\lt x\\lt 0$ 에서 $f(x)=x$",
    "같은 함수 $x$ 라도 $0\\lt x\\lt \\pi$ 밖에서는 두 급수가 서로 다른 함수를 나타내요."
   ]
  },
  {
   "id": "F3-49",
   "lv": 3,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}\\sin x,&amp;0\\le x\\le\\pi\\\\0,&amp;x\\lt 0\\ \\text{또는}\\ x>\\pi\\end{cases}$ 의 푸리에 적분 표현을 구하시오.",
   "hint": "$A(\\alpha)=\\int_0^\\pi\\sin x\\cos\\alpha x\\,dx$, $B(\\alpha)=\\int_0^\\pi\\sin x\\sin\\alpha x\\,dx$ 를 곱을 합으로 바꾸는 공식으로 계산하고, 마지막에 $\\cos\\alpha\\pi\\cos\\alpha x+\\sin\\alpha\\pi\\sin\\alpha x=\\cos\\alpha(\\pi-x)$ 로 묶어요.",
   "ans": "$f(x)=\\dfrac1\\pi\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha x+\\cos\\alpha(\\pi-x)}{1-\\alpha^2}\\,d\\alpha$",
   "sol": [
    "$A(\\alpha)=\\frac12\\int_0^\\pi[\\sin(1+\\alpha)x+\\sin(1-\\alpha)x]\\,dx=\\frac{1+\\cos\\alpha\\pi}{1-\\alpha^2}$",
    "$B(\\alpha)=\\frac12\\int_0^\\pi[\\cos(1-\\alpha)x-\\cos(1+\\alpha)x]\\,dx=\\frac{\\sin\\alpha\\pi}{1-\\alpha^2}$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty\\frac{(1+\\cos\\alpha\\pi)\\cos\\alpha x+\\sin\\alpha\\pi\\sin\\alpha x}{1-\\alpha^2}\\,d\\alpha=\\frac1\\pi\\int_0^\\infty\\frac{\\cos\\alpha x+\\cos\\alpha(\\pi-x)}{1-\\alpha^2}\\,d\\alpha$"
   ]
  },
  {
   "id": "F3-50",
   "lv": 3,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=e^{-x}\\cos x\\ (x>0)$ 의 푸리에 코사인 적분 표현을 구하시오.",
   "hint": "$\\cos x\\cos\\alpha x=\\frac12[\\cos(1-\\alpha)x+\\cos(1+\\alpha)x]$, $\\ \\int_0^\\infty e^{-x}\\cos bx\\,dx=\\frac{1}{1+b^2}$. 통분할 때 $(\\alpha^2+2)^2-4\\alpha^2=\\alpha^4+4$.",
   "ans": "$e^{-x}\\cos x=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\alpha^2+2}{\\alpha^4+4}\\cos\\alpha x\\,d\\alpha$",
   "sol": [
    "$A(\\alpha)=\\frac12\\left[\\frac{1}{1+(1-\\alpha)^2}+\\frac{1}{1+(1+\\alpha)^2}\\right]$",
    "$=\\frac12\\cdot\\frac{(\\alpha^2+2\\alpha+2)+(\\alpha^2-2\\alpha+2)}{(\\alpha^2-2\\alpha+2)(\\alpha^2+2\\alpha+2)}=\\frac{\\alpha^2+2}{\\alpha^4+4}$",
    "$f(x)=\\frac2\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha$"
   ]
  },
  {
   "id": "F3-51",
   "lv": 3,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=e^{-x}\\sin x\\ (x>0)$ 의 푸리에 사인 적분 표현을 구하시오.",
   "hint": "$\\sin x\\sin\\alpha x=\\frac12[\\cos(1-\\alpha)x-\\cos(1+\\alpha)x]$ 로 바꾼 뒤 $\\int_0^\\infty e^{-x}\\cos bx\\,dx=\\frac{1}{1+b^2}$.",
   "ans": "$e^{-x}\\sin x=\\dfrac4\\pi\\displaystyle\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{\\alpha^4+4}\\,d\\alpha$",
   "sol": [
    "$B(\\alpha)=\\frac12\\left[\\frac{1}{1+(1-\\alpha)^2}-\\frac{1}{1+(1+\\alpha)^2}\\right]=\\frac12\\cdot\\frac{4\\alpha}{\\alpha^4+4}=\\frac{2\\alpha}{\\alpha^4+4}$",
    "$f(x)=\\frac2\\pi\\int_0^\\infty B(\\alpha)\\sin\\alpha x\\,d\\alpha=\\frac4\\pi\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{\\alpha^4+4}\\,d\\alpha$"
   ]
  },
  {
   "id": "F3-52",
   "lv": 3,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "삼각형 함수 $f(x)=1-|x|\\ (|x|\\lt 1)$, $0\\ (|x|>1)$ 의 푸리에 적분 표현에서 얻은 $\\displaystyle\\int_0^\\infty\\frac{1-\\cos\\alpha}{\\alpha^2}\\,d\\alpha=\\frac\\pi2$ 를 이용해 $\\displaystyle\\int_0^\\infty\\frac{\\sin^2t}{t^2}\\,dt$ 를 구하시오.",
   "hint": "$1-\\cos\\alpha=2\\sin^2\\frac\\alpha2$ 로 바꾸고 $\\alpha=2t$ 로 치환해요.",
   "ans": "$\\dfrac\\pi2$",
   "sol": [
    "$\\alpha=2t$, $d\\alpha=2\\,dt$: $\\frac{1-\\cos2t}{4t^2}\\cdot2\\,dt=\\frac{2\\sin^2t}{4t^2}\\cdot2\\,dt=\\frac{\\sin^2t}{t^2}\\,dt$",
    "$\\int_0^\\infty\\frac{\\sin^2t}{t^2}\\,dt=\\int_0^\\infty\\frac{1-\\cos\\alpha}{\\alpha^2}\\,d\\alpha=\\frac\\pi2$"
   ]
  },
  {
   "id": "F3-53",
   "lv": 3,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 수렴 정리 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f(x)=\\begin{cases}0,&amp;x\\lt 0\\\\e^{-x},&amp;x\\ge0\\end{cases}$ 의 푸리에 적분 $\\dfrac1\\pi\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha x+\\alpha\\sin\\alpha x}{1+\\alpha^2}\\,d\\alpha$ 는 $x=0$ 에서 $f(0)=1$ 로 수렴한다.",
   "hint": "$x=0$ 은 불연속점이에요. 직접 $x=0$ 을 넣어 $\\frac1\\pi\\int_0^\\infty\\frac{d\\alpha}{1+\\alpha^2}$ 를 계산해 봐도 돼요.",
   "ans": "거짓 (F) — $\\dfrac12$ 로 수렴해요.",
   "sol": [
    "불연속점에서는 $\\frac{f(0+)+f(0-)}{2}=\\frac{1+0}{2}=\\frac12$ 로 수렴",
    "직접 계산: $\\frac1\\pi\\int_0^\\infty\\frac{d\\alpha}{1+\\alpha^2}=\\frac1\\pi\\cdot\\frac\\pi2=\\frac12$"
   ]
  },
  {
   "id": "F3-54",
   "lv": 3,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}x,&amp;|x|\\lt 1\\\\0,&amp;|x|>1\\end{cases}$ 의 푸리에 적분 표현을 구하고, $x=1$ 에서의 수렴값을 이용해 $\\displaystyle\\int_0^\\infty\\frac{(\\sin\\alpha-\\alpha\\cos\\alpha)\\sin\\alpha}{\\alpha^2}\\,d\\alpha$ 를 구하시오.",
   "hint": "기함수라 $A(\\alpha)=0$, $B(\\alpha)=2\\int_0^1x\\sin\\alpha x\\,dx$. $x=1$ 은 불연속점이라 $\\frac{1+0}{2}$ 로 수렴해요.",
   "ans": "$f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\sin\\alpha-\\alpha\\cos\\alpha}{\\alpha^2}\\sin\\alpha x\\,d\\alpha$, 적분값 $\\dfrac\\pi4$",
   "sol": [
    "$B(\\alpha)=2\\int_0^1x\\sin\\alpha x\\,dx=\\frac{2(\\sin\\alpha-\\alpha\\cos\\alpha)}{\\alpha^2}$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty B(\\alpha)\\sin\\alpha x\\,d\\alpha$",
    "$x=1$: $\\frac12=\\frac2\\pi\\int_0^\\infty\\frac{(\\sin\\alpha-\\alpha\\cos\\alpha)\\sin\\alpha}{\\alpha^2}\\,d\\alpha$ → $\\frac\\pi4$"
   ]
  },
  {
   "id": "F3-55",
   "lv": 3,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\dfrac{1}{1+x^2}$ 에 대하여 $A(\\alpha)=\\displaystyle\\int_{-\\infty}^\\infty\\frac{\\cos\\alpha x}{1+x^2}\\,dx=\\pi e^{-\\alpha}\\ (\\alpha>0)$ 임이 알려져 있다. 이를 이용해 $f$ 의 푸리에 적분 표현을 쓰고, 그 적분을 직접 계산해 $f(x)$ 가 다시 나옴을 확인하시오.",
   "hint": "우함수라 $B=0$, $f(x)=\\frac1\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha$. $\\int_0^\\infty e^{-\\alpha}\\cos\\alpha x\\,d\\alpha=\\frac{1}{1+x^2}$.",
   "ans": "$\\dfrac{1}{1+x^2}=\\displaystyle\\int_0^\\infty e^{-\\alpha}\\cos\\alpha x\\,d\\alpha$",
   "sol": [
    "$f(x)=\\frac1\\pi\\int_0^\\infty\\pi e^{-\\alpha}\\cos\\alpha x\\,d\\alpha=\\int_0^\\infty e^{-\\alpha}\\cos\\alpha x\\,d\\alpha$",
    "$\\int_0^\\infty e^{-\\alpha}\\cos\\alpha x\\,d\\alpha=\\frac{a}{a^2+x^2}\\Big|_{a=1}=\\frac{1}{1+x^2}$ — 처음의 $f(x)$ 와 같아요.",
    "$e^{-|x|}\\leftrightarrow\\frac{1}{1+\\alpha^2}$ 쌍에서 $x$ 와 $\\alpha$ 의 역할을 바꾼 것이에요."
   ]
  },
  {
   "id": "F3-56",
   "lv": 3,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;1\\lt |x|\\lt 2\\\\0,&amp;\\text{그 밖}\\end{cases}$ 의 푸리에 적분 표현을 구하고, 이를 이용해 $\\displaystyle\\int_0^\\infty\\frac{(\\sin2\\alpha-\\sin\\alpha)\\cos\\frac{3\\alpha}{2}}{\\alpha}\\,d\\alpha$ 를 구하시오.",
   "hint": "우함수: $A(\\alpha)=2\\int_1^2\\cos\\alpha x\\,dx$. $x=\\frac32$ 는 $f=1$ 인 연속점이에요.",
   "ans": "$f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\sin2\\alpha-\\sin\\alpha}{\\alpha}\\cos\\alpha x\\,d\\alpha$, 적분값 $\\dfrac\\pi2$",
   "sol": [
    "$A(\\alpha)=2\\left[\\frac{\\sin\\alpha x}{\\alpha}\\right]_1^2=\\frac{2(\\sin2\\alpha-\\sin\\alpha)}{\\alpha}$, $B=0$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha$",
    "$x=\\frac32$: $1=\\frac2\\pi\\int_0^\\infty\\frac{(\\sin2\\alpha-\\sin\\alpha)\\cos\\frac{3\\alpha}2}{\\alpha}\\,d\\alpha$ → $\\frac\\pi2$"
   ]
  },
  {
   "id": "F3-57",
   "lv": 3,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 연산 성질 · 새 문제",
   "q": "$f(x)\\to0\\ (x\\to\\infty)$ 일 때 $\\mathcal F_c\\{f'(x)\\}=\\alpha\\,\\mathcal F_s\\{f(x)\\}-f(0)$ 임을 부분적분으로 보이고, $f(x)=e^{-2x}$ 로 양변을 각각 계산해 확인하시오.",
   "hint": "$\\int_0^\\infty f'(x)\\cos\\alpha x\\,dx$ 에서 $u=\\cos\\alpha x$, $dv=f'(x)\\,dx$.",
   "ans": "$\\mathcal F_c\\{f'\\}=\\big[f(x)\\cos\\alpha x\\big]_0^\\infty+\\alpha\\displaystyle\\int_0^\\infty f(x)\\sin\\alpha x\\,dx=\\alpha\\mathcal F_s\\{f\\}-f(0)$; $\\ f=e^{-2x}$ 일 때 양변 모두 $-\\dfrac{4}{4+\\alpha^2}$",
   "sol": [
    "부분적분: $\\int_0^\\infty f'\\cos\\alpha x\\,dx=\\big[f\\cos\\alpha x\\big]_0^\\infty+\\alpha\\int_0^\\infty f\\sin\\alpha x\\,dx=-f(0)+\\alpha\\mathcal F_s\\{f\\}$",
    "좌변: $\\mathcal F_c\\{-2e^{-2x}\\}=-2\\cdot\\frac{2}{4+\\alpha^2}=-\\frac{4}{4+\\alpha^2}$",
    "우변: $\\alpha\\cdot\\frac{\\alpha}{4+\\alpha^2}-1=\\frac{\\alpha^2-4-\\alpha^2}{4+\\alpha^2}=-\\frac{4}{4+\\alpha^2}$ — 좌변과 같아요."
   ]
  },
  {
   "id": "F3-58",
   "lv": 3,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "수업 15.4 연산 성질 · 새 문제",
   "q": "$f(x)\\to0\\ (x\\to\\infty)$ 일 때 $\\mathcal F_s\\{f'(x)\\}=-\\alpha\\,\\mathcal F_c\\{f(x)\\}$ 임을 부분적분으로 보이고, $f(x)=e^{-3x}$ 로 양변을 각각 계산해 확인하시오.",
   "hint": "$\\int_0^\\infty f'(x)\\sin\\alpha x\\,dx$ 에서 $u=\\sin\\alpha x$, $dv=f'(x)\\,dx$. 경계항은 $x=0$ 에서 $\\sin0=0$ 이라 사라져요.",
   "ans": "$\\mathcal F_s\\{f'\\}=\\big[f(x)\\sin\\alpha x\\big]_0^\\infty-\\alpha\\displaystyle\\int_0^\\infty f(x)\\cos\\alpha x\\,dx=-\\alpha\\mathcal F_c\\{f\\}$; $\\ f=e^{-3x}$ 일 때 양변 모두 $-\\dfrac{3\\alpha}{9+\\alpha^2}$",
   "sol": [
    "부분적분: $\\int_0^\\infty f'\\sin\\alpha x\\,dx=\\big[f\\sin\\alpha x\\big]_0^\\infty-\\alpha\\int_0^\\infty f\\cos\\alpha x\\,dx=0-\\alpha\\mathcal F_c\\{f\\}$",
    "좌변: $\\mathcal F_s\\{-3e^{-3x}\\}=-3\\cdot\\frac{\\alpha}{9+\\alpha^2}$",
    "우변: $-\\alpha\\cdot\\frac{3}{9+\\alpha^2}=-\\frac{3\\alpha}{9+\\alpha^2}$ — 좌변과 같아요. (코사인 쪽은 $\\mathcal F_c\\{f'\\}=\\alpha\\mathcal F_s\\{f\\}-f(0)$ 로 $f(0)$ 이 남아요.)"
   ]
  },
  {
   "id": "F3-59",
   "lv": 3,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 연습문제 유형 · 새 문제",
   "q": "$f(x)=xe^{-x}\\ (x>0)$ 의 푸리에 코사인 변환을 구하고, 코사인 역변환 식에 $x=0$ 을 대입해 $\\displaystyle\\int_0^\\infty\\frac{1-\\alpha^2}{(1+\\alpha^2)^2}\\,d\\alpha$ 의 값을 구하시오.",
   "hint": "$\\int_0^\\infty xe^{-(1-i\\alpha)x}dx=\\frac{1}{(1-i\\alpha)^2}$ 의 실수부. 역변환: $f(x)=\\frac2\\pi\\int_0^\\infty F(\\alpha)\\cos\\alpha x\\,d\\alpha$, $f(0)=0$.",
   "ans": "$\\mathcal F_c\\{xe^{-x}\\}=\\dfrac{1-\\alpha^2}{(1+\\alpha^2)^2}$, 적분값 $0$",
   "sol": [
    "$\\frac{1}{(1-i\\alpha)^2}=\\frac{(1+i\\alpha)^2}{(1+\\alpha^2)^2}$ 의 실수부: $\\frac{1-\\alpha^2}{(1+\\alpha^2)^2}$",
    "우함수 확장 $|x|e^{-|x|}$ 는 $x=0$ 에서 연속 → $0=f(0)=\\frac2\\pi\\int_0^\\infty\\frac{1-\\alpha^2}{(1+\\alpha^2)^2}\\,d\\alpha$",
    "적분값은 $0$ (직접: $\\left[\\frac{\\alpha}{1+\\alpha^2}\\right]_0^\\infty=0$)"
   ]
  },
  {
   "id": "F3-60",
   "lv": 3,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 연습문제 유형 · 새 문제",
   "q": "$F(\\alpha)=e^{-|\\alpha|}$ 의 푸리에 역변환 $f(x)=\\dfrac{1}{2\\pi}\\displaystyle\\int_{-\\infty}^\\infty F(\\alpha)e^{-i\\alpha x}\\,d\\alpha$ 를 구하시오.",
   "hint": "$F$ 가 우함수라 $e^{-i\\alpha x}$ 의 사인 부분은 사라져요: $\\frac{1}{2\\pi}\\cdot2\\int_0^\\infty e^{-\\alpha}\\cos\\alpha x\\,d\\alpha$.",
   "ans": "$f(x)=\\dfrac{1}{\\pi(1+x^2)}$",
   "sol": [
    "$f(x)=\\frac{1}{2\\pi}\\cdot2\\int_0^\\infty e^{-\\alpha}\\cos\\alpha x\\,d\\alpha$",
    "$\\int_0^\\infty e^{-\\alpha}\\cos\\alpha x\\,d\\alpha=\\frac{1}{1+x^2}$ → $f(x)=\\frac{1}{\\pi(1+x^2)}$"
   ]
  },
  {
   "id": "F3-61",
   "lv": 3,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 연습문제 유형 · 새 문제",
   "q": "$\\mathcal F_s\\{e^{-x}\\}=\\dfrac{\\alpha}{1+\\alpha^2}$ 과 사인 역변환 식을 이용해 $\\mathcal F_s\\left\\{\\dfrac{x}{1+x^2}\\right\\}$ 를 구하시오. ($\\alpha>0$)",
   "hint": "역변환 $e^{-x}=\\frac2\\pi\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{1+\\alpha^2}\\,d\\alpha$ 에서 문자 $x$ 와 $\\alpha$ 를 서로 바꿔 읽어요.",
   "ans": "$\\mathcal F_s\\left\\{\\dfrac{x}{1+x^2}\\right\\}=\\dfrac\\pi2e^{-\\alpha}$",
   "sol": [
    "역변환: $\\frac2\\pi\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{1+\\alpha^2}\\,d\\alpha=e^{-x}\\ (x>0)$",
    "$x\\leftrightarrow\\alpha$ 를 바꾸면 $\\int_0^\\infty\\frac{x\\sin\\alpha x}{1+x^2}\\,dx=\\frac\\pi2e^{-\\alpha}$",
    "좌변이 곧 $\\mathcal F_s\\left\\{\\frac{x}{1+x^2}\\right\\}$ 이에요."
   ]
  },
  {
   "id": "F3-62",
   "lv": 3,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "수업 15.4 정의 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>교재 정의 $\\mathcal F\\{f\\}=\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}dx$ 에서, 실함수 $f$ 가 우함수이면 $\\mathcal F\\{f\\}=2\\mathcal F_c\\{f\\}$ 로 실수값이고, 기함수이면 $\\mathcal F\\{f\\}=2i\\,\\mathcal F_s\\{f\\}$ 로 순허수값이다.",
   "hint": "$e^{i\\alpha x}=\\cos\\alpha x+i\\sin\\alpha x$ 로 나눠요. (우함수)×(기함수) 를 대칭 구간에서 적분하면 $0$ 이에요.",
   "ans": "참 (T)",
   "sol": [
    "$\\mathcal F\\{f\\}=\\int_{-\\infty}^\\infty f\\cos\\alpha x\\,dx+i\\int_{-\\infty}^\\infty f\\sin\\alpha x\\,dx$",
    "우함수: 둘째 적분이 $0$, 첫째는 $2\\int_0^\\infty f\\cos\\alpha x\\,dx=2\\mathcal F_c\\{f\\}$ (실수)",
    "기함수: 첫째 적분이 $0$, 둘째는 $2i\\int_0^\\infty f\\sin\\alpha x\\,dx=2i\\mathcal F_s\\{f\\}$ (순허수). 예: $\\mathcal F\\{e^{-|x|}\\}=\\frac{2}{1+\\alpha^2}$, $\\ \\mathcal F\\{xe^{-|x|}\\}=\\frac{4i\\alpha}{(1+\\alpha^2)^2}$"
   ]
  },
  {
   "id": "F3-63",
   "lv": 3,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 연습문제 유형 · 새 문제",
   "q": "교재 정의 $\\mathcal F\\{f\\}=\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}dx$ 로 $f(x)=\\begin{cases}\\sin x,&amp;|x|\\lt \\pi\\\\0,&amp;|x|>\\pi\\end{cases}$ 의 푸리에 변환을 구하시오.",
   "hint": "기함수라 $\\cos\\alpha x$ 부분은 $0$. $\\mathcal F\\{f\\}=2i\\int_0^\\pi\\sin x\\sin\\alpha x\\,dx$, 곱을 합으로 바꿔 적분해요.",
   "ans": "$\\mathcal F\\{f\\}=\\dfrac{2i\\sin\\alpha\\pi}{1-\\alpha^2}$",
   "sol": [
    "$\\mathcal F\\{f\\}=i\\int_{-\\pi}^{\\pi}\\sin x\\sin\\alpha x\\,dx=2i\\int_0^\\pi\\sin x\\sin\\alpha x\\,dx$",
    "$\\int_0^\\pi\\sin x\\sin\\alpha x\\,dx=\\frac12\\left[\\frac{\\sin(1-\\alpha)\\pi}{1-\\alpha}-\\frac{\\sin(1+\\alpha)\\pi}{1+\\alpha}\\right]=\\frac{\\sin\\alpha\\pi}{1-\\alpha^2}$",
    "$\\mathcal F\\{f\\}=\\frac{2i\\sin\\alpha\\pi}{1-\\alpha^2}$ ($\\alpha=\\pm1$ 에서는 극한값 $\\pm\\pi i$)"
   ]
  },
  {
   "id": "F3-64",
   "lv": 3,
   "ch": 17,
   "sec": "17.1",
   "type": "17-roots",
   "src": "Zill 17.1 연습문제 유형 · 새 문제",
   "q": "방정식 $z^2=\\bar z$ 를 만족하는 복소수 $z$ 를 모두 구하시오.",
   "hint": "양변의 크기를 비교하면 $|z|^2=|z|$ → $|z|=0$ 또는 $1$. $|z|=1$ 이면 $\\bar z=\\frac1z$ 이에요.",
   "ans": "$z=0,\\ \\ 1,\\ \\ -\\dfrac12\\pm\\dfrac{\\sqrt3}{2}i$",
   "sol": [
    "$|z|^2=|\\bar z|=|z|$ → $|z|=0$ 또는 $|z|=1$",
    "$|z|=1$ 이면 $\\bar z=\\frac1z$ → $z^2=\\frac1z$ → $z^3=1$ → $z=1,\\ -\\frac12\\pm\\frac{\\sqrt3}2i$",
    "$z=0$ 도 해이므로 모두 네 개"
   ]
  },
  {
   "id": "F3-65",
   "lv": 3,
   "ch": 17,
   "sec": "17.1",
   "type": "17-roots",
   "src": "Zill 17.1 연습문제 유형 · 새 문제",
   "q": "$|z_1+z_2|^2+|z_1-z_2|^2=2\\left(|z_1|^2+|z_2|^2\\right)$ 임을 $|z|^2=z\\bar z$ 를 이용해 보이고, $z_1=3+i$, $z_2=1-2i$ 로 확인하시오.",
   "hint": "$|z_1\\pm z_2|^2=(z_1\\pm z_2)(\\bar z_1\\pm\\bar z_2)$ 를 전개하면 교차항이 서로 지워져요.",
   "ans": "양변 모두 $2(|z_1|^2+|z_2|^2)$; 예: $|4-i|^2+|2+3i|^2=17+13=30=2(10+5)$",
   "sol": [
    "$|z_1+z_2|^2=|z_1|^2+z_1\\bar z_2+\\bar z_1z_2+|z_2|^2$",
    "$|z_1-z_2|^2=|z_1|^2-z_1\\bar z_2-\\bar z_1z_2+|z_2|^2$",
    "더하면 교차항이 지워져 $2|z_1|^2+2|z_2|^2$ (평행사변형 법칙). 예: $17+13=30=2(10+5)$"
   ]
  },
  {
   "id": "F3-66",
   "lv": 3,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 연습문제 유형 · 새 문제",
   "q": "방정식 $z^4+4=0$ 의 근을 모두 직교형식으로 구하고, 이를 이용해 $z^4+4$ 를 실수 계수 이차식 두 개의 곱으로 인수분해하시오.",
   "hint": "$-4=4(\\cos\\pi+i\\sin\\pi)$, 크기 $4^{1/4}=\\sqrt2$. 켤레근끼리 묶으면 실수 계수 이차식이 돼요.",
   "ans": "$z=1\\pm i,\\ -1\\pm i$; $\\ z^4+4=(z^2-2z+2)(z^2+2z+2)$",
   "sol": [
    "$w_k=\\sqrt2\\left[\\cos\\frac{\\pi+2k\\pi}{4}+i\\sin\\frac{\\pi+2k\\pi}{4}\\right]$ → $1+i,\\ -1+i,\\ -1-i,\\ 1-i$",
    "$(z-(1+i))(z-(1-i))=z^2-2z+2$, $\\ (z-(-1+i))(z-(-1-i))=z^2+2z+2$",
    "$z^4+4=(z^2-2z+2)(z^2+2z+2)$"
   ]
  },
  {
   "id": "F3-67",
   "lv": 3,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 연습문제 유형 · 새 문제",
   "q": "$\\dfrac{(1+i)^{20}}{(1-i)^{10}}$ 을 극형식을 이용해 계산하시오.",
   "hint": "$1+i=\\sqrt2e^{i\\pi/4}$, $1-i=\\sqrt2e^{-i\\pi/4}$. 크기와 편각을 따로 계산해요.",
   "ans": "$-32i$",
   "sol": [
    "$(1+i)^{20}=(\\sqrt2)^{20}e^{5\\pi i}=-1024$",
    "$(1-i)^{10}=(\\sqrt2)^{10}e^{-5\\pi i/2}=32\\cdot(-i)=-32i$",
    "$\\frac{-1024}{-32i}=\\frac{32}{i}=-32i$"
   ]
  },
  {
   "id": "F3-68",
   "lv": 3,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 연습문제 유형 · 새 문제",
   "q": "드 무아브르 정리 $(\\cos\\theta+i\\sin\\theta)^3=\\cos3\\theta+i\\sin3\\theta$ 의 좌변을 전개해 $\\cos3\\theta$ 를 $\\cos\\theta$ 만의 식으로, $\\sin3\\theta$ 를 $\\sin\\theta$ 만의 식으로 나타내시오.",
   "hint": "$(c+is)^3=c^3+3ic^2s-3cs^2-is^3$ 의 실수부·허수부를 비교하고 $s^2=1-c^2$ 을 써요.",
   "ans": "$\\cos3\\theta=4\\cos^3\\theta-3\\cos\\theta$, $\\ \\sin3\\theta=3\\sin\\theta-4\\sin^3\\theta$",
   "sol": [
    "실수부: $\\cos3\\theta=\\cos^3\\theta-3\\cos\\theta\\sin^2\\theta=\\cos^3\\theta-3\\cos\\theta(1-\\cos^2\\theta)=4\\cos^3\\theta-3\\cos\\theta$",
    "허수부: $\\sin3\\theta=3\\cos^2\\theta\\sin\\theta-\\sin^3\\theta=3(1-\\sin^2\\theta)\\sin\\theta-\\sin^3\\theta=3\\sin\\theta-4\\sin^3\\theta$"
   ]
  },
  {
   "id": "F3-69",
   "lv": 3,
   "ch": 17,
   "sec": "17.3",
   "type": "17-roots",
   "src": "Zill 17.3 개념 · 새 문제",
   "q": "다음 집합이 영역(domain, 열린 연결집합)인지 각각 판별하시오.<br>(a) $|z-1|>1$&emsp;(b) $\\operatorname{Re}z\\ne0$&emsp;(c) $1\\le|z|\\lt 2$",
   "hint": "영역은 ① 열린집합(경계점을 하나도 포함하지 않음)이고 ② 연결(집합 안의 두 점을 집합 안의 꺾은선으로 이을 수 있음)이어야 해요.",
   "ans": "(a) 영역 $\\quad$ (b) 영역 아님 (연결이 아님) $\\quad$ (c) 영역 아님 (열린집합이 아님)",
   "sol": [
    "(a) 원판 $|z-1|\\le1$ 의 바깥: 열려 있고 한 덩어리 → 영역",
    "(b) 허수축을 뺀 두 반평면: 열려 있지만 왼쪽과 오른쪽을 집합 안에서 이을 수 없어요 → 영역 아님",
    "(c) 경계 $|z|=1$ 을 포함 → 열린집합이 아님 → 영역 아님"
   ]
  },
  {
   "id": "F3-70",
   "lv": 3,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 연습문제 유형 · 새 문제",
   "q": "$f(z)=z\\operatorname{Re}(z)$ 가 미분가능한 점을 모두 구하고, 그 점에서 $f'$ 의 값을 구하시오.",
   "hint": "$f=x(x+iy)=x^2+ixy$ 로 쓰고 C-R 방정식 두 개를 모두 만족하는 점을 찾아요.",
   "ans": "$z=0$ 에서만 미분가능, $f'(0)=0$ (해석적인 점은 없음)",
   "sol": [
    "$u=x^2$, $v=xy$ → $u_x=2x$, $v_y=x$ → $x=0$",
    "$u_y=0$, $-v_x=-y$ → $y=0$",
    "원점에서만 C-R 성립(편도함수 연속) → $f'(0)=u_x+iv_x=0$"
   ]
  },
  {
   "id": "F3-71",
   "lv": 3,
   "ch": 17,
   "sec": "17.4",
   "type": "17-cr",
   "src": "Zill 17.4 예제 (사상) 유형 · 숫자 바꾼 문제",
   "q": "사상 $w=z^2$ 에 의해 $z$ 평면의 직선 $\\operatorname{Re}z=2$ 가 $w$ 평면($w=u+iv$)에서 어떤 곡선으로 옮겨지는지 구하시오.",
   "hint": "$z=2+iy$ 를 넣어 $u,\\ v$ 를 $y$ 로 나타낸 뒤 $y$ 를 소거해요.",
   "ans": "포물선 $u=4-\\dfrac{v^2}{16}$",
   "sol": [
    "$w=(2+iy)^2=4-y^2+4iy$ → $u=4-y^2$, $v=4y$",
    "$y=\\frac v4$ 를 넣으면 $u=4-\\frac{v^2}{16}$: 꼭짓점 $(4,0)$, 왼쪽으로 열린 포물선"
   ]
  },
  {
   "id": "F3-72",
   "lv": 3,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 연습문제 유형 · 새 문제",
   "q": "$f(z)=(x^3+3xy^2-3x)+i(y^3+3x^2y-3y)$ 가 미분가능한 점의 집합을 구하고, 해석적인 점이 있는지 말하시오.",
   "hint": "$u_x=v_y$ 는 항상 성립해요. $u_y=-v_x$ 가 주는 조건을 봐요.",
   "ans": "좌표축 위($x=0$ 또는 $y=0$)에서만 미분가능, 해석적인 점은 없음",
   "sol": [
    "$u_x=3x^2+3y^2-3=v_y$ → 항상 성립",
    "$u_y=6xy$, $v_x=6xy$ → $u_y=-v_x$ 이려면 $12xy=0$, 곧 $x=0$ 또는 $y=0$",
    "두 축 위에서만 미분가능. 축 위의 어떤 점도 그 근방 전체에서 미분가능하지는 않으므로 해석적인 점은 없어요."
   ]
  },
  {
   "id": "F3-73",
   "lv": 3,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5·17.7 연습문제 유형 · 새 문제",
   "q": "$\\cos z=\\cos x\\cosh y-i\\sin x\\sinh y$ 가 모든 점에서 코시-리만 방정식을 만족함을 보이고, $f'(z)=u_x+iv_x$ 로부터 $\\dfrac{d}{dz}\\cos z=-\\sin z$ 임을 확인하시오.",
   "hint": "$\\sin z=\\sin x\\cosh y+i\\cos x\\sinh y$ 와 비교해요. $(\\cosh y)'=\\sinh y$, $(\\sinh y)'=\\cosh y$.",
   "ans": "$u_x=v_y=-\\sin x\\cosh y$, $\\ u_y=-v_x=\\cos x\\sinh y$; $\\ f'(z)=-\\sin x\\cosh y-i\\cos x\\sinh y=-\\sin z$",
   "sol": [
    "$u=\\cos x\\cosh y$, $v=-\\sin x\\sinh y$",
    "$u_x=-\\sin x\\cosh y=v_y$, $\\ u_y=\\cos x\\sinh y=-v_x$ → 전해석함수",
    "$f'(z)=u_x+iv_x=-(\\sin x\\cosh y+i\\cos x\\sinh y)=-\\sin z$"
   ]
  },
  {
   "id": "F3-74",
   "lv": 3,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 개념 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$u(x,y)$ 와 $v(x,y)$ 가 모두 조화함수이면 $f=u+iv$ 는 해석함수이다.",
   "hint": "역은 참이에요(해석함수의 실수부·허수부는 조화함수). $u=x$, $v=-y$ 를 넣어 봐요.",
   "ans": "거짓 (F)",
   "sol": [
    "반례: $u=x$, $v=-y$ 는 둘 다 조화함수지만 $f=x-iy=\\bar z$ 는 어디서도 미분가능하지 않아요 ($u_x=1\\ne v_y=-1$).",
    "$v$ 가 $u$ 의 <b>조화켤레</b>(C-R 방정식을 만족)여야 $u+iv$ 가 해석적이에요."
   ]
  },
  {
   "id": "F3-75",
   "lv": 3,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 연습문제 유형 · 새 문제",
   "q": "$u(x,y)=\\dfrac{y}{x^2+y^2}$ 가 원점을 뺀 영역에서 조화함수임을 보이고, $u$ 를 실수부로 하는 해석함수 $f(z)$ 와 조화켤레함수 $v$ 를 구하시오.",
   "hint": "$\\frac1z=\\frac{x-iy}{x^2+y^2}$ 예요. 여기에 어떤 상수를 곱하면 실수부가 $\\frac{y}{x^2+y^2}$ 가 될까요?",
   "ans": "$f(z)=\\dfrac iz$, $\\ v=\\dfrac{x}{x^2+y^2}$ (상수 차이 제외)",
   "sol": [
    "$\\frac iz=\\frac{i(x-iy)}{x^2+y^2}=\\frac{y}{x^2+y^2}+i\\frac{x}{x^2+y^2}$",
    "$\\frac iz$ 는 $z\\ne0$ 에서 해석적 → 실수부 $u$ 는 조화함수, 허수부 $v=\\frac{x}{x^2+y^2}$ 가 조화켤레",
    "(직접 확인: $u_{xx}=\\frac{2y(3x^2-y^2)}{(x^2+y^2)^3}=-u_{yy}$)"
   ]
  },
  {
   "id": "F3-76",
   "lv": 3,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 연습문제 유형 · 새 문제",
   "q": "$u(x,y)=\\cos x\\cosh y$ 가 조화함수임을 보이고, $v(0,0)=0$ 인 조화켤레함수 $v$ 와 $f=u+iv$ 를 $z$ 의 식으로 구하시오.",
   "hint": "$v_y=u_x=-\\sin x\\cosh y$ 를 $y$ 로 적분하고 $v_x=-u_y$ 로 확인해요.",
   "ans": "$v=-\\sin x\\sinh y$, $\\ f(z)=\\cos z$",
   "sol": [
    "$u_{xx}=-\\cos x\\cosh y$, $u_{yy}=\\cos x\\cosh y$ → 합 $0$",
    "$v=\\int(-\\sin x\\cosh y)\\,dy=-\\sin x\\sinh y+h(x)$",
    "$v_x=-\\cos x\\sinh y+h'(x)=-u_y=-\\cos x\\sinh y$ → $h'=0$, $v(0,0)=0$ → $h=0$",
    "$f=\\cos x\\cosh y-i\\sin x\\sinh y=\\cos z$"
   ]
  },
  {
   "id": "F3-77",
   "lv": 3,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 연습문제 유형 · 새 문제",
   "q": "$u(x,y)=x^4+bx^2y^2+y^4$ 이 조화함수가 되도록 실수 $b$ 를 정하고, 그때 $v(0,0)=0$ 인 조화켤레함수 $v$ 와 $f=u+iv$ 를 $z$ 의 식으로 구하시오.",
   "hint": "$u_{xx}+u_{yy}=(12+2b)(x^2+y^2)$ 이 항상 $0$ 이어야 해요.",
   "ans": "$b=-6$, $\\ v=4x^3y-4xy^3$, $\\ f(z)=z^4$",
   "sol": [
    "$u_{xx}+u_{yy}=12x^2+2by^2+2bx^2+12y^2=(12+2b)(x^2+y^2)=0$ → $b=-6$",
    "$v_y=u_x=4x^3-12xy^2$ → $v=4x^3y-4xy^3+h(x)$",
    "$v_x=12x^2y-4y^3+h'=-u_y=12x^2y-4y^3$ → $h=0$",
    "$f=(x^4-6x^2y^2+y^4)+i(4x^3y-4xy^3)=(x+iy)^4=z^4$"
   ]
  },
  {
   "id": "F3-78",
   "lv": 3,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 연습문제 유형 · 새 문제",
   "q": "$z=-1+i$ 에 대하여 $\\operatorname{Ln}(z^2)$ 과 $2\\operatorname{Ln}z$ 를 각각 구하고, 두 값이 같은지 비교하시오.",
   "hint": "$z^2=-2i$. 주편각은 $(-\\pi,\\pi]$ 안으로 맞춰야 해요.",
   "ans": "$\\operatorname{Ln}(z^2)=\\ln2-\\dfrac\\pi2i$, $\\ 2\\operatorname{Ln}z=\\ln2+\\dfrac{3\\pi}{2}i$ — 서로 달라요 ($2\\pi i$ 차이)",
   "sol": [
    "$z^2=(-1+i)^2=-2i$ → $\\operatorname{Ln}(-2i)=\\ln2-\\frac\\pi2i$",
    "$\\operatorname{Ln}z=\\ln\\sqrt2+\\frac{3\\pi}4i$ → $2\\operatorname{Ln}z=\\ln2+\\frac{3\\pi}{2}i$",
    "$2\\operatorname{Arg}z=\\frac{3\\pi}2$ 가 $(-\\pi,\\pi]$ 를 벗어나 $2\\pi$ 만큼 차이가 나요. $\\operatorname{Ln}(z^n)=n\\operatorname{Ln}z$ 는 일반적으로 성립하지 않아요."
   ]
  },
  {
   "id": "F3-79",
   "lv": 3,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 연습문제 유형 · 새 문제",
   "q": "복소 거듭제곱 $(1-i)^{2i}$ 의 주값을 구하시오.",
   "hint": "$z^\\alpha=e^{\\alpha\\operatorname{Ln}z}$. $\\operatorname{Ln}(1-i)=\\frac12\\ln2-\\frac\\pi4i$.",
   "ans": "$e^{\\pi/2}\\left[\\cos(\\ln2)+i\\sin(\\ln2)\\right]$",
   "sol": [
    "$2i\\operatorname{Ln}(1-i)=2i\\left(\\frac12\\ln2-\\frac\\pi4i\\right)=\\frac\\pi2+i\\ln2$",
    "$(1-i)^{2i}=e^{\\pi/2}e^{i\\ln2}=e^{\\pi/2}[\\cos(\\ln2)+i\\sin(\\ln2)]$"
   ]
  },
  {
   "id": "F3-80",
   "lv": 3,
   "ch": 17,
   "sec": "17.7",
   "type": "17-trans",
   "src": "Zill 17.7 연습문제 유형 · 새 문제",
   "q": "방정식 $\\cosh z=\\dfrac12$ 을 만족하는 복소수 $z$ 를 모두 구하시오.",
   "hint": "$\\cosh z=\\frac{e^z+e^{-z}}{2}$. $w=e^z$ 로 두면 $w^2-w+1=0$ 이에요.",
   "ans": "$z=i\\left(\\pm\\dfrac\\pi3+2n\\pi\\right)\\ (n\\in\\mathbb Z)$",
   "sol": [
    "$e^z+e^{-z}=1$ → $w^2-w+1=0$ → $w=\\frac{1\\pm\\sqrt3i}{2}=e^{\\pm i\\pi/3}$",
    "$|w|=1$ 이므로 $z=\\ln w=i\\left(\\pm\\frac\\pi3+2n\\pi\\right)$",
    "실수 범위에서는 $\\cosh x\\ge1$ 이라 해가 없지만, 순허수 해가 있어요 ($\\cosh(iy)=\\cos y$)."
   ]
  },
  {
   "id": "F3-81",
   "lv": 3,
   "ch": 17,
   "sec": "17.7",
   "type": "17-trans",
   "src": "Zill 17.7 연습문제 유형 · 새 문제",
   "q": "$\\sin z=\\sin x\\cosh y+i\\cos x\\sinh y$ 로부터 $|\\sin z|^2=\\sin^2x+\\sinh^2y$ 임을 보이고, 이를 이용해 $\\sin z=0$ 의 해를 모두 구하시오.",
   "hint": "$\\cosh^2y=1+\\sinh^2y$, $\\cos^2x=1-\\sin^2x$ 를 써서 정리해요. 실수의 제곱 두 개의 합이 $0$ 이려면?",
   "ans": "$|\\sin z|^2=\\sin^2x+\\sinh^2y$; $\\ \\sin z=0\\iff z=n\\pi\\ (n\\in\\mathbb Z)$ — 영점은 실수뿐",
   "sol": [
    "$|\\sin z|^2=\\sin^2x\\cosh^2y+\\cos^2x\\sinh^2y=\\sin^2x(1+\\sinh^2y)+(1-\\sin^2x)\\sinh^2y=\\sin^2x+\\sinh^2y$",
    "$\\sin z=0$ ⇔ $\\sin x=0$ 이고 $\\sinh y=0$ ⇔ $x=n\\pi$, $y=0$",
    "따라서 $z=n\\pi$. 또 $y\\to\\infty$ 이면 $|\\sin z|\\to\\infty$ 라 복소 사인은 유계가 아니에요."
   ]
  },
  {
   "id": "F3-82",
   "lv": 3,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 연습문제 유형 · 새 문제",
   "q": "$C$ 가 꼭짓점 $0,\\ 1,\\ 1+i$ 인 삼각형의 둘레(양의 방향)일 때 $\\displaystyle\\oint_C\\bar z\\,dz$ 를 구하고, 값이 $2i\\times(\\text{삼각형의 넓이})$ 와 같음을 확인하시오.",
   "hint": "세 변을 $z=t$, $z=1+it$, $z=(1+i)(1-t)$ ($0\\le t\\le1$) 로 매개화해 더해요.",
   "ans": "$i$ $\\ \\left(=2i\\cdot\\dfrac12\\right)$",
   "sol": [
    "$0\\to1$: $z=t$, $\\int_0^1t\\,dt=\\frac12$",
    "$1\\to1+i$: $z=1+it$, $\\int_0^1(1-it)\\,i\\,dt=i+\\frac12$",
    "$1+i\\to0$: $\\int\\bar z\\,dz=-\\int_0^1(1-i)(1+i)t\\,dt=-1$",
    "합: $\\frac12+i+\\frac12-1=i=2i\\cdot\\frac12$ (일반적으로 $\\oint_C\\bar z\\,dz=2i\\cdot$넓이)"
   ]
  },
  {
   "id": "F3-83",
   "lv": 3,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 연습문제 유형 · 새 문제",
   "q": "$C$ 가 단위원의 위쪽 반($1$ 에서 $-1$ 까지, 반시계 방향)일 때 $\\displaystyle\\int_C\\bar z^{\\,2}\\,dz$ 를 구하시오.",
   "hint": "$z=e^{i\\theta}$ ($0\\le\\theta\\le\\pi$): $\\bar z^2=e^{-2i\\theta}$, $dz=ie^{i\\theta}d\\theta$.",
   "ans": "$2$",
   "sol": [
    "$\\int_0^\\pi e^{-2i\\theta}\\cdot ie^{i\\theta}\\,d\\theta=i\\int_0^\\pi e^{-i\\theta}\\,d\\theta$",
    "$=i\\left[\\frac{e^{-i\\theta}}{-i}\\right]_0^\\pi=-(e^{-i\\pi}-1)=2$"
   ]
  },
  {
   "id": "F3-84",
   "lv": 3,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 연습문제 (ML 부등식) 유형 · 새 문제",
   "q": "$C$ 가 $i$ 에서 $1$ 까지의 선분일 때 ML 부등식으로 $\\left|\\displaystyle\\int_C\\frac{dz}{z^4}\\right|\\le4\\sqrt2$ 임을 보이시오.",
   "hint": "선분 위에서 원점까지의 거리 $|z|$ 가 가장 작은 점은 중점 $\\frac{1+i}{2}$ 예요.",
   "ans": "선분 위에서 $|z|\\ge\\dfrac{1}{\\sqrt2}$ → $\\left|\\dfrac1{z^4}\\right|\\le4=M$, $L=\\sqrt2$ → $ML=4\\sqrt2$",
   "sol": [
    "선분 $z=t+i(1-t)$: $|z|^2=t^2+(1-t)^2\\ge\\frac12$ ($t=\\frac12$ 에서 최소)",
    "$\\left|\\frac{1}{z^4}\\right|=\\frac{1}{|z|^4}\\le\\frac{1}{(1/2)^2}=4$",
    "길이 $L=|1-i|=\\sqrt2$ → $\\left|\\int_C\\frac{dz}{z^4}\\right|\\le4\\sqrt2$ (실제 값의 크기는 $\\frac{\\sqrt2}{3}$)"
   ]
  },
  {
   "id": "F3-85",
   "lv": 3,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 개념 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f$ 가 단순닫힌경로 $C$ 의 내부에서 해석적이지 않으면 $\\displaystyle\\oint_Cf(z)\\,dz\\ne0$ 이다.",
   "hint": "코시-구르사 정리의 역이 성립하는지 묻는 문제예요. $f(z)=\\bar z^{\\,2}$ 또는 $\\frac{1}{z^2}$ 을 단위원에서 적분해 봐요.",
   "ans": "거짓 (F)",
   "sol": [
    "반례: $f(z)=\\bar z^{\\,2}$ 는 어디서도 해석적이지 않지만 $\\oint_{|z|=1}\\bar z^{\\,2}dz=\\int_0^{2\\pi}ie^{-i\\theta}d\\theta=0$",
    "($\\frac{1}{z^2}$ 도 $z=0$ 에서 해석적이지 않지만 단위원 적분은 $0$.) 해석성은 적분이 $0$ 이 되기 위한 충분조건이지 필요조건이 아니에요."
   ]
  },
  {
   "id": "F3-86",
   "lv": 3,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=1$ 에 대하여 $\\displaystyle\\oint\\frac{dz}{z^2+2z+2}$ 를 구하시오.",
   "hint": "분모의 근 $z=-1\\pm i$ 의 크기를 구해 원 안에 있는지 판단해요.",
   "ans": "$0$",
   "sol": [
    "$z^2+2z+2=0$ → $z=-1\\pm i$, $|-1\\pm i|=\\sqrt2>1$",
    "두 특이점 모두 원 밖 → 코시-구르사 정리에 의해 $0$"
   ]
  },
  {
   "id": "F3-87",
   "lv": 3,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 연습문제 유형 · 새 문제",
   "q": "$\\displaystyle\\oint_C\\frac{2z+1}{z^2+z}\\,dz$ 를 (a) $C:\\ |z|=\\frac12$, (b) $C:\\ |z+1|=\\frac12$, (c) $C:\\ |z|=2$ 에 대하여 각각 구하시오. (모두 양의 방향)",
   "hint": "$\\frac{2z+1}{z(z+1)}=\\frac1z+\\frac{1}{z+1}$. (c) 는 (a)·(b) 의 두 작은 원으로 경로를 나눈 것과 같아요.",
   "ans": "(a) $2\\pi i$ $\\quad$ (b) $2\\pi i$ $\\quad$ (c) $4\\pi i$",
   "sol": [
    "부분분수: $\\frac1z+\\frac1{z+1}$",
    "(a) 안에 $z=0$ 만 → $2\\pi i$.&emsp;(b) 안에 $z=-1$ 만 → $2\\pi i$",
    "(c) 두 특이점 모두 안 → 다중연결 영역의 코시-구르사 정리로 $\\oint_C=\\oint_{C_1}+\\oint_{C_2}=4\\pi i$"
   ]
  },
  {
   "id": "F3-88",
   "lv": 3,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 연습문제 유형 · 새 문제",
   "q": "$C$ 가 꼭짓점 $\\pm3\\pm3i$ 인 정사각형(양의 방향)일 때 $\\displaystyle\\oint_C\\left[\\frac{3}{z-2i}-\\frac{1}{(z-2i)^2}+z^2\\right]dz$ 를 구하시오.",
   "hint": "$z_0$ 가 $C$ 안에 있으면 $\\oint_C\\frac{dz}{(z-z_0)^n}$ 은 $n=1$ 일 때 $2\\pi i$, $n\\ne1$ 인 정수일 때 $0$ 이에요.",
   "ans": "$6\\pi i$",
   "sol": [
    "$z_0=2i$ 는 정사각형 안. 경로를 원 $|z-2i|=\\frac12$ 로 변형해도 값이 같아요.",
    "$\\oint\\frac{3}{z-2i}\\,dz=3\\cdot2\\pi i$, $\\ \\oint\\frac{dz}{(z-2i)^2}=0$, $\\ \\oint z^2\\,dz=0$",
    "합: $6\\pi i$"
   ]
  },
  {
   "id": "F3-89",
   "lv": 3,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 개념 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f(z)=\\dfrac1z$ 은 환형 영역 $D:\\ 1\\lt |z|\\lt 3$ 에서 해석적이므로, 코시-구르사 정리에 의해 $D$ 안의 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{dz}{z}=0$ 이다.",
   "hint": "코시-구르사 정리의 가정에 영역의 모양에 대한 조건이 있어요.",
   "ans": "거짓 (F) — 실제 값은 $2\\pi i$",
   "sol": [
    "코시-구르사 정리는 <b>단순연결</b>영역에서 성립해요. 환형 영역은 구멍이 있어 단순연결이 아니에요.",
    "원 $|z|=2$ 의 내부에 $f$ 가 해석적이지 않은 점 $z=0$ 이 있고, 실제로 $\\oint_{|z|=2}\\frac{dz}{z}=2\\pi i\\ne0$"
   ]
  },
  {
   "id": "F3-90",
   "lv": 3,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 연습문제 유형 · 새 문제",
   "q": "$C$ 는 단위원의 왼쪽 반($-i$ 에서 $-1$ 을 지나 $i$ 까지)이다. $\\displaystyle\\int_C\\frac{dz}{z}$ 를 구하고, 오른쪽 반을 따라간 값 $\\pi i$ 와 다른 이유를 쓰시오.",
   "hint": "$z=e^{i\\theta}$ 로 두면 $\\theta$ 가 $\\frac{3\\pi}2$ 에서 $\\frac\\pi2$ 로 줄어들어요. 주가지 $\\operatorname{Ln}z$ 는 음의 실수축을 건널 수 없어요.",
   "ans": "$-\\pi i$",
   "sol": [
    "$z=e^{i\\theta}$, $\\frac{dz}{z}=i\\,d\\theta$, $\\theta:\\frac{3\\pi}2\\to\\frac\\pi2$ → $\\int=i\\left(\\frac\\pi2-\\frac{3\\pi}2\\right)=-\\pi i$",
    "오른쪽 반($\\pi i$)과 다른 이유: 두 경로 사이에 특이점 $z=0$ 이 있어 경로 무관성이 깨져요. 차이는 $\\pi i-(-\\pi i)=2\\pi i=\\oint\\frac{dz}{z}$"
   ]
  },
  {
   "id": "F3-91",
   "lv": 3,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 연습문제 유형 · 새 문제",
   "q": "$C$ 가 제1사분면 안에서 $1$ 부터 $i$ 까지 가는 곡선일 때, 주가지 $z^{1/2}=\\sqrt r\\,e^{i\\theta/2}$ ($-\\pi\\lt \\theta\\lt \\pi$) 에 대하여 $\\displaystyle\\int_Cz^{1/2}\\,dz$ 를 구하시오.",
   "hint": "절단(음의 실수축)을 만나지 않으므로 역도함수 $\\frac23z^{3/2}$ 을 써요. $i^{3/2}=e^{3\\pi i/4}$.",
   "ans": "$\\dfrac23\\left(e^{3\\pi i/4}-1\\right)=-\\dfrac{2+\\sqrt2}{3}+\\dfrac{\\sqrt2}{3}i$",
   "sol": [
    "$\\int_Cz^{1/2}dz=\\left[\\frac23z^{3/2}\\right]_1^i=\\frac23\\left(i^{3/2}-1\\right)$",
    "$i^{3/2}=e^{\\frac32\\cdot\\frac{\\pi}{2}i}=e^{3\\pi i/4}=\\frac{-1+i}{\\sqrt2}$",
    "$\\frac23\\left(-\\frac{\\sqrt2}{2}-1\\right)+\\frac23\\cdot\\frac{\\sqrt2}{2}i=-\\frac{2+\\sqrt2}{3}+\\frac{\\sqrt2}{3}i$"
   ]
  },
  {
   "id": "F3-92",
   "lv": 3,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 연습문제 유형 · 새 문제",
   "q": "$0$ 에서 $\\pi i$ 까지 가는 임의의 곡선 $C$ 에 대하여 $\\displaystyle\\int_C\\sin^2z\\,dz$ 를 구하시오.",
   "hint": "$\\sin^2z=\\frac{1-\\cos2z}{2}$ → 역도함수 $\\frac z2-\\frac{\\sin2z}{4}$. $\\sin(iy)=i\\sinh y$.",
   "ans": "$i\\left(\\dfrac\\pi2-\\dfrac{\\sinh2\\pi}{4}\\right)$",
   "sol": [
    "$\\int\\sin^2z\\,dz=\\frac z2-\\frac{\\sin2z}{4}$",
    "$\\left[\\frac z2-\\frac{\\sin2z}{4}\\right]_0^{\\pi i}=\\frac{\\pi i}{2}-\\frac{\\sin(2\\pi i)}{4}$",
    "$\\sin(2\\pi i)=i\\sinh2\\pi$ → $i\\left(\\frac\\pi2-\\frac{\\sinh2\\pi}{4}\\right)$"
   ]
  },
  {
   "id": "F3-93",
   "lv": 3,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 개념 · 새 문제",
   "q": "구멍 뚫린 평면 $D:\\ z\\ne0$ 에서 (a) $\\dfrac{1}{z^2}$ 과 (b) $\\dfrac1z$ 이 역도함수를 가지는지 각각 판별하고, 이를 이용해 양의 방향 단위원 위의 적분 $\\displaystyle\\oint\\frac{dz}{z^2}$, $\\displaystyle\\oint\\frac{dz}{z}$ 를 구하시오.",
   "hint": "$D$ 전체에서 역도함수가 있으면 모든 닫힌 경로의 적분이 $0$ 이에요. 거꾸로 닫힌 경로 적분이 $0$ 이 아니면 역도함수가 없어요.",
   "ans": "(a) 역도함수 $-\\dfrac1z$ 가 있음 → $0$ $\\quad$ (b) $D$ 전체에서의 역도함수 없음 → $2\\pi i$",
   "sol": [
    "(a) $\\left(-\\frac1z\\right)'=\\frac{1}{z^2}$ 이 $D$ 전체에서 성립 → $\\oint\\frac{dz}{z^2}=0$",
    "(b) $\\oint_{|z|=1}\\frac{dz}{z}=2\\pi i\\ne0$ → $D$ 전체에서 한 값으로 정해지는 역도함수는 없어요. ($\\operatorname{Ln}z$ 는 절단을 뺀 영역에서만 역도함수)"
   ]
  },
  {
   "id": "F3-94",
   "lv": 3,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{e^z}{z^2+\\frac{\\pi^2}{4}}\\,dz$ 를 구하시오.",
   "hint": "특이점 $z=\\pm\\frac\\pi2i$ ($\\frac\\pi2\\approx1.57\\lt 2$) 가 모두 원 안에 있어요. 각 점에 코시 적분 공식을 쓰고 $e^{\\pm i\\pi/2}=\\pm i$.",
   "ans": "$4i$",
   "sol": [
    "$z=\\frac\\pi2i$ 둘레: $f(z)=\\frac{e^z}{z+\\frac\\pi2i}$, $2\\pi if\\left(\\frac\\pi2i\\right)=2\\pi i\\cdot\\frac{i}{\\pi i}=2i$",
    "$z=-\\frac\\pi2i$ 둘레: $f(z)=\\frac{e^z}{z-\\frac\\pi2i}$, $2\\pi i\\cdot\\frac{-i}{-\\pi i}=2i$",
    "합: $4i$"
   ]
  },
  {
   "id": "F3-95",
   "lv": 3,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=\\frac12$ 에 대하여 $\\displaystyle\\oint\\frac{e^z}{z^3(1-z)}\\,dz$ 를 구하시오.",
   "hint": "$f(z)=\\frac{e^z}{1-z}$ 로 두면 $\\oint\\frac{f(z)}{z^3}dz=\\frac{2\\pi i}{2!}f''(0)$. $f''(0)$ 은 매클로린 급수의 $z^2$ 계수의 $2$ 배예요.",
   "ans": "$5\\pi i$",
   "sol": [
    "원 안의 특이점은 $z=0$ 뿐 ($z=1$ 은 밖). $f(z)=\\frac{e^z}{1-z}=1+2z+\\frac52z^2+\\cdots$",
    "$f''(0)=2!\\cdot\\frac52=5$",
    "$\\frac{2\\pi i}{2!}\\cdot5=5\\pi i$"
   ]
  },
  {
   "id": "F3-96",
   "lv": 3,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z-2|=2$ 에 대하여 $\\displaystyle\\oint\\frac{3z^2+2}{(z-1)(z^2+9)}\\,dz$ 를 구하시오.",
   "hint": "특이점 $1,\\ \\pm3i$ 중 원 $|z-2|=2$ 안에 있는 것을 가려요: $|\\pm3i-2|=\\sqrt{13}$.",
   "ans": "$\\pi i$",
   "sol": [
    "$|1-2|=1\\lt 2$ → $z=1$ 은 안.&emsp;$|\\pm3i-2|=\\sqrt{13}>2$ → 밖",
    "$f(z)=\\frac{3z^2+2}{z^2+9}$ → $f(1)=\\frac{5}{10}=\\frac12$",
    "$2\\pi if(1)=\\pi i$"
   ]
  },
  {
   "id": "F3-97",
   "lv": 3,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z-2|=1$ 에 대하여 $\\displaystyle\\oint\\frac{\\operatorname{Ln}z}{(z-2)^2}\\,dz$ 를 구하시오.",
   "hint": "원 $|z-2|=1$ 과 그 내부는 오른쪽 반평면에 있어 $\\operatorname{Ln}z$ 가 해석적이에요. $\\oint\\frac{f(z)}{(z-z_0)^2}dz=2\\pi if'(z_0)$.",
   "ans": "$\\pi i$",
   "sol": [
    "$f(z)=\\operatorname{Ln}z$ 는 $\\operatorname{Re}z>0$ 에서 해석적이고 $f'(z)=\\frac1z$",
    "$2\\pi if'(2)=2\\pi i\\cdot\\frac12=\\pi i$"
   ]
  },
  {
   "id": "F3-98",
   "lv": 3,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 개념 · 새 문제",
   "q": "양의 방향 단위원 $C:\\ |z|=1$ 에 대하여 $\\displaystyle\\oint_C\\frac{|z|^2}{z}\\,dz$ 를 구하고, 이 값이 $g(z)=|z|^2$ 에 코시 적분 공식을 형식적으로 적용한 $2\\pi ig(0)=0$ 과 다른 이유를 쓰시오.",
   "hint": "원 위에서는 $|z|^2=1$ 이에요. 코시 적분 공식의 가정을 다시 확인해요.",
   "ans": "$2\\pi i$ — $|z|^2$ 은 해석함수가 아니라 코시 적분 공식을 쓸 수 없어요.",
   "sol": [
    "$C$ 위에서 $|z|^2=1$ → $\\oint_C\\frac{dz}{z}=2\\pi i$",
    "코시 적분 공식은 $g$ 가 $C$ 와 그 내부에서 <b>해석적</b>일 때만 성립해요. $|z|^2$ 은 $z=0$ 에서만 미분가능하고 해석적인 점이 없어요."
   ]
  },
  {
   "id": "F3-99",
   "lv": 3,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 리우빌 정리 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$\\sin z$ 는 전해석함수이고 $|\\sin z|\\le1$ 이므로, 리우빌 정리(유계인 전해석함수는 상수)에 의해 상수함수여야 한다.",
   "hint": "$|\\sin x|\\le1$ 은 실수 $x$ 에서만 성립해요. $z=iy$ 를 넣어 봐요.",
   "ans": "거짓 (F)",
   "sol": [
    "$\\sin(iy)=i\\sinh y$ → $|\\sin(iy)|=|\\sinh y|\\to\\infty$ ($y\\to\\infty$)",
    "복소평면에서 $\\sin z$ 는 유계가 아니므로 리우빌 정리의 가정이 성립하지 않아요. (리우빌 정리 자체는 옳아요.)"
   ]
  },
  {
   "id": "F3-100",
   "lv": 3,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 연습문제 유형 · 새 문제",
   "q": "멱급수 $\\displaystyle\\sum_{k=0}^\\infty\\frac{(k!)^2}{(2k)!}z^k$ 의 수렴 반지름을 구하시오.",
   "hint": "비판정법: $\\left|\\frac{a_{k+1}}{a_k}\\right|=\\frac{(k+1)^2}{(2k+2)(2k+1)}$ 의 극한이 $\\frac1R$.",
   "ans": "$R=4$",
   "sol": [
    "$\\frac{a_{k+1}}{a_k}=\\frac{((k+1)!)^2}{(2k+2)!}\\cdot\\frac{(2k)!}{(k!)^2}=\\frac{(k+1)^2}{(2k+2)(2k+1)}$",
    "$k\\to\\infty$ 일 때 $\\frac14$ → $R=4$"
   ]
  },
  {
   "id": "F3-101",
   "lv": 3,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 개념 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>복소수열 $\\{z_k\\}$ 가 $z_k\\to0$ 이면 급수 $\\displaystyle\\sum_{k=1}^\\infty z_k$ 는 수렴한다.",
   "hint": "$z_k\\to0$ 은 수렴의 필요조건일 뿐이에요. $z_k=\\frac ik$ 를 생각해 봐요.",
   "ans": "거짓 (F)",
   "sol": [
    "반례: $z_k=\\frac ik\\to0$ 이지만 $\\sum\\frac ik=i\\sum\\frac1k$ 는 조화급수라 발산",
    "옳은 명제는 대우: $z_k\\not\\to0$ 이면 $\\sum z_k$ 는 발산 (일반항 판정법)"
   ]
  },
  {
   "id": "F3-102",
   "lv": 3,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 연습문제 유형 · 새 문제",
   "q": "$\\displaystyle\\sum_{k=1}^\\infty kz^k=\\frac{z}{(1-z)^2}\\ (|z|\\lt 1)$ 임을 기하급수의 미분으로 보이고, $\\displaystyle\\sum_{k=1}^\\infty k\\left(\\frac i2\\right)^k$ 의 값을 구하시오.",
   "hint": "$\\sum_{k=0}^\\infty z^k=\\frac{1}{1-z}$ 를 미분한 뒤 $z$ 를 곱해요. $\\left(1-\\frac i2\\right)^2=\\frac34-i$.",
   "ans": "$\\dfrac{-8+6i}{25}$",
   "sol": [
    "미분: $\\sum_{k=1}^\\infty kz^{k-1}=\\frac{1}{(1-z)^2}$ → $z$ 를 곱해 $\\sum kz^k=\\frac{z}{(1-z)^2}$",
    "$z=\\frac i2$: $\\frac{i/2}{\\frac34-i}=\\frac{\\frac i2\\left(\\frac34+i\\right)}{\\frac9{16}+1}=\\frac{-\\frac12+\\frac38i}{\\frac{25}{16}}=\\frac{-8+6i}{25}$"
   ]
  },
  {
   "id": "F3-103",
   "lv": 3,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{z-1}{3-z}$ 을 $z_0=1$ 중심의 테일러 급수로 전개하고 수렴 반지름을 구하시오.",
   "hint": "$3-z=2-(z-1)$ 로 쓰고 $\\frac{1}{2-(z-1)}=\\frac12\\cdot\\frac{1}{1-\\frac{z-1}{2}}$ 을 기하급수로 펼쳐요.",
   "ans": "$\\sum_{k=0}^\\infty\\dfrac{(z-1)^{k+1}}{2^{k+1}}=\\dfrac{z-1}{2}+\\dfrac{(z-1)^2}{4}+\\cdots$, 수렴 반지름 $2$",
   "sol": [
    "$\\frac{1}{3-z}=\\frac12\\sum_{k=0}^\\infty\\left(\\frac{z-1}{2}\\right)^k$ ($|z-1|\\lt 2$)",
    "$(z-1)$ 을 곱해 $\\sum_{k=0}^\\infty\\frac{(z-1)^{k+1}}{2^{k+1}}$",
    "수렴 반지름은 중심 $1$ 에서 특이점 $3$ 까지의 거리 $2$"
   ]
  },
  {
   "id": "F3-104",
   "lv": 3,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 연습문제 유형 · 새 문제",
   "q": "$\\tan z=\\dfrac{\\sin z}{\\cos z}$ 의 매클로린 급수를 $z^5$ 항까지 구하고, 수렴 반지름을 쓰시오.",
   "hint": "$\\tan z=c_1z+c_3z^3+c_5z^5+\\cdots$ 로 두고 $\\sin z=\\tan z\\cdot\\cos z$ 의 계수를 비교해요. 수렴 반지름은 가장 가까운 특이점까지의 거리.",
   "ans": "$z+\\dfrac{z^3}{3}+\\dfrac{2z^5}{15}+\\cdots$, 수렴 반지름 $\\dfrac\\pi2$",
   "sol": [
    "$(c_1z+c_3z^3+c_5z^5)\\left(1-\\frac{z^2}{2}+\\frac{z^4}{24}\\right)=z-\\frac{z^3}{6}+\\frac{z^5}{120}$",
    "$z$: $c_1=1$.&emsp;$z^3$: $c_3-\\frac12=-\\frac16$ → $c_3=\\frac13$.&emsp;$z^5$: $c_5-\\frac{c_3}{2}+\\frac{1}{24}=\\frac{1}{120}$ → $c_5=\\frac{2}{15}$",
    "가장 가까운 특이점은 $\\cos z=0$ 인 $z=\\pm\\frac\\pi2$ → $R=\\frac\\pi2$"
   ]
  },
  {
   "id": "F3-105",
   "lv": 3,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 연습문제 유형 · 새 문제",
   "q": "$\\dfrac{1}{1+z^2}=\\displaystyle\\sum_{k=0}^\\infty(-1)^kz^{2k}\\ (|z|\\lt 1)$ 을 $0$ 부터 $z$ 까지 항별로 적분해 $\\tan^{-1}z$ 의 매클로린 급수를 구하시오.",
   "hint": "멱급수는 수렴원 안에서 항별 적분이 돼요. $\\frac{d}{dz}\\tan^{-1}z=\\frac{1}{1+z^2}$, $\\tan^{-1}0=0$.",
   "ans": "$\\tan^{-1}z=\\sum_{k=0}^\\infty\\dfrac{(-1)^k}{2k+1}z^{2k+1}=z-\\dfrac{z^3}{3}+\\dfrac{z^5}{5}-\\cdots\\ \\ (|z|\\lt 1)$",
   "sol": [
    "$\\tan^{-1}z=\\int_0^z\\frac{d\\zeta}{1+\\zeta^2}=\\sum_{k=0}^\\infty(-1)^k\\int_0^z\\zeta^{2k}\\,d\\zeta$",
    "$=\\sum_{k=0}^\\infty\\frac{(-1)^k}{2k+1}z^{2k+1}$, 수렴 반지름은 그대로 $1$"
   ]
  },
  {
   "id": "F3-106",
   "lv": 3,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 개념 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>실함수 $\\dfrac{1}{1+x^2}$ 은 모든 실수에서 매끄럽지만 매클로린 급수 $\\sum(-1)^kx^{2k}$ 가 $|x|\\lt 1$ 에서만 수렴하는 것은, 복소함수 $\\dfrac{1}{1+z^2}$ 의 특이점 $z=\\pm i$ 가 원점에서 거리 $1$ 에 있기 때문이다.",
   "hint": "테일러 급수의 수렴 반지름은 중심에서 가장 가까운 (복소) 특이점까지의 거리예요.",
   "ans": "참 (T)",
   "sol": [
    "$\\frac{1}{1+z^2}$ 의 특이점은 $z=\\pm i$, 원점까지의 거리는 $|{\\pm i}|=1$",
    "테일러 정리에 따라 수렴원은 가장 가까운 특이점까지 뻗으므로 $R=1$. 실수축 위에서는 보이지 않는 특이점이 수렴 구간을 정해요."
   ]
  },
  {
   "id": "F3-107",
   "lv": 3,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{z}{(z+1)(z-2)}$ 을 $|z|>2$ 에서 로랑 급수로 전개하시오.",
   "hint": "부분분수 $\\frac{1/3}{z+1}+\\frac{2/3}{z-2}$. $|z|>2$ 이면 두 항 모두 $\\frac1z$ 의 거듭제곱으로 펼쳐요.",
   "ans": "$\\sum_{k=0}^\\infty\\dfrac{(-1)^k+2^{k+1}}{3\\,z^{k+1}}=\\dfrac1z+\\dfrac{1}{z^2}+\\dfrac{3}{z^3}+\\cdots$",
   "sol": [
    "$\\frac{1}{z+1}=\\frac1z\\cdot\\frac{1}{1+1/z}=\\sum_{k=0}^\\infty\\frac{(-1)^k}{z^{k+1}}$ ($|z|>1$)",
    "$\\frac{1}{z-2}=\\frac1z\\cdot\\frac{1}{1-2/z}=\\sum_{k=0}^\\infty\\frac{2^k}{z^{k+1}}$ ($|z|>2$)",
    "$f(z)=\\frac13\\sum\\frac{(-1)^k}{z^{k+1}}+\\frac23\\sum\\frac{2^k}{z^{k+1}}=\\sum\\frac{(-1)^k+2^{k+1}}{3z^{k+1}}$"
   ]
  },
  {
   "id": "F3-108",
   "lv": 3,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 예제 4 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{(z-2)^2(z-5)}$ 을 $0\\lt |z-2|\\lt 3$ 에서 로랑 급수로 전개하시오.",
   "hint": "$z-5=-3+(z-2)$ 로 쓰고 $\\frac{1}{z-5}=-\\frac13\\cdot\\frac{1}{1-\\frac{z-2}{3}}$ 을 펼친 뒤 $\\frac{1}{(z-2)^2}$ 을 곱해요.",
   "ans": "$-\\sum_{k=0}^\\infty\\dfrac{(z-2)^{k-2}}{3^{k+1}}=-\\dfrac{1}{3(z-2)^2}-\\dfrac{1}{9(z-2)}-\\dfrac1{27}-\\cdots$",
   "sol": [
    "$\\frac{1}{z-5}=-\\frac13\\sum_{k=0}^\\infty\\left(\\frac{z-2}{3}\\right)^k=-\\sum_{k=0}^\\infty\\frac{(z-2)^k}{3^{k+1}}$ ($|z-2|\\lt 3$)",
    "$f(z)=-\\sum_{k=0}^\\infty\\frac{(z-2)^{k-2}}{3^{k+1}}$",
    "($\\frac{1}{z-2}$ 의 계수에서 $\\operatorname{Res}(f,2)=-\\frac19$)"
   ]
  },
  {
   "id": "F3-109",
   "lv": 3,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 예제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{(z-2)^2(z-5)}$ 을 $0\\lt |z-5|\\lt 3$ 에서 로랑 급수로 전개하시오.",
   "hint": "$w=z-5$: $\\frac{1}{(z-2)^2}=\\frac{1}{(3+w)^2}=\\frac19\\left(1+\\frac w3\\right)^{-2}$, $\\ (1+u)^{-2}=\\sum(-1)^k(k+1)u^k$.",
   "ans": "$\\sum_{k=0}^\\infty\\dfrac{(-1)^k(k+1)}{3^{k+2}}(z-5)^{k-1}=\\dfrac{1}{9(z-5)}-\\dfrac{2}{27}+\\dfrac{z-5}{27}-\\cdots$",
   "sol": [
    "$\\frac{1}{(3+w)^2}=\\frac19\\sum_{k=0}^\\infty(-1)^k(k+1)\\left(\\frac w3\\right)^k$ ($|w|\\lt 3$)",
    "$\\frac1w$ 을 곱하면 $\\sum_{k=0}^\\infty\\frac{(-1)^k(k+1)}{3^{k+2}}w^{k-1}$",
    "같은 함수라도 중심을 바꾸면 급수가 달라져요. 여기서는 $\\operatorname{Res}(f,5)=\\frac19$"
   ]
  },
  {
   "id": "F3-110",
   "lv": 3,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{\\sin z}{(z-\\pi)^2}$ 을 $0\\lt |z-\\pi|$ 에서 로랑 급수로 전개하고, $z=\\pi$ 의 특이점 종류와 $\\operatorname{Res}(f,\\pi)$ 를 구하시오.",
   "hint": "$w=z-\\pi$ 로 두면 $\\sin z=\\sin(w+\\pi)=-\\sin w$ 예요.",
   "ans": "$-\\dfrac{1}{z-\\pi}+\\dfrac{z-\\pi}{6}-\\dfrac{(z-\\pi)^3}{120}+\\cdots$, 1차 극점, $\\operatorname{Res}(f,\\pi)=-1$",
   "sol": [
    "$\\sin z=-\\sin w=-w+\\frac{w^3}{6}-\\frac{w^5}{120}+\\cdots$",
    "$f=\\frac{-\\sin w}{w^2}=-\\frac1w+\\frac w6-\\frac{w^3}{120}+\\cdots$",
    "주부가 $-\\frac{1}{z-\\pi}$ 한 항 → 1차 극점(분모는 2차지만 분자의 1차 영점과 상쇄), 유수 $-1$"
   ]
  },
  {
   "id": "F3-111",
   "lv": 3,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{e^z-1}$ 의 $0\\lt |z|\\lt 2\\pi$ 에서의 로랑 급수의 처음 세 항을 구하시오.",
   "hint": "$e^z-1=z\\left(1+\\frac z2+\\frac{z^2}{6}+\\cdots\\right)$. $\\frac{1}{1+u}=1-u+u^2-\\cdots$ 에 $u=\\frac z2+\\frac{z^2}{6}$ 을 넣어요.",
   "ans": "$\\dfrac1z-\\dfrac12+\\dfrac{z}{12}-\\cdots$",
   "sol": [
    "$\\frac{1}{e^z-1}=\\frac1z\\cdot\\frac{1}{1+\\left(\\frac z2+\\frac{z^2}{6}+\\cdots\\right)}$",
    "$\\frac{1}{1+u}=1-u+u^2-\\cdots=1-\\frac z2-\\frac{z^2}{6}+\\frac{z^2}{4}+\\cdots=1-\\frac z2+\\frac{z^2}{12}+\\cdots$",
    "$\\frac1z$ 을 곱해 $\\frac1z-\\frac12+\\frac z{12}-\\cdots$ (가장 가까운 다른 특이점 $\\pm2\\pi i$ 때문에 $|z|\\lt 2\\pi$)"
   ]
  },
  {
   "id": "F3-112",
   "lv": 3,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4 연습문제 유형 · 새 문제",
   "q": "$z=0$ 이 다음 함수의 몇 차 극점인지 구하시오.<br>(a) $\\dfrac{1}{1-\\cos z}$&emsp;(b) $\\dfrac{z}{(e^z-1)^2}$",
   "hint": "분모의 영점 차수에서 분자의 영점 차수를 빼요. $1-\\cos z=\\frac{z^2}{2}-\\cdots$, $e^z-1=z+\\cdots$.",
   "ans": "(a) 2차 극점 $\\quad$ (b) 1차 극점",
   "sol": [
    "(a) $1-\\cos z$ 는 $z=0$ 에서 2차 영점 → $\\frac{1}{1-\\cos z}$ 은 2차 극점",
    "(b) $(e^z-1)^2$ 은 2차 영점, 분자 $z$ 는 1차 영점 → $2-1=1$ 차 극점"
   ]
  },
  {
   "id": "F3-113",
   "lv": 3,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4 개념 · 새 문제",
   "q": "다음 명제가 참인지 거짓인지 판별하고, 그 근거를 쓰시오.<br>$f(z)=\\dfrac{e^z-1}{z^2}$ 에서 분모가 $z^2$ 이므로 $z=0$ 은 2차 극점이다.",
   "hint": "분자 $e^z-1$ 도 $z=0$ 에서 $0$ 이에요. 로랑 급수를 직접 써 봐요.",
   "ans": "거짓 (F) — 1차 극점",
   "sol": [
    "$e^z-1=z+\\frac{z^2}{2}+\\cdots$ → $f(z)=\\frac1z+\\frac12+\\frac z6+\\cdots$",
    "주부가 $\\frac1z$ 한 항뿐이므로 1차 극점 (분자의 1차 영점이 분모와 한 번 상쇄), $\\operatorname{Res}(f,0)=1$"
   ]
  },
  {
   "id": "F3-114",
   "lv": 3,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4–19.5 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\cot\\pi z=\\dfrac{\\cos\\pi z}{\\sin\\pi z}$ 의 특이점을 모두 찾아 분류하고, 각 특이점에서의 유수를 구하시오.",
   "hint": "$\\sin\\pi z=0$ 인 점은 정수 $z=n$. 1차 영점이므로 $\\operatorname{Res}=\\frac{g(n)}{h'(n)}$.",
   "ans": "$z=n$ ($n$ 은 모든 정수) 에서 1차 극점, $\\operatorname{Res}(f,n)=\\dfrac1\\pi$",
   "sol": [
    "$h(z)=\\sin\\pi z$ 의 영점은 $z=n$, $h'(n)=\\pi\\cos n\\pi\\ne0$ → 1차 영점, 분자 $\\cos n\\pi\\ne0$ → 1차 극점",
    "$\\operatorname{Res}(f,n)=\\frac{\\cos n\\pi}{\\pi\\cos n\\pi}=\\frac1\\pi$ (모든 정수에서 같은 값)"
   ]
  },
  {
   "id": "F3-115",
   "lv": 3,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z^2\\sin z}$ 의 $z=0$ 에서의 유수를 구하시오.",
   "hint": "3차 극점이라 공식보다 급수가 편해요. $\\frac{1}{\\sin z}=\\frac1z\\cdot\\frac{1}{1-\\frac{z^2}{6}+\\cdots}=\\frac1z\\left(1+\\frac{z^2}{6}+\\cdots\\right)$.",
   "ans": "$\\dfrac16$",
   "sol": [
    "$\\frac{1}{\\sin z}=\\frac1z+\\frac z6+\\cdots$",
    "$f(z)=\\frac{1}{z^2}\\left(\\frac1z+\\frac z6+\\cdots\\right)=\\frac{1}{z^3}+\\frac{1}{6z}+\\cdots$",
    "$\\frac1z$ 의 계수 → $\\operatorname{Res}(f,0)=\\frac16$"
   ]
  },
  {
   "id": "F3-116",
   "lv": 3,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=1$ 에 대하여 $\\displaystyle\\oint z^3e^{1/z^2}\\,dz$ 를 구하시오.",
   "hint": "$z=0$ 은 본질적 특이점이에요. $e^{1/z^2}=1+\\frac{1}{z^2}+\\frac{1}{2z^4}+\\cdots$ 에 $z^3$ 을 곱해 $\\frac1z$ 의 계수를 찾아요.",
   "ans": "$\\pi i$",
   "sol": [
    "$z^3e^{1/z^2}=z^3+z+\\frac{1}{2z}+\\frac{1}{6z^3}+\\cdots$",
    "$\\operatorname{Res}(f,0)=\\frac12$ → $\\oint=2\\pi i\\cdot\\frac12=\\pi i$"
   ]
  },
  {
   "id": "F3-117",
   "lv": 3,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 연습문제 유형 · 새 문제",
   "q": "$\\displaystyle\\oint_C\\frac{dz}{z(z-1)(z-2)}$ 를 (a) $C:\\ |z|=3$, (b) $C:\\ |z|=\\frac32$ (양의 방향)에 대하여 구하시오.",
   "hint": "세 극점 $0,\\ 1,\\ 2$ 의 유수를 각각 구한 뒤 경로 안에 있는 것만 더해요.",
   "ans": "(a) $0$ $\\quad$ (b) $-\\pi i$",
   "sol": [
    "$\\operatorname{Res}(f,0)=\\frac{1}{(-1)(-2)}=\\frac12$, $\\ \\operatorname{Res}(f,1)=\\frac{1}{(1)(-1)}=-1$, $\\ \\operatorname{Res}(f,2)=\\frac{1}{(2)(1)}=\\frac12$",
    "(a) 세 극점 모두 안: $2\\pi i\\left(\\frac12-1+\\frac12\\right)=0$",
    "(b) $0,\\ 1$ 만 안: $2\\pi i\\left(\\frac12-1\\right)=-\\pi i$"
   ]
  },
  {
   "id": "F3-118",
   "lv": 3,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=4$ 에 대하여 $\\displaystyle\\oint\\frac{dz}{\\sin z}$ 를 구하시오.",
   "hint": "$\\sin z=0$ 인 점 $z=n\\pi$ 중 $|z|\\lt 4$ 인 것은 $0,\\ \\pm\\pi$. 각 점에서 $\\operatorname{Res}=\\frac{1}{\\cos n\\pi}$.",
   "ans": "$-2\\pi i$",
   "sol": [
    "원 안의 극점: $z=0,\\ \\pi,\\ -\\pi$ ($\\pi\\lt 4\\lt 2\\pi$), 모두 1차",
    "$\\operatorname{Res}=\\frac{1}{\\cos z_0}$: $z=0$ 에서 $1$, $z=\\pm\\pi$ 에서 각각 $-1$",
    "$2\\pi i(1-1-1)=-2\\pi i$"
   ]
  },
  {
   "id": "F3-119",
   "lv": 3,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 연습문제 유형 · 새 문제",
   "q": "복소적분을 이용해 $\\displaystyle\\int_0^{2\\pi}\\frac{\\cos\\theta}{5+4\\cos\\theta}\\,d\\theta$ 를 구하시오.",
   "hint": "$z=e^{i\\theta}$: $\\cos\\theta=\\frac{z^2+1}{2z}$, $d\\theta=\\frac{dz}{iz}$ → $\\oint\\frac{z^2+1}{2iz(2z+1)(z+2)}\\,dz$. 단위원 안의 극점은 $0$ 과 $-\\frac12$.",
   "ans": "$-\\dfrac\\pi3$",
   "sol": [
    "$\\frac{(z^2+1)/(2z)}{5+2(z+z^{-1})}\\cdot\\frac{dz}{iz}=\\frac{z^2+1}{2iz(2z^2+5z+2)}\\,dz=\\frac{z^2+1}{2iz(2z+1)(z+2)}\\,dz$",
    "$\\operatorname{Res}(0)=\\frac{1}{2i\\cdot1\\cdot2}=\\frac{1}{4i}$, $\\ \\operatorname{Res}\\left(-\\frac12\\right)=\\frac{5/4}{2i\\cdot\\left(-\\frac12\\right)\\cdot2\\cdot\\frac32}=-\\frac{5}{12i}$",
    "$2\\pi i\\left(\\frac{1}{4i}-\\frac{5}{12i}\\right)=2\\pi\\cdot\\left(-\\frac16\\right)=-\\frac\\pi3$"
   ]
  },
  {
   "id": "F3-120",
   "lv": 3,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 연습문제 유형 · 새 문제",
   "q": "유수 정리를 이용해 $\\displaystyle\\int_{-\\infty}^{\\infty}\\frac{dx}{(x^2+1)^3}$ 을 구하시오.",
   "hint": "상반평면의 극점 $z=i$ 는 3차. $\\operatorname{Res}=\\frac{1}{2!}\\lim_{z\\to i}\\frac{d^2}{dz^2}(z+i)^{-3}$.",
   "ans": "$\\dfrac{3\\pi}{8}$",
   "sol": [
    "$f(z)=\\frac{1}{(z-i)^3(z+i)^3}$, $\\ \\frac{d^2}{dz^2}(z+i)^{-3}=12(z+i)^{-5}$",
    "$\\operatorname{Res}(f,i)=\\frac12\\cdot\\frac{12}{(2i)^5}=\\frac{6}{32i}=\\frac{3}{16i}$",
    "$\\int_{-\\infty}^\\infty\\frac{dx}{(x^2+1)^3}=2\\pi i\\cdot\\frac{3}{16i}=\\frac{3\\pi}{8}$"
   ]
  },
  {
   "id": "F4-01",
   "lv": 4,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 · 옛 개념 정리 실전 1번",
   "q": "구간 $0 \\lt  x \\lt  \\pi$에서 $f(x) = x(\\pi - x)$를 푸리에 사인 급수(FSS)로 전개하고, 이를 이용하여 $\\displaystyle\\sum_{k=0}^\\infty \\frac{(-1)^k}{(2k+1)^3}$의 값을 구하시오.",
   "hint": "기함수로 확장해 $b_n=\\frac2\\pi\\int_0^\\pi x(\\pi-x)\\sin nx\\,dx$ 를 구하고, 급수에 $x=\\frac\\pi2$ 를 넣어요.",
   "ans": "$x(\\pi-x)=\\frac8\\pi\\sum_{k=0}^\\infty\\frac{\\sin(2k+1)x}{(2k+1)^3}$, $\\ \\sum_{k=0}^\\infty\\frac{(-1)^k}{(2k+1)^3}=\\dfrac{\\pi^3}{32}$",
   "sol": [
    "$b_n = \\frac{2}{\\pi}\\int_0^\\pi (x\\pi - x^2)\\sin(nx)\\,dx = \\frac{4}{\\pi n^3}\\big(1 - (-1)^n\\big)$.",
    "홀수항($n=2k+1$)만 남으므로 $x(\\pi-x) = \\frac{8}{\\pi}\\sum_{k=0}^\\infty \\frac{\\sin((2k+1)x)}{(2k+1)^3}$.",
    "$x = \\frac{\\pi}{2}$를 대입하면 $\\frac{\\pi^2}{4} = \\frac{8}{\\pi}\\sum_{k=0}^\\infty \\frac{(-1)^k}{(2k+1)^3} \\implies \\mathbf{\\frac{\\pi^3}{32}}$."
   ]
  },
  {
   "id": "F4-02",
   "lv": 4,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.4 · 옛 기말 문제 은행 b15-3",
   "q": "Zill 교재의 푸리에 변환 $\\mathcal{F}\\{f(x)\\} = \\int_{-\\infty}^{\\infty} f(x)e^{i\\alpha x}\\,dx$ 정의 아래에서, $f(x) \\to 0$ ($|x|\\to\\infty$)일 때 $\\mathcal{F}\\{f'(x)\\}$ 를 $\\mathcal{F}\\{f(x)\\}$ 로 나타내시오.",
   "hint": "$\\int f'(x)e^{i\\alpha x}dx$ 를 부분적분해요. 경계항은 $f\\to0$ 이라 사라져요.",
   "ans": "$\\mathcal F\\{f'(x)\\}=-i\\alpha\\,\\mathcal F\\{f(x)\\}$",
   "sol": [
    "부분적분을 적용하면",
    "$$\\mathcal{F}\\{f'(x)\\} = \\int_{-\\infty}^{\\infty} f'(x)e^{i\\alpha x}\\,dx = \\Big[f(x)e^{i\\alpha x}\\Big]_{-\\infty}^{\\infty} - i\\alpha\\int_{-\\infty}^{\\infty} f(x)e^{i\\alpha x}\\,dx = -i\\alpha\\mathcal{F}\\{f(x)\\}$$",
    "핵심: 정의식에 $e^{+i\\alpha x}$ 를 쓰므로 미분 시 $-i\\alpha$ 가 곱해집니다."
   ]
  },
  {
   "id": "F4-03",
   "lv": 4,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "수업 15.4 연산 성질 · 새 문제",
   "q": "$\\mathcal F\\{e^{-|x|}\\}=\\dfrac{2}{1+\\alpha^2}$ (교재 정의 $\\mathcal F\\{f\\}=\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}dx$) 와 미분 성질 $\\mathcal F\\{f'(x)\\}=-i\\alpha F(\\alpha)$ 를 이용해 $g(x)=\\begin{cases}e^{-x},&amp;x>0\\\\-e^{x},&amp;x\\lt 0\\end{cases}$ 의 푸리에 변환을 구하고, 정의대로 직접 적분한 결과와 비교하시오.",
   "hint": "$\\dfrac{d}{dx}e^{-|x|}$ 를 $x>0$, $x\\lt 0$ 으로 나눠 구하면 $-g(x)$ 예요. 직접 적분은 $\\int_0^\\infty e^{-x}e^{i\\alpha x}dx-\\int_{-\\infty}^0e^{x}e^{i\\alpha x}dx$.",
   "ans": "$\\mathcal F\\{g\\}=\\dfrac{2i\\alpha}{1+\\alpha^2}$",
   "sol": [
    "$f(x)=e^{-|x|}$ 이면 $f'(x)=-e^{-x}\\ (x>0)$, $\\ e^{x}\\ (x\\lt 0)$ → $f'=-g$",
    "성질: $\\mathcal F\\{g\\}=-\\mathcal F\\{f'\\}=i\\alpha\\cdot\\frac{2}{1+\\alpha^2}=\\frac{2i\\alpha}{1+\\alpha^2}$",
    "직접: $\\int_0^\\infty e^{-(1-i\\alpha)x}dx-\\int_{-\\infty}^0e^{(1+i\\alpha)x}dx=\\frac{1}{1-i\\alpha}-\\frac{1}{1+i\\alpha}=\\frac{2i\\alpha}{1+\\alpha^2}$ — 같아요.",
    "$g$ 는 기함수라 변환이 순허수로 나와요."
   ]
  },
  {
   "id": "F4-04",
   "lv": 4,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 · 옛 개념 정리 실전 4번",
   "q": "반시계 방향 원 $C: |z| = 3$에 대하여 $\\displaystyle\\oint_C \\frac{\\sin(\\pi z)}{(z-1)^2(z-2)}\\,dz$의 값을 구하시오.",
   "hint": "$z=1$ (2차)과 $z=2$ (1차)가 모두 원 안에 있어요. 두 점의 유수(또는 두 코시 적분 공식)를 따로 구해 더해요.",
   "ans": "$2\\pi^2 i$",
   "sol": [
    "$z=1$(2차 극점)과 $z=2$(단순극점) 모두 $|z|=3$ 내부에 위치.",
    "① $z=1$ 유수: $\\lim_{z\\to 1}\\frac{d}{dz}\\left[\\frac{\\sin(\\pi z)}{z-2}\\right] = \\left.\\frac{\\pi\\cos(\\pi z)(z-2) - \\sin(\\pi z)}{(z-2)^2}\\right|_{z=1} = \\frac{(-\\pi)(-1) - 0}{1} = \\pi$.",
    "② $z=2$ 유수: $\\frac{\\sin(2\\pi)}{(2-1)^2} = 0$.",
    "따라서 $2\\pi i(\\pi + 0) = \\mathbf{2\\pi^2 i}$."
   ]
  },
  {
   "id": "F4-05",
   "lv": 4,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 · 옛 개념 정리 실전 5번",
   "q": "원점 중심 단위원 $C: |z| = 1$ (반시계 방향)에 대하여 $\\displaystyle\\oint_C z^2 \\sin\\left(\\frac{1}{z}\\right)\\,dz$의 값을 구하시오.",
   "hint": "$z=0$ 은 본질적 특이점이라 유수 공식을 못 써요. $\\sin\\frac1z$ 를 급수로 펼쳐 $\\frac1z$ 의 계수를 찾아요.",
   "ans": "$-\\dfrac{\\pi i}{3}$",
   "sol": [
    "$\\sin(1/z) = \\frac{1}{z} - \\frac{1}{3!z^3} + \\frac{1}{5!z^5} - \\cdots$ 이므로,",
    "$z^2\\sin(1/z) = z - \\frac{1}{6z} + \\frac{1}{120z^3} - \\cdots$.",
    "$z=0$에서의 유수($1/z$의 계수 $a_{-1}$)는 $-\\frac{1}{6}$이므로 적분값은 $2\\pi i\\left(-\\frac{1}{6}\\right) = \\mathbf{-\\frac{\\pi i}{3}}$."
   ]
  },
  {
   "id": "F4-06",
   "lv": 4,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 · 옛 개념 정리 실전 6번",
   "q": "정적분 $\\displaystyle\\int_0^{2\\pi} \\frac{d\\theta}{5 + 3\\cos\\theta}$의 값을 복소적분을 이용하여 구하시오.",
   "hint": "$z=e^{i\\theta}$ 로 두면 $\\cos\\theta=\\frac{z+z^{-1}}2$, $d\\theta=\\frac{dz}{iz}$ 예요. 단위원 안의 극점만 골라요.",
   "ans": "$\\dfrac\\pi2$",
   "sol": [
    "$\\cos\\theta = \\frac{z+z^{-1}}{2}$, $d\\theta = \\frac{dz}{iz}$ 대입 시 $\\oint_{|z|=1} \\frac{2}{i(3z^2 + 10z + 3)}\\,dz = \\frac{2}{i}\\oint_{|z|=1} \\frac{dz}{(3z+1)(z+3)}$.",
    "단위원 내부 극점은 $z = -\\frac{1}{3}$뿐이므로 $\\text{Res} = \\frac{1}{3(-1/3 + 3)} = \\frac{1}{8}$.",
    "따라서 $\\frac{2}{i} \\cdot 2\\pi i \\cdot \\frac{1}{8} = \\mathbf{\\frac{\\pi}{2}}$."
   ]
  },
  {
   "id": "F4-07",
   "lv": 4,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 · 옛 기말 문제 은행 b19-3 · 숫자 바꾼 문제",
   "q": "유수 정리를 이용하여 $\\int_0^{\\infty} \\frac{dx}{x^4 + 4}$ 의 값을 구하시오.",
   "hint": "$\\int_{-\\infty}^\\infty$ 를 상반평면 반원 경로로 구한 뒤 우함수라서 반으로 나눠요. $z^4=-4$ 의 근은 $\\pm1\\pm i$ 이고, 상반평면 극점은 $1+i,\\ -1+i$ 예요.",
   "ans": "$\\dfrac{\\pi}{8}$",
   "sol": [
    "$f(z) = \\frac{1}{z^4 + 4}$ 의 상반평면($\\text{Im}\\,z > 0$) 극점은 $z_1 = 1+i$ 와 $z_2 = -1+i$ 입니다.",
    "단순극점이므로 $\\text{Res}(f, z_k) = \\frac{1}{4z_k^3}$. $(1+i)^3=-2+2i$ 이라 $\\text{Res}(f,1+i)=\\frac{1}{4(-2+2i)}=-\\frac{1+i}{16}$.",
    "$(-1+i)^3=2+2i$ 이라 $\\text{Res}(f,-1+i)=\\frac{1}{4(2+2i)}=\\frac{1-i}{16}$.",
    "두 유수의 합은 $-\\frac{i}{8}$ 이므로 $\\int_{-\\infty}^{\\infty}\\frac{dx}{x^4+4} = 2\\pi i \\cdot \\left(-\\frac{i}{8}\\right) = \\frac{\\pi}{4}$, 따라서 $\\int_0^{\\infty}\\frac{dx}{x^4+4} = \\frac{\\pi}{8}$ 입니다."
   ]
  },
  {
   "id": "F4-08",
   "lv": 4,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 · 옛 개념 정리 예상 문제 19-2 · 숫자 바꾼 문제",
   "q": "우회 경로(Indented contour)를 이용하여 다음 코시 주값(Cauchy Principal Value)을 구하시오.<br> $$\\text{P.V.} \\int_{-\\infty}^{\\infty} \\frac{\\sin x}{x(x^2 - 4x + 5)}\\,dx$$",
   "hint": "$g(z)=\\frac{e^{iz}}{z(z^2-4z+5)}$ 로 두고, 상반평면 극점 $2+i$ 는 $2\\pi i\\operatorname{Res}$, 실축 위 극점 $0$ 은 $\\pi i\\operatorname{Res}$ 로 더한 뒤 허수부를 취해요.",
   "ans": "$\\dfrac{\\pi}{5}\\left\\{1+e^{-1}(2\\sin2-\\cos2)\\right\\}$",
   "sol": [
    "복소함수 $g(z) = \\frac{e^{iz}}{z(z^2 - 4z + 5)} = \\frac{e^{iz}}{z(z - (2+i))(z - (2-i))}$로 둡니다.",
    "① 상반평면($\\text{Im}\\,z > 0$) 내부 극점: $z = 2+i$.",
    "$\\text{Res}(g, 2+i) = \\frac{e^{i(2+i)}}{(2+i)(2i)} = \\frac{e^{-1+2i}}{-2+4i} = -\\frac{(1+2i)e^{-1+2i}}{10}$.",
    "② 실축 위 단순극점: $z = 0$.",
    "$\\text{Res}(g, 0) = \\frac{e^0}{5} = \\frac{1}{5}$.",
    "③ 주값 공식 적용: $\\text{P.V.}\\int_{-\\infty}^\\infty g(x)\\,dx = 2\\pi i\\,\\text{Res}(g, 2+i) + \\pi i\\,\\text{Res}(g, 0)$",
    "$= -\\frac{\\pi i}{5}(1+2i)e^{-1}(\\cos 2 + i\\sin 2) + \\frac{\\pi i}{5}$.",
    "$(1+2i)(\\cos2+i\\sin2)$ 의 실수부가 $\\cos2-2\\sin2$ 이므로 양변의 허수부($\\text{Im}$)를 취하면: $\\mathbf{\\frac{\\pi}{5}\\big\\{1 + e^{-1}(2\\sin 2 - \\cos 2)\\big\\}}$."
   ]
  },
  {
   "id": "F4-09",
   "lv": 4,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 심화 · 새 문제",
   "q": "$\\left\\{1,\\ x-\\tfrac12,\\ x^2+ax+b\\right\\}$ 가 구간 $[0,1]$ 에서 직교집합이 되도록 상수 $a,\\ b$ 를 정하고, 세 번째 함수의 노름을 구하시오.",
   "hint": "$(1,\\ x^2+ax+b)=0$ 과 $(x-\\frac12,\\ x^2+ax+b)=0$ 두 식을 연립해요. 앞의 두 함수는 이미 직교해요.",
   "ans": "$a=-1,\\ b=\\dfrac16$, $\\ \\left\\|x^2-x+\\dfrac16\\right\\|=\\dfrac{\\sqrt5}{30}$",
   "sol": [
    "$\\int_0^1(x^2+ax+b)dx=\\frac13+\\frac a2+b=0$",
    "$\\int_0^1\\left(x-\\frac12\\right)(x^2+ax+b)dx=\\frac1{12}+\\frac a{12}=0$ → $a=-1$, $b=\\frac16$",
    "$\\int_0^1\\left(x^2-x+\\frac16\\right)^2dx=\\frac1{180}$ → 노름 $\\frac{1}{6\\sqrt5}=\\frac{\\sqrt5}{30}$"
   ]
  },
  {
   "id": "F4-10",
   "lv": 4,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "수업 12.2 예제 1 유형 · 숫자 바꾼 문제",
   "q": "$f(x)=\\begin{cases}-\\pi,&amp;-\\pi\\lt x\\lt 0\\\\\\pi-x,&amp;0\\le x\\lt \\pi\\end{cases}$ 의 푸리에 급수를 구하고, (a) $x=0$ 에서의 수렴값으로 $\\displaystyle\\sum_{k=0}^\\infty\\frac{1}{(2k+1)^2}$ 을, (b) $x=\\dfrac\\pi2$ 를 대입해 $\\displaystyle\\sum_{k=0}^\\infty\\frac{(-1)^k}{2k+1}$ 을 구하시오.",
   "hint": "두 구간으로 나눠 적분해요: $a_n=\\frac1\\pi\\left[\\int_{-\\pi}^0(-\\pi)\\cos nx\\,dx+\\int_0^\\pi(\\pi-x)\\cos nx\\,dx\\right]$. $x=0$ 은 불연속점이라 급수는 $\\frac{f(0+)+f(0-)}{2}$ 로 수렴해요.",
   "ans": "$f(x)\\sim-\\dfrac\\pi4+\\displaystyle\\sum_{n=1}^\\infty\\left[\\frac{1-(-1)^n}{n^2\\pi}\\cos nx+\\frac{2-(-1)^n}{n}\\sin nx\\right]$ $\\quad$ (a) $\\dfrac{\\pi^2}{8}$ $\\quad$ (b) $\\dfrac\\pi4$",
   "sol": [
    "$a_0=\\frac1\\pi\\left(-\\pi^2+\\frac{\\pi^2}{2}\\right)=-\\frac\\pi2$ → 상수항 $-\\frac\\pi4$",
    "$a_n$: 왼쪽 구간의 $\\int_{-\\pi}^0\\cos nx\\,dx=0$ 이라 $\\frac1\\pi\\int_0^\\pi(\\pi-x)\\cos nx\\,dx=\\frac{1-(-1)^n}{n^2\\pi}$",
    "$b_n=\\frac1\\pi\\int_0^\\pi(\\pi-x)\\sin nx\\,dx-\\int_{-\\pi}^0\\sin nx\\,dx=\\frac1n+\\frac{1-(-1)^n}{n}=\\frac{2-(-1)^n}{n}$",
    "(a) $x=0$: $\\frac{-\\pi+\\pi}{2}=0=-\\frac\\pi4+\\frac2\\pi\\sum_{k=0}^\\infty\\frac{1}{(2k+1)^2}$ → $\\sum\\frac{1}{(2k+1)^2}=\\frac{\\pi^2}{8}$",
    "(b) $x=\\frac\\pi2$ (연속, $f=\\frac\\pi2$): 홀수 $n$ 에서 $\\cos\\frac{n\\pi}2=0$, 짝수 $n$ 에서 $\\sin\\frac{n\\pi}2=0$ 이고 홀수 $n$ 의 $b_n=\\frac3n$",
    "$\\frac\\pi2=-\\frac\\pi4+3\\left(1-\\frac13+\\frac15-\\cdots\\right)$ → $\\sum_{k=0}^\\infty\\frac{(-1)^k}{2k+1}=\\frac\\pi4$"
   ]
  },
  {
   "id": "F4-11",
   "lv": 4,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 심화 · 새 문제",
   "q": "$f(x)=|\\sin x|\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하고, $x=\\frac\\pi2$ 를 대입해 $\\displaystyle\\sum_{k=1}^\\infty\\frac{(-1)^{k+1}}{4k^2-1}$ 을 구하시오.",
   "hint": "우함수라 $b_n=0$, $a_n=\\frac2\\pi\\int_0^\\pi\\sin x\\cos nx\\,dx$ (곱을 합으로, $n=1$ 은 따로). 홀수 $n$ 의 계수는 $0$ 이에요.",
   "ans": "$|\\sin x|\\sim\\dfrac2\\pi-\\dfrac4\\pi\\sum_{k=1}^\\infty\\dfrac{\\cos2kx}{4k^2-1}$, $\\ \\sum\\dfrac{(-1)^{k+1}}{4k^2-1}=\\dfrac{\\pi-2}{4}$",
   "sol": [
    "$a_0=\\frac2\\pi\\int_0^\\pi\\sin x\\,dx=\\frac4\\pi$ → 상수항 $\\frac2\\pi$, $\\ a_1=0$",
    "$n\\ge2$: $a_n=-\\frac{2(1+(-1)^n)}{\\pi(n^2-1)}$ → $a_{2k}=-\\frac{4}{\\pi(4k^2-1)}$",
    "$x=\\frac\\pi2$: $1=\\frac2\\pi-\\frac4\\pi\\sum\\frac{(-1)^k}{4k^2-1}$ → $\\sum\\frac{(-1)^{k+1}}{4k^2-1}=\\frac\\pi4\\left(1-\\frac2\\pi\\right)=\\frac{\\pi-2}4$"
   ]
  },
  {
   "id": "F4-12",
   "lv": 4,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "숙제 12.3 #54 유형 · 숫자 바꾼 문제",
   "q": "$f(x)=e^{-x}\\ (0\\lt x\\lt \\pi)$ 를 푸리에 코사인 급수로 전개하시오. 또 이 급수가 (a) 구간 $-\\pi\\lt x\\lt 0$ 에서 나타내는 함수와 (b) $x=0$, $x=\\pi$ 에서 수렴하는 값을 쓰시오.",
   "hint": "$\\int e^{-x}\\cos nx\\,dx=\\frac{e^{-x}(n\\sin nx-\\cos nx)}{1+n^2}$. 코사인 급수는 우함수 확장을 나타내고, 우함수 확장은 $x=0$, $x=\\pm\\pi$ 에서 연속이에요.",
   "ans": "$e^{-x}\\sim\\dfrac{1-e^{-\\pi}}{\\pi}+\\dfrac2\\pi\\displaystyle\\sum_{n=1}^\\infty\\frac{1-(-1)^ne^{-\\pi}}{1+n^2}\\cos nx$ $\\quad$ (a) $e^{x}$ $\\quad$ (b) $x=0$ 에서 $1$, $x=\\pi$ 에서 $e^{-\\pi}$",
   "sol": [
    "$a_0=\\frac2\\pi\\int_0^\\pi e^{-x}\\,dx=\\frac{2(1-e^{-\\pi})}{\\pi}$ → 상수항 $\\frac{1-e^{-\\pi}}{\\pi}$",
    "$a_n=\\frac2\\pi\\left[\\frac{e^{-x}(n\\sin nx-\\cos nx)}{1+n^2}\\right]_0^\\pi=\\frac{2\\left(1-(-1)^ne^{-\\pi}\\right)}{\\pi(1+n^2)}$",
    "(a) 우함수 확장: $-\\pi\\lt x\\lt 0$ 에서 $f(x)=f(-x)=e^{x}$",
    "(b) 우함수 확장 $e^{-|x|}$ 는 $x=0$ 과 $x=\\pm\\pi$ 에서 연속 → $e^0=1$, $e^{-\\pi}$"
   ]
  },
  {
   "id": "F4-13",
   "lv": 4,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 심화 · 새 문제",
   "q": "$f(x)=e^x\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수의 코사인 계수 $a_n$ 을 구하고, 급수가 $x=\\pi$ 에서 수렴하는 값을 이용해 $\\displaystyle\\sum_{n=1}^\\infty\\frac{1}{n^2+1}$ 을 구하시오.",
   "hint": "$\\int e^x\\cos nx\\,dx$ 는 부분적분을 두 번 하면 원래 적분이 다시 나와요. $x=\\pi$ 는 불연속점이라 $\\frac{e^\\pi+e^{-\\pi}}2=\\cosh\\pi$ 로 수렴하고, 사인 항은 $0$ 이에요.",
   "ans": "$a_n=\\dfrac{2(-1)^n\\sinh\\pi}{\\pi(n^2+1)}$, $\\ \\sum\\dfrac1{n^2+1}=\\dfrac{\\pi\\coth\\pi-1}{2}$",
   "sol": [
    "$a_0=\\frac1\\pi\\int_{-\\pi}^\\pi e^xdx=\\frac{2\\sinh\\pi}\\pi$ → 상수항 $\\frac{\\sinh\\pi}\\pi$, $\\ a_n=\\frac{2(-1)^n\\sinh\\pi}{\\pi(n^2+1)}$",
    "$x=\\pi$: $\\cosh\\pi=\\frac{\\sinh\\pi}\\pi+\\sum\\frac{2(-1)^n\\sinh\\pi}{\\pi(n^2+1)}(-1)^n=\\frac{\\sinh\\pi}{\\pi}\\left(1+2\\sum\\frac1{n^2+1}\\right)$",
    "$\\sum_{n=1}^\\infty\\frac1{n^2+1}=\\frac12\\left(\\frac{\\pi\\cosh\\pi}{\\sinh\\pi}-1\\right)=\\frac{\\pi\\coth\\pi-1}2$"
   ]
  },
  {
   "id": "F4-14",
   "lv": 4,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 심화 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;|x|\\lt 1\\\\0,&amp;|x|>1\\end{cases}$ 의 푸리에 적분 표현을 이용해 (a) $\\displaystyle\\int_0^\\infty\\frac{\\sin\\alpha}{\\alpha}\\,d\\alpha$ 와 (b) $\\displaystyle\\int_0^\\infty\\frac{\\sin\\alpha\\cos\\alpha}{\\alpha}\\,d\\alpha$ 를 구하시오.",
   "hint": "$f(x)=\\frac2\\pi\\int_0^\\infty\\frac{\\sin\\alpha\\cos\\alpha x}{\\alpha}d\\alpha$. (a) 는 연속점 $x=0$, (b) 는 불연속점 $x=1$ 에서의 값을 써요.",
   "ans": "(a) $\\dfrac\\pi2$ $\\quad$ (b) $\\dfrac\\pi4$",
   "sol": [
    "$A(\\alpha)=\\int_{-1}^1\\cos\\alpha x\\,dx=\\frac{2\\sin\\alpha}\\alpha$ → $f(x)=\\frac2\\pi\\int_0^\\infty\\frac{\\sin\\alpha\\cos\\alpha x}{\\alpha}d\\alpha$",
    "(a) $x=0$: $1=\\frac2\\pi\\int_0^\\infty\\frac{\\sin\\alpha}\\alpha d\\alpha$ → $\\frac\\pi2$",
    "(b) $x=1$: 평균 $\\frac12=\\frac2\\pi\\int_0^\\infty\\frac{\\sin\\alpha\\cos\\alpha}\\alpha d\\alpha$ → $\\frac\\pi4$"
   ]
  },
  {
   "id": "F4-15",
   "lv": 4,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 심화 · 새 문제",
   "q": "$f(x)=\\begin{cases}\\cos x,&amp;|x|\\lt \\frac\\pi2\\\\0,&amp;|x|>\\frac\\pi2\\end{cases}$ 의 푸리에 적분 표현을 구하고, 이를 이용해 $\\displaystyle\\int_0^\\infty\\frac{\\cos(\\alpha\\pi/2)}{1-\\alpha^2}\\,d\\alpha$ 를 구하시오.",
   "hint": "우함수라 $A(\\alpha)=2\\int_0^{\\pi/2}\\cos x\\cos\\alpha x\\,dx$, 곱을 합으로 바꿔요. $f$ 는 $x=0$ 에서 연속이고 $f(0)=1$.",
   "ans": "$f(x)=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\cos(\\alpha\\pi/2)}{1-\\alpha^2}\\cos\\alpha x\\,d\\alpha$, $\\ $ 적분값 $\\dfrac\\pi2$",
   "sol": [
    "$A(\\alpha)=\\int_0^{\\pi/2}[\\cos(1-\\alpha)x+\\cos(1+\\alpha)x]dx=\\frac{\\cos(\\alpha\\pi/2)}{1-\\alpha}+\\frac{\\cos(\\alpha\\pi/2)}{1+\\alpha}=\\frac{2\\cos(\\alpha\\pi/2)}{1-\\alpha^2}$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty A(\\alpha)\\cos\\alpha x\\,d\\alpha$ ($\\alpha=1$ 은 제거가능한 점)",
    "$x=0$: $1=\\frac2\\pi\\int_0^\\infty\\frac{\\cos(\\alpha\\pi/2)}{1-\\alpha^2}d\\alpha$ → $\\frac\\pi2$"
   ]
  },
  {
   "id": "F4-16",
   "lv": 4,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "수업 15.4 연산 성질 · 새 문제",
   "q": "$\\mathcal F\\left\\{\\dfrac{1}{1+x^2}\\right\\}=\\pi e^{-|\\alpha|}$ (교재 정의 $\\mathcal F\\{f\\}=\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}dx$) 와 미분 성질 $\\mathcal F\\{f'(x)\\}=-i\\alpha F(\\alpha)$ 를 이용해 $\\mathcal F\\left\\{\\dfrac{x}{(1+x^2)^2}\\right\\}$ 를 구하시오.",
   "hint": "$\\dfrac{d}{dx}\\dfrac{1}{1+x^2}=-\\dfrac{2x}{(1+x^2)^2}$ 이므로 구하는 함수는 $-\\frac12f'(x)$ 예요.",
   "ans": "$\\mathcal F\\left\\{\\dfrac{x}{(1+x^2)^2}\\right\\}=\\dfrac{i\\pi\\alpha}{2}e^{-|\\alpha|}$",
   "sol": [
    "$f(x)=\\frac{1}{1+x^2}$, $\\ f'(x)=-\\frac{2x}{(1+x^2)^2}$ → $\\frac{x}{(1+x^2)^2}=-\\frac12f'(x)$",
    "$\\mathcal F\\{f'\\}=-i\\alpha\\cdot\\pi e^{-|\\alpha|}$",
    "$\\mathcal F\\left\\{\\frac{x}{(1+x^2)^2}\\right\\}=-\\frac12\\left(-i\\alpha\\pi e^{-|\\alpha|}\\right)=\\frac{i\\pi\\alpha}{2}e^{-|\\alpha|}$ (기함수라 순허수)"
   ]
  },
  {
   "id": "F4-17",
   "lv": 4,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 심화 · 새 문제",
   "q": "$\\omega=\\cos\\frac{2\\pi}5+i\\sin\\frac{2\\pi}5$ 일 때 (a) $1+\\omega+\\omega^2+\\omega^3+\\omega^4$ 과 (b) $(1-\\omega)(1-\\omega^2)(1-\\omega^3)(1-\\omega^4)$ 을 구하시오.",
   "hint": "$1,\\omega,\\dots,\\omega^4$ 는 $z^5=1$ 의 다섯 근이에요. $z^5-1=(z-1)(z^4+z^3+z^2+z+1)$ 을 이용해요.",
   "ans": "(a) $0$ $\\quad$ (b) $5$",
   "sol": [
    "(a) $\\omega^5=1,\\ \\omega\\ne1$ → $(\\omega-1)(1+\\omega+\\cdots+\\omega^4)=\\omega^5-1=0$ → $0$",
    "(b) $\\omega,\\dots,\\omega^4$ 는 $z^4+z^3+z^2+z+1=0$ 의 네 근 → $z^4+z^3+z^2+z+1=\\prod_{k=1}^4(z-\\omega^k)$",
    "$z=1$ 대입: $\\prod_{k=1}^4(1-\\omega^k)=5$"
   ]
  },
  {
   "id": "F4-18",
   "lv": 4,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 심화 · 새 문제",
   "q": "$f(z)=(x^2+axy+by^2)+i(cx^2+dxy+y^2)$ 이 모든 점에서 해석적이 되도록 실수 $a,b,c,d$ 를 정하고, $f(z)$ 와 $f'(z)$ 를 $z$ 의 식으로 나타내시오.",
   "hint": "$u_x=v_y$, $u_y=-v_x$ 가 모든 $(x,y)$ 에서 성립하려면 $x$ 의 계수와 $y$ 의 계수가 각각 같아야 해요.",
   "ans": "$a=2,\\ b=-1,\\ c=-1,\\ d=2$, $\\ f(z)=(1-i)z^2$, $\\ f'(z)=2(1-i)z$",
   "sol": [
    "$u_x=2x+ay=v_y=dx+2y$ → $d=2,\\ a=2$",
    "$u_y=ax+2by=-v_x=-2cx-dy$ → $a=-2c,\\ 2b=-d$ → $c=-1,\\ b=-1$",
    "$f=(x^2+2xy-y^2)+i(-x^2+2xy+y^2)=(1-i)(x+iy)^2=(1-i)z^2$, $\\ f'(z)=2(1-i)z$"
   ]
  },
  {
   "id": "F4-19",
   "lv": 4,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 심화 · 새 문제",
   "q": "$u(x,y)=e^{kx}\\cos2y$ 가 조화함수가 되는 실수 $k$ 를 모두 구하고, $k=2$ 일 때 $f(0)=1$ 인 해석함수 $f=u+iv$ 를 $z$ 의 식으로 나타내시오.",
   "hint": "$u_{xx}+u_{yy}=(k^2-4)e^{kx}\\cos2y$. $k=2$ 이면 $v_y=u_x$ 를 적분해 $v$ 를 구해요.",
   "ans": "$k=\\pm2$, $\\ f(z)=e^{2z}$",
   "sol": [
    "$u_{xx}+u_{yy}=(k^2-4)e^{kx}\\cos2y=0$ → $k=\\pm2$",
    "$k=2$: $v=\\int2e^{2x}\\cos2y\\,dy=e^{2x}\\sin2y+h(x)$, $\\ v_x=2e^{2x}\\sin2y+h'=-u_y=2e^{2x}\\sin2y$ → $h$ 상수",
    "$f=e^{2x}(\\cos2y+i\\sin2y)+ih=e^{2z}+ih$, $\\ f(0)=1$ → $h=0$, $f(z)=e^{2z}$"
   ]
  },
  {
   "id": "F4-20",
   "lv": 4,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "수업 17.5 복습문제 유형 · 숫자 바꾼 문제",
   "q": "$f(z)=4x^2y^3-6ix^3y^2$ 이 미분가능한 점을 모두 구하고, 그 점에서 $f'(z)$ 의 값을 구하시오. 또 $f$ 가 해석적인 점이 있는지 판단하시오.",
   "hint": "$u=4x^2y^3$, $v=-6x^3y^2$ 로 코시-리만 방정식 두 개를 인수분해해요. 해석적이려면 그 점의 근방 전체에서 미분가능해야 해요.",
   "ans": "좌표축 위의 점 ($x=0$ 또는 $y=0$) 에서만 미분가능하고 거기서 $f'(z)=0$; 해석적인 점은 없음",
   "sol": [
    "$u_x=8xy^3$, $v_y=-12x^3y$ → $u_x=v_y$: $8xy^3+12x^3y=4xy(2y^2+3x^2)=0$",
    "$u_y=12x^2y^2$, $-v_x=18x^2y^2$ → $u_y=-v_x$: $6x^2y^2=0$",
    "$2y^2+3x^2=0$ 은 원점뿐이므로 두 식 모두 $xy=0$, 곧 $x$ 축과 $y$ 축 위의 점이에요. 편도함수가 연속이므로 거기서 미분가능해요.",
    "그 점에서 $f'=u_x+iv_x=8xy^3-18ix^2y^2=0$. 좌표축 위 어느 점의 근방에도 미분불가능한 점이 있으므로 해석적인 점은 없어요."
   ]
  },
  {
   "id": "F4-21",
   "lv": 4,
   "ch": 17,
   "sec": "17.7",
   "type": "17-trans",
   "src": "Zill 17.7 심화 · 새 문제",
   "q": "복소수 범위에서 방정식 $\\cos z=\\sin z$ 의 해를 모두 구하고, 해가 모두 실수임을 보이시오.",
   "hint": "$\\cos z=\\frac{e^{iz}+e^{-iz}}2$, $\\sin z=\\frac{e^{iz}-e^{-iz}}{2i}$ 를 넣고 $e^{2iz}$ 에 관한 식으로 정리해요.",
   "ans": "$z=\\dfrac\\pi4+n\\pi\\ (n\\in\\mathbb Z)$ — 모두 실수",
   "sol": [
    "$i(e^{iz}+e^{-iz})=e^{iz}-e^{-iz}$ → $(1-i)e^{iz}=(1+i)e^{-iz}$ → $e^{2iz}=\\frac{1+i}{1-i}=i$",
    "$2iz=\\ln i=i\\left(\\frac\\pi2+2n\\pi\\right)$ → $z=\\frac\\pi4+n\\pi$",
    "$\\ln i$ 의 실수부가 $\\ln|i|=0$ 이라 $z$ 의 허수부도 $0$ → 모든 해가 실수"
   ]
  },
  {
   "id": "F4-22",
   "lv": 4,
   "ch": 17,
   "sec": "17.8",
   "type": "17-trans",
   "src": "Zill 17.8 심화 · 새 문제",
   "q": "공식 $\\tan^{-1}z=\\dfrac i2\\ln\\dfrac{i+z}{i-z}$ 를 이용해 $\\tan w=2i$ 를 만족하는 $w$ 를 모두 구하시오.",
   "hint": "$\\frac{i+2i}{i-2i}=-3$ 이고 $\\ln(-3)=\\ln3+i(\\pi+2n\\pi)$ 예요.",
   "ans": "$w=\\dfrac\\pi2+n\\pi+\\dfrac i2\\ln3\\ \\ (n\\in\\mathbb Z)$",
   "sol": [
    "$w=\\frac i2\\ln\\frac{3i}{-i}=\\frac i2\\ln(-3)=\\frac i2\\left[\\ln3+i(\\pi+2n\\pi)\\right]$",
    "$=-\\frac{\\pi}2-n\\pi+\\frac i2\\ln3$, 정수 $n$ 을 다시 쓰면 $w=\\frac\\pi2+n\\pi+\\frac i2\\ln3$",
    "확인: $\\tan\\left(\\frac\\pi2+iy\\right)=-\\cot(iy)=i\\coth y$, $\\ y=\\frac12\\ln3$ 이면 $\\coth y=\\frac{\\sqrt3+1/\\sqrt3}{\\sqrt3-1/\\sqrt3}=2$"
   ]
  },
  {
   "id": "F4-23",
   "lv": 4,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 심화 (ML 부등식) · 숫자 바꾼 문제",
   "q": "$C$ 가 양의 방향 원 $|z|=3$ 일 때 (a) ML 부등식으로 $\\left|\\displaystyle\\oint_C\\frac{dz}{z^2+4}\\right|$ 의 상계를 구하고, (b) 실제 값을 구하시오.",
   "hint": "$|z|=3$ 위에서 $|z^2+4|\\ge|z|^2-4=5$, 원의 길이 $L=6\\pi$. (b) 는 부분분수로 두 특이점 $\\pm2i$ 둘레의 적분을 더해요.",
   "ans": "(a) $\\dfrac{6\\pi}5$ 이하 $\\quad$ (b) $0$",
   "sol": [
    "(a) $\\left|\\frac1{z^2+4}\\right|\\le\\frac15=M$, $L=6\\pi$ → $\\left|\\oint\\right|\\le ML=\\frac{6\\pi}5$",
    "(b) $\\frac{1}{z^2+4}=\\frac{1}{4i}\\left(\\frac{1}{z-2i}-\\frac{1}{z+2i}\\right)$, 두 점 모두 원 안 → $\\frac{1}{4i}(2\\pi i-2\\pi i)=0$ (상계 $\\frac{6\\pi}5$ 안에 있어요)"
   ]
  },
  {
   "id": "F4-24",
   "lv": 4,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 심화 · 새 문제",
   "q": "$\\displaystyle\\int_C\\frac{dz}{z}$ 를 (a) $C_1$: 단위원의 위쪽 반 ($1$ 에서 $-1$ 로), (b) $C_2$: 단위원의 아래쪽 반 ($1$ 에서 $-1$ 로) 따라 각각 구하고, 두 값이 다른 이유를 쓰시오.",
   "hint": "$z=e^{it}$ 이면 $\\frac{dz}{z}=i\\,dt$. 위쪽은 $t:0\\to\\pi$, 아래쪽은 $t:0\\to-\\pi$.",
   "ans": "(a) $\\pi i$ $\\quad$ (b) $-\\pi i$ — $\\frac1z$ 는 원점을 둘러싼 영역(단순연결이 아님)에서만 해석적이라 경로 무관성이 성립하지 않아요",
   "sol": [
    "(a) $\\int_0^\\pi i\\,dt=\\pi i$, $\\ $ (b) $\\int_0^{-\\pi}i\\,dt=-\\pi i$",
    "두 경로를 이으면 원점을 감는 닫힌 경로이고 $\\oint\\frac{dz}z=2\\pi i\\ne0$. $\\frac1z$ 는 원점에서 해석적이 아니고, 원점을 빼면 영역이 단순연결이 아니라 경로 무관성이 깨져요."
   ]
  },
  {
   "id": "F4-25",
   "lv": 4,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 심화 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{e^{i\\pi z}}{z^2+1}\\,dz$ 를 구하시오.",
   "hint": "$\\frac1{z^2+1}=\\frac1{2i}\\left(\\frac1{z-i}-\\frac1{z+i}\\right)$ 로 나누고 코시 적분 공식을 두 번. $e^{i\\pi(\\pm i)}=e^{\\mp\\pi}$.",
   "ans": "$-2\\pi\\sinh\\pi$",
   "sol": [
    "$\\oint=\\frac1{2i}\\left[2\\pi ie^{i\\pi\\cdot i}-2\\pi ie^{i\\pi(-i)}\\right]=\\pi\\left(e^{-\\pi}-e^{\\pi}\\right)$",
    "$=-2\\pi\\cdot\\frac{e^\\pi-e^{-\\pi}}2=-2\\pi\\sinh\\pi$"
   ]
  },
  {
   "id": "F4-26",
   "lv": 4,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 심화 · 새 문제",
   "q": "양의 방향 원 $|z|=1$ 에 대하여 $\\displaystyle\\oint\\frac{\\sin z}{z^4}\\,dz$ 를 구하시오.",
   "hint": "$\\frac{f(z)}{(z-0)^{3+1}}$ 꼴, $n=3$: $\\oint=\\frac{2\\pi i}{3!}f'''(0)$, $f=\\sin z$.",
   "ans": "$-\\dfrac{\\pi i}3$",
   "sol": [
    "$f(z)=\\sin z$, $\\ f'''(z)=-\\cos z$, $\\ f'''(0)=-1$",
    "$\\oint\\frac{\\sin z}{z^4}dz=\\frac{2\\pi i}{3!}(-1)=-\\frac{\\pi i}3$"
   ]
  },
  {
   "id": "F4-27",
   "lv": 4,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 심화 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{e^z}{z(z-1)^2}\\,dz$ 를 구하시오.",
   "hint": "두 특이점 $0,\\ 1$ 을 각각 작은 원으로 감싸 나눠요. $z=0$ 에는 코시 적분 공식, $z=1$ 에는 $n=1$ 인 도함수 공식.",
   "ans": "$2\\pi i$",
   "sol": [
    "$z=0$ 둘레: $\\oint\\frac{e^z/(z-1)^2}{z}dz=2\\pi i\\cdot\\frac{e^0}{1}=2\\pi i$",
    "$z=1$ 둘레: $\\oint\\frac{e^z/z}{(z-1)^2}dz=2\\pi i\\frac{d}{dz}\\frac{e^z}z\\Big|_{z=1}=2\\pi i\\cdot\\frac{e(1-1)}{1}=0$",
    "합: $2\\pi i+0=2\\pi i$"
   ]
  },
  {
   "id": "F4-28",
   "lv": 4,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 심화 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z^2(1-z)}$ 을 $|z|>1$ 에서 로랑 급수로 전개하고, 이를 이용해 양의 방향 원 $|z|=2$ 위의 $\\displaystyle\\oint f(z)\\,dz$ 를 구하시오.",
   "hint": "$|z|>1$ 이면 $\\frac1{1-z}=-\\frac1z\\cdot\\frac1{1-1/z}$. $|z|=2$ 는 이 고리 안의 닫힌 경로라 $\\oint=2\\pi i\\,a_{-1}$.",
   "ans": "$f(z)=-\\sum_{k=0}^\\infty\\dfrac1{z^{k+3}}$, $\\ \\oint_{|z|=2}f\\,dz=0$",
   "sol": [
    "$f=\\frac1{z^2}\\cdot\\left(-\\frac1z\\right)\\sum_{k=0}^\\infty\\frac1{z^k}=-\\frac1{z^3}-\\frac1{z^4}-\\cdots$",
    "$\\frac1z$ 항이 없으므로 $a_{-1}=0$ → $\\oint_{|z|=2}f\\,dz=0$ (유수 $\\operatorname{Res}(f,0)=1$, $\\operatorname{Res}(f,1)=-1$ 의 합과 같아요)"
   ]
  },
  {
   "id": "F4-29",
   "lv": 4,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 심화 · 새 문제",
   "q": "$f(z)=z\\cos\\dfrac1z$ 의 $0\\lt |z|$ 에서의 로랑 급수를 쓰고, $z=0$ 의 특이점 종류와 양의 방향 원 $|z|=1$ 위의 $\\displaystyle\\oint f(z)\\,dz$ 를 구하시오.",
   "hint": "$\\cos w=1-\\frac{w^2}{2!}+\\frac{w^4}{4!}-\\cdots$ 에 $w=\\frac1z$ 를 넣고 $z$ 를 곱해요.",
   "ans": "$z-\\dfrac{1}{2z}+\\dfrac{1}{24z^3}-\\cdots$, 본질적 특이점, $\\ \\oint=-\\pi i$",
   "sol": [
    "$z\\cos\\frac1z=z\\left(1-\\frac1{2z^2}+\\frac1{24z^4}-\\cdots\\right)=z-\\frac1{2z}+\\frac1{24z^3}-\\cdots$",
    "음의 거듭제곱 항이 끝없이 이어지므로 본질적 특이점",
    "$a_{-1}=-\\frac12$ → $\\oint_{|z|=1}f\\,dz=2\\pi i\\left(-\\frac12\\right)=-\\pi i$"
   ]
  },
  {
   "id": "F4-30",
   "lv": 4,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 심화 · 숫자 바꾼 문제",
   "q": "유수 정리를 이용해 $\\displaystyle\\int_{-\\infty}^\\infty\\frac{x\\sin x}{x^2+4}\\,dx$ 를 구하시오.",
   "hint": "$\\oint\\frac{ze^{iz}}{z^2+4}dz$ 를 상반평면 반원으로 계산하고 허수부를 취해요. 분모·분자 차수 차가 $1$ 뿐이지만 $e^{iz}$ 가 곱해져 있어서 큰 반원 위 적분이 $0$ 으로 가요.",
   "ans": "$\\dfrac{\\pi}{e^2}$",
   "sol": [
    "상반평면 극점 $z=2i$: $\\operatorname{Res}=\\frac{2ie^{-2}}{4i}=\\frac{e^{-2}}2$",
    "$\\int_{-\\infty}^\\infty\\frac{xe^{ix}}{x^2+4}dx=2\\pi i\\cdot\\frac{e^{-2}}2=\\pi ie^{-2}$ ($e^{iz}$ 꼴이고 분모 차수가 $1$ 높아 $R\\to\\infty$ 에서 큰 반원 위 적분은 $0$)",
    "허수부: $\\int_{-\\infty}^\\infty\\frac{x\\sin x}{x^2+4}dx=\\pi e^{-2}$"
   ]
  },
  {
   "id": "F4-31",
   "lv": 4,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 연습문제 유형 · 숫자 바꾼 문제",
   "q": "$\\{\\phi_n(x)\\}$ 가 구간 $[a,b]$ 에서 직교집합일 때, $m\\ne n$ 이고 $a_1,\\ a_2$ 가 실수이면 $\\|a_1\\phi_m+a_2\\phi_n\\|^2=a_1^2\\|\\phi_m\\|^2+a_2^2\\|\\phi_n\\|^2$ 임을 보이고, 이를 이용해 구간 $[0,\\pi]$ 에서 $\\|2\\sin x-3\\sin2x+\\sin3x\\|$ 를 구하시오.",
   "hint": "$\\|f\\|^2=(f,f)$ 를 전개하면 교차항 $2a_1a_2(\\phi_m,\\phi_n)$ 이 직교성으로 사라져요. $\\|\\sin nx\\|^2=\\frac\\pi2$.",
   "ans": "$\\|2\\sin x-3\\sin2x+\\sin3x\\|=\\sqrt{7\\pi}$",
   "sol": [
    "$\\|a_1\\phi_m+a_2\\phi_n\\|^2=\\int_a^b(a_1^2\\phi_m^2+2a_1a_2\\phi_m\\phi_n+a_2^2\\phi_n^2)\\,dx=a_1^2\\|\\phi_m\\|^2+2a_1a_2(\\phi_m,\\phi_n)+a_2^2\\|\\phi_n\\|^2$, 가운데 항은 $0$",
    "$\\{\\sin nx\\}$ 는 $[0,\\pi]$ 에서 직교집합이고 $\\|\\sin nx\\|^2=\\frac\\pi2$. 같은 계산을 세 항에 적용하면 교차항이 모두 $0$",
    "$\\|2\\sin x-3\\sin2x+\\sin3x\\|^2=(4+9+1)\\cdot\\frac\\pi2=7\\pi$ → $\\sqrt{7\\pi}$"
   ]
  },
  {
   "id": "F4-32",
   "lv": 4,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "수업 12.1 직교급수 전개 · 12장 복습문제 3 유형 · 새 문제",
   "q": "$\\left\\{1,\\ x,\\ x^2-\\tfrac13\\right\\}$ 은 구간 $[-1,1]$ 에서 직교집합이다. $f(x)=|x|$ 를 $c_0\\cdot1+c_1x+c_2\\left(x^2-\\tfrac13\\right)$ 꼴로 나타낼 때의 계수 $c_0,\\ c_1,\\ c_2$ 를 직교급수 전개의 계수 공식으로 구하시오.",
   "hint": "$c_n=\\dfrac{(f,\\phi_n)}{\\|\\phi_n\\|^2}$. $|x|$ 는 우함수라 $(|x|,x)=0$ 이고, 나머지는 $2\\int_0^1$ 로 계산해요. $\\left\\|x^2-\\frac13\\right\\|^2=\\frac{8}{45}$.",
   "ans": "$c_0=\\dfrac12$, $\\ c_1=0$, $\\ c_2=\\dfrac{15}{16}$",
   "sol": [
    "$c_0=\\frac{(|x|,1)}{\\|1\\|^2}=\\frac{2\\int_0^1x\\,dx}{2}=\\frac12$, $\\ c_1=\\frac{(|x|,x)}{\\|x\\|^2}=0$ (우함수 × 기함수)",
    "$\\left(|x|,x^2-\\frac13\\right)=2\\int_0^1\\left(x^3-\\frac x3\\right)dx=2\\left(\\frac14-\\frac16\\right)=\\frac16$",
    "$\\left\\|x^2-\\frac13\\right\\|^2=\\int_{-1}^1\\left(x^4-\\frac23x^2+\\frac19\\right)dx=\\frac25-\\frac49+\\frac29=\\frac{8}{45}$ → $c_2=\\frac{1/6}{8/45}=\\frac{15}{16}$"
   ]
  },
  {
   "id": "F4-33",
   "lv": 4,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "수업 12.1 예제 1 유형 · 새 문제",
   "q": "$f_1(x)=1$, $f_2(x)=\\cos x$, $f_3(x)=\\sin x$ 에 대하여 (a) 구간 $[-\\pi,\\pi]$ 에서 $\\{f_1,f_2,f_3\\}$ 가 직교집합임을 보이고, (b) 구간 $[0,\\pi]$ 에서는 직교집합이 아님을 직교하지 않는 쌍과 그 내적을 구해 보이시오.",
   "hint": "세 쌍 $(f_1,f_2)$, $(f_1,f_3)$, $(f_2,f_3)$ 의 내적을 구간마다 계산해요. 직교집합은 모든 쌍이 직교해야 해요.",
   "ans": "(a) 세 내적 모두 $0$ $\\quad$ (b) $(f_1,f_3)=\\displaystyle\\int_0^\\pi\\sin x\\,dx=2\\ne0$ 이라 직교집합이 아님",
   "sol": [
    "(a) $\\int_{-\\pi}^\\pi\\cos x\\,dx=0$, $\\int_{-\\pi}^{\\pi}\\sin x\\,dx=0$, $\\int_{-\\pi}^{\\pi}\\sin x\\cos x\\,dx=0$ → 직교집합",
    "(b) $[0,\\pi]$: $\\int_0^\\pi\\cos x\\,dx=0$, $\\int_0^\\pi\\sin x\\cos x\\,dx=0$ 이지만 $\\int_0^\\pi\\sin x\\,dx=2$",
    "한 쌍이라도 내적이 $0$ 이 아니면 직교집합이 아니에요. 직교성은 구간과 함께 정해져요."
   ]
  },
  {
   "id": "F4-34",
   "lv": 4,
   "ch": 12,
   "sec": "12.1",
   "type": "12-ortho",
   "src": "Zill 12.1 연습문제 유형 · 새 문제",
   "q": "구간 $\\left[0,\\dfrac\\pi2\\right]$ 에서 $\\sin kx$ 와 $\\cos kx$ 가 직교하도록 하는 양수 $k$ 를 모두 구하시오.",
   "hint": "$\\sin kx\\cos kx=\\frac12\\sin2kx$ 를 적분하면 $\\frac{\\sin^2(k\\pi/2)}{2k}$ 가 돼요.",
   "ans": "$k=2,\\ 4,\\ 6,\\dots$ (양의 짝수)",
   "sol": [
    "$\\int_0^{\\pi/2}\\sin kx\\cos kx\\,dx=\\left[\\frac{\\sin^2kx}{2k}\\right]_0^{\\pi/2}=\\frac{\\sin^2\\frac{k\\pi}{2}}{2k}$",
    "$0$ 이 되려면 $\\sin\\frac{k\\pi}2=0$ → $\\frac{k\\pi}{2}=m\\pi$ → $k=2m$ ($m=1,2,\\dots$)"
   ]
  },
  {
   "id": "F4-35",
   "lv": 4,
   "ch": 12,
   "sec": "12.3",
   "type": "12-fs",
   "src": "Zill 12.3 연습문제 유형 · 숫자 바꾼 문제",
   "q": "$f(x)=x^2\\ (0\\lt x\\lt 2)$ 를 주기 $2$ 인 푸리에 급수로 전개하고, 이 급수가 $x=0$ 에서 수렴하는 값을 이용해 $\\displaystyle\\sum_{n=1}^\\infty\\frac{1}{n^2}$ 을 구하시오.",
   "hint": "주기 $2p=2$ 이므로 $p=1$. 한 주기 $(0,2)$ 에서 적분해요: $a_n=\\int_0^{2}x^2\\cos n\\pi x\\,dx$, $b_n=\\int_0^{2}x^2\\sin n\\pi x\\,dx$. $x=0$ 은 주기 확장의 불연속점이에요.",
   "ans": "$f(x)\\sim\\dfrac{4}{3}+\\displaystyle\\sum_{n=1}^\\infty\\left(\\frac{4}{n^2\\pi^2}\\cos n\\pi x-\\frac{4}{n\\pi}\\sin n\\pi x\\right)$, $\\ \\displaystyle\\sum_{n=1}^\\infty\\frac1{n^2}=\\frac{\\pi^2}{6}$",
   "sol": [
    "$a_0=\\int_0^{2}x^2\\,dx=\\frac{8}{3}$ → 상수항 $\\frac{4}{3}$",
    "$a_n=\\left[\\frac{2x\\cos n\\pi x}{n^2\\pi^2}\\right]_0^{2}=\\frac{4}{n^2\\pi^2}$, $\\ b_n=\\left[-\\frac{x^2\\cos n\\pi x}{n\\pi}\\right]_0^{2}=-\\frac{4}{n\\pi}$ (나머지 경계항은 $0$)",
    "$x=0$: $f(0+)=0$, $f(0-)=f(2-)=4$ → 급수는 $2$ 로 수렴",
    "$2=\\frac{4}{3}+\\frac{4}{\\pi^2}\\sum\\frac{1}{n^2}$ → $\\sum\\frac1{n^2}=\\frac{\\pi^2}{6}$"
   ]
  },
  {
   "id": "F4-36",
   "lv": 4,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "수업 12.2 정의 · 새 문제",
   "q": "$f(x)=\\sin^3x+\\cos^4x\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하시오. (계수 적분을 하지 않고 삼각함수 공식으로 구할 것)",
   "hint": "$\\sin^3x=\\frac{3\\sin x-\\sin3x}{4}$, $\\ \\cos^4x=\\left(\\frac{1+\\cos2x}{2}\\right)^2$ 을 일차 코사인들의 합으로 바꿔요. 유한한 삼각급수는 그 자체가 푸리에 급수예요.",
   "ans": "$f(x)=\\dfrac38+\\dfrac12\\cos2x+\\dfrac18\\cos4x+\\dfrac34\\sin x-\\dfrac14\\sin3x$ $\\ \\left(a_0=\\tfrac34,\\ a_2=\\tfrac12,\\ a_4=\\tfrac18,\\ b_1=\\tfrac34,\\ b_3=-\\tfrac14\\right)$",
   "sol": [
    "$\\sin^3x=\\frac34\\sin x-\\frac14\\sin3x$ (3배각 공식)",
    "$\\cos^4x=\\frac14\\left(1+2\\cos2x+\\cos^22x\\right)=\\frac14+\\frac12\\cos2x+\\frac18(1+\\cos4x)=\\frac38+\\frac12\\cos2x+\\frac18\\cos4x$",
    "직교성 때문에 푸리에 계수는 하나로 정해지므로 위 식의 계수가 곧 푸리에 계수예요. 나머지 $a_n,\\ b_n$ 은 $0$"
   ]
  },
  {
   "id": "F4-37",
   "lv": 4,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "수업 12.2 예제 2 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}1,&amp;|x|\\lt \\frac\\pi2\\\\0,&amp;\\frac\\pi2\\lt |x|\\lt \\pi\\end{cases}$ 의 푸리에 급수를 구하고, $x=\\dfrac\\pi4$ 를 대입해 $1+\\dfrac13-\\dfrac15-\\dfrac17+\\dfrac19+\\dfrac1{11}-\\cdots$ (부호가 $+,+,-,-$ 로 반복)의 값을 구하시오.",
   "hint": "우함수: $a_n=\\frac2\\pi\\int_0^{\\pi/2}\\cos nx\\,dx=\\frac{2}{n\\pi}\\sin\\frac{n\\pi}{2}$. 홀수 $n$ 에서 $\\sin\\frac{n\\pi}2\\cos\\frac{n\\pi}{4}$ 의 부호를 차례로 써 봐요.",
   "ans": "$f(x)\\sim\\dfrac12+\\dfrac2\\pi\\displaystyle\\sum_{n=1}^\\infty\\frac{\\sin\\frac{n\\pi}{2}}{n}\\cos nx$, 합 $\\dfrac{\\sqrt2\\,\\pi}{4}$",
   "sol": [
    "$a_0=\\frac2\\pi\\cdot\\frac\\pi2=1$ → 상수항 $\\frac12$, $\\ a_n=\\frac{2}{n\\pi}\\sin\\frac{n\\pi}{2}$ (짝수 $n$ 은 $0$), $b_n=0$",
    "$x=\\frac\\pi4$ (연속, $f=1$): $1=\\frac12+\\frac2\\pi\\sum_{n\\ \\text{홀수}}\\frac{\\sin\\frac{n\\pi}2\\cos\\frac{n\\pi}{4}}{n}$",
    "$n=1,3,5,7,\\dots$ 에서 $\\sin\\frac{n\\pi}{2}\\cos\\frac{n\\pi}{4}=\\frac{\\sqrt2}{2}\\times(+,+,-,-,\\dots)$ → $\\frac12=\\frac2\\pi\\cdot\\frac{\\sqrt2}{2}S$",
    "$S=1+\\frac13-\\frac15-\\frac17+\\cdots=\\frac{\\pi}{2\\sqrt2}=\\frac{\\sqrt2\\pi}{4}$"
   ]
  },
  {
   "id": "F4-38",
   "lv": 4,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "수업 12.2 예제 2 · 12장 복습문제 6 유형 · 새 문제",
   "q": "$f(x)=x^4-2\\pi^2x^2\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하고, $x=\\pi$ 를 대입해 $\\displaystyle\\sum_{n=1}^\\infty\\frac1{n^4}$ 을 구하시오.",
   "hint": "우함수. $\\int_0^\\pi x^4\\cos nx\\,dx=(-1)^n\\left(\\frac{4\\pi^3}{n^2}-\\frac{24\\pi}{n^4}\\right)$, $\\int_0^\\pi x^2\\cos nx\\,dx=\\frac{2\\pi(-1)^n}{n^2}$ — $\\frac{1}{n^2}$ 항이 서로 지워져요.",
   "ans": "$f(x)\\sim-\\dfrac{7\\pi^4}{15}+48\\displaystyle\\sum_{n=1}^\\infty\\frac{(-1)^{n+1}}{n^4}\\cos nx$, $\\ \\displaystyle\\sum_{n=1}^\\infty\\frac{1}{n^4}=\\frac{\\pi^4}{90}$",
   "sol": [
    "$a_0=\\frac2\\pi\\left(\\frac{\\pi^5}{5}-\\frac{2\\pi^5}{3}\\right)=-\\frac{14\\pi^4}{15}$ → 상수항 $-\\frac{7\\pi^4}{15}$, $\\ b_n=0$",
    "$a_n=\\frac2\\pi(-1)^n\\left[\\frac{4\\pi^3}{n^2}-\\frac{24\\pi}{n^4}-\\frac{4\\pi^3}{n^2}\\right]=\\frac{48(-1)^{n+1}}{n^4}$",
    "$x=\\pi$ (주기 확장이 연속, $f(\\pi)=-\\pi^4$): $-\\pi^4=-\\frac{7\\pi^4}{15}-48\\sum\\frac{1}{n^4}$",
    "$\\sum\\frac{1}{n^4}=\\frac{1}{48}\\cdot\\frac{8\\pi^4}{15}=\\frac{\\pi^4}{90}$"
   ]
  },
  {
   "id": "F4-39",
   "lv": 4,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\sin\\dfrac x2\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하고, $x=\\dfrac\\pi2$ 를 대입해 $\\displaystyle\\sum_{k=0}^\\infty\\frac{(-1)^k(2k+1)}{(4k+1)(4k+3)}$ 의 값을 구하시오.",
   "hint": "기함수. $\\sin\\frac x2\\sin nx=\\frac12\\left[\\cos\\left(n-\\frac12\\right)x-\\cos\\left(n+\\frac12\\right)x\\right]$, $\\ \\sin\\left(n\\mp\\frac12\\right)\\pi=\\mp(-1)^n$. $4n^2-1=(2n-1)(2n+1)$.",
   "ans": "$\\sin\\dfrac x2\\sim\\dfrac8\\pi\\displaystyle\\sum_{n=1}^\\infty\\frac{(-1)^{n+1}n}{4n^2-1}\\sin nx$, 합 $\\dfrac{\\sqrt2\\,\\pi}{16}$",
   "sol": [
    "$b_n=\\frac1\\pi\\left[\\frac{(-1)^{n+1}}{n-\\frac12}+\\frac{(-1)^{n+1}}{n+\\frac12}\\right]=\\frac{8(-1)^{n+1}n}{\\pi(4n^2-1)}$",
    "$x=\\frac\\pi2$ (연속): $\\sin\\frac{n\\pi}{2}$ 는 홀수 $n=2k+1$ 에서 $(-1)^k$ → $\\frac{\\sqrt2}{2}=\\frac8\\pi\\sum_{k=0}^\\infty\\frac{(-1)^k(2k+1)}{4(2k+1)^2-1}$",
    "$4(2k+1)^2-1=(4k+1)(4k+3)$ → 합 $=\\frac{\\sqrt2}{2}\\cdot\\frac\\pi8=\\frac{\\sqrt2\\pi}{16}$"
   ]
  },
  {
   "id": "F4-40",
   "lv": 4,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "수업 12.3 반구간 전개 · 새 문제",
   "q": "$f(x)=\\sin^2x\\ (0\\lt x\\lt \\pi)$ 를 푸리에 사인 급수로 전개하고, $x=\\dfrac\\pi2$ 를 대입해 $\\displaystyle\\sum_{k=0}^\\infty\\frac{(-1)^k}{(2k-1)(2k+1)(2k+3)}$ 의 값을 구하시오.",
   "hint": "$\\sin^2x=\\frac{1-\\cos2x}{2}$, $\\ \\cos2x\\sin nx=\\frac12[\\sin(n+2)x+\\sin(n-2)x]$. 짝수 $n$ 은 $0$, 홀수 $n$ 에서 $b_n=-\\frac{8}{\\pi n(n^2-4)}$.",
   "ans": "$\\sin^2x\\sim-\\dfrac8\\pi\\displaystyle\\sum_{n\\ \\text{홀수}}\\frac{\\sin nx}{n(n^2-4)}=\\dfrac8\\pi\\left(\\dfrac{\\sin x}{3}-\\dfrac{\\sin3x}{15}-\\dfrac{\\sin5x}{105}-\\cdots\\right)$, 합 $-\\dfrac\\pi8$",
   "sol": [
    "홀수 $n$: $\\int_0^\\pi\\sin^2x\\sin nx\\,dx=\\frac1n-\\frac14\\left(\\frac{2}{n+2}+\\frac{2}{n-2}\\right)=\\frac1n-\\frac{n}{n^2-4}=-\\frac{4}{n(n^2-4)}$ (짝수 $n$ 은 $0$)",
    "$b_n=\\frac2\\pi\\cdot\\left(-\\frac{4}{n(n^2-4)}\\right)=-\\frac{8}{\\pi n(n^2-4)}$",
    "$x=\\frac\\pi2$ (연속, $f=1$), $n=2k+1$, $\\sin\\frac{n\\pi}{2}=(-1)^k$, $n^2-4=(2k-1)(2k+3)$: $1=-\\frac8\\pi\\sum_{k=0}^\\infty\\frac{(-1)^k}{(2k-1)(2k+1)(2k+3)}$",
    "합 $=-\\frac\\pi8$"
   ]
  },
  {
   "id": "F4-41",
   "lv": 4,
   "ch": 12,
   "sec": "12.3",
   "type": "12-fs",
   "src": "숙제 12.3 #35 유형 · 새 문제",
   "q": "주기 $2\\pi$ 인 함수 $f(x)=x\\ (0\\lt x\\lt 2\\pi)$ 의 푸리에 급수를 구하시오. (계수 적분은 한 주기 $(0,2\\pi)$ 에서 해도 된다.) 또 이 급수가 $x=0$ 에서 수렴하는 값을 쓰시오.",
   "hint": "주기함수의 한 주기 적분은 시작점과 무관해요: $a_n=\\frac1\\pi\\int_0^{2\\pi}x\\cos nx\\,dx$, $b_n=\\frac1\\pi\\int_0^{2\\pi}x\\sin nx\\,dx$.",
   "ans": "$f(x)\\sim\\pi-2\\displaystyle\\sum_{n=1}^\\infty\\frac{\\sin nx}{n}$, $\\ x=0$ 에서 $\\pi$",
   "sol": [
    "$a_0=\\frac1\\pi\\int_0^{2\\pi}x\\,dx=2\\pi$ → 상수항 $\\pi$, $\\ a_n=\\frac1\\pi\\left[\\frac{x\\sin nx}{n}+\\frac{\\cos nx}{n^2}\\right]_0^{2\\pi}=0$",
    "$b_n=\\frac1\\pi\\left[-\\frac{x\\cos nx}{n}+\\frac{\\sin nx}{n^2}\\right]_0^{2\\pi}=-\\frac2n$",
    "$x=0$ 은 불연속점: $\\frac{f(0+)+f(0-)}{2}=\\frac{0+2\\pi}{2}=\\pi$ (급수에서도 사인 항이 모두 $0$)"
   ]
  },
  {
   "id": "F4-42",
   "lv": 4,
   "ch": 12,
   "sec": "12.2",
   "type": "12-fs",
   "src": "Zill 12.2 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\cosh x\\ (-\\pi\\lt x\\lt \\pi)$ 의 푸리에 급수를 구하고, $x=0$ 을 대입해 $\\displaystyle\\sum_{n=1}^\\infty\\frac{(-1)^n}{n^2+1}$ 의 값을 구하시오.",
   "hint": "우함수. $\\int_0^\\pi\\cosh x\\cos nx\\,dx=\\left[\\frac{\\sinh x\\cos nx+n\\cosh x\\sin nx}{1+n^2}\\right]_0^\\pi=\\frac{(-1)^n\\sinh\\pi}{1+n^2}$.",
   "ans": "$\\cosh x\\sim\\dfrac{\\sinh\\pi}{\\pi}\\left[1+2\\displaystyle\\sum_{n=1}^\\infty\\frac{(-1)^n}{n^2+1}\\cos nx\\right]$, $\\ \\sum_{n=1}^\\infty\\dfrac{(-1)^n}{n^2+1}=\\dfrac12\\left(\\dfrac{\\pi}{\\sinh\\pi}-1\\right)$",
   "sol": [
    "$a_0=\\frac{2\\sinh\\pi}{\\pi}$ → 상수항 $\\frac{\\sinh\\pi}{\\pi}$, $\\ a_n=\\frac{2(-1)^n\\sinh\\pi}{\\pi(1+n^2)}$",
    "$x=0$ (연속): $1=\\frac{\\sinh\\pi}{\\pi}\\left[1+2\\sum\\frac{(-1)^n}{n^2+1}\\right]$",
    "$\\sum_{n=1}^\\infty\\frac{(-1)^n}{n^2+1}=\\frac12\\left(\\frac{\\pi}{\\sinh\\pi}-1\\right)$"
   ]
  },
  {
   "id": "F4-43",
   "lv": 4,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "수업 12.3 반구간 전개 · 새 문제",
   "q": "$f(x)=\\pi^2-x^2\\ (0\\lt x\\lt \\pi)$ 를 푸리에 사인 급수로 전개할 때 계수 $b_n$ 을 구하고, 이 급수가 $x=0$ 과 $x=\\pi$ 에서 수렴하는 값을 각각 이유와 함께 쓰시오.",
   "hint": "$\\int_0^\\pi\\pi^2\\sin nx\\,dx$ 와 $\\int_0^\\pi x^2\\sin nx\\,dx$ 를 따로 구하면 $(-1)^n$ 이 붙은 $\\frac1n$ 항이 지워져요. 수렴값은 기함수 확장의 그래프로 판단해요.",
   "ans": "$b_n=\\dfrac{2\\pi}{n}+\\dfrac{4\\left(1-(-1)^n\\right)}{\\pi n^3}$; $\\ x=0$ 에서 $0$, $x=\\pi$ 에서 $0$",
   "sol": [
    "$\\int_0^\\pi\\pi^2\\sin nx\\,dx=\\frac{\\pi^2(1-(-1)^n)}{n}$, $\\ \\int_0^\\pi x^2\\sin nx\\,dx=\\frac{\\pi^2(-1)^{n+1}}{n}+\\frac{2((-1)^n-1)}{n^3}$",
    "빼면 $\\frac{\\pi^2}{n}+\\frac{2(1-(-1)^n)}{n^3}$ → $b_n=\\frac{2\\pi}{n}+\\frac{4(1-(-1)^n)}{\\pi n^3}$",
    "$x=0$: 기함수 확장에서 $f(0+)=\\pi^2$, $f(0-)=-\\pi^2$ → 평균 $0$ (불연속)",
    "$x=\\pi$: $f(\\pi-)=0$ 이고 기함수 확장의 $f(-\\pi+)=0$ 이라 연속 → $0$"
   ]
  },
  {
   "id": "F4-44",
   "lv": 4,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 반구간 전개 개념 · 새 문제",
   "q": "$f(x)=x^2\\ (0\\lt x\\lt 1)$ 을 (a) 코사인 급수, (b) 사인 급수, (c) 주기 $1$ 인 푸리에 급수로 각각 전개했을 때, 세 급수가 $x=1$ 에서 수렴하는 값을 구하시오.",
   "hint": "세 급수는 각각 우함수 확장(주기 2), 기함수 확장(주기 2), 그대로 반복(주기 1)한 함수를 나타내요. $x=1$ 에서 좌·우극한을 그려 봐요.",
   "ans": "(a) $1$ $\\quad$ (b) $0$ $\\quad$ (c) $\\dfrac12$",
   "sol": [
    "(a) 우함수 확장: $x=1$ 양쪽 모두 $1$ 로 연속 → $1$",
    "(b) 기함수 확장: $f(1-)=1$, $f(1+)=f(-1+)=-1$ → 평균 $0$",
    "(c) 주기 $1$: $f(1-)=1$, $f(1+)=f(0+)=0$ → 평균 $\\frac12$"
   ]
  },
  {
   "id": "F4-45",
   "lv": 4,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}x,&amp;0\\lt x\\lt 1\\\\1,&amp;1\\le x\\lt 2\\end{cases}$ 를 푸리에 코사인 급수로 전개하시오.",
   "hint": "$L=2$: $a_n=\\int_0^1x\\cos\\frac{n\\pi x}{2}dx+\\int_1^2\\cos\\frac{n\\pi x}{2}dx$. 두 적분의 $\\sin\\frac{n\\pi}2$ 항이 서로 지워져요.",
   "ans": "$f(x)\\sim\\dfrac34+\\dfrac{4}{\\pi^2}\\displaystyle\\sum_{n=1}^\\infty\\frac{\\cos\\frac{n\\pi}{2}-1}{n^2}\\cos\\frac{n\\pi x}{2}$",
   "sol": [
    "$a_0=\\int_0^1x\\,dx+\\int_1^2dx=\\frac32$ → 상수항 $\\frac34$",
    "$\\int_0^1x\\cos\\frac{n\\pi x}2dx=\\frac{2}{n\\pi}\\sin\\frac{n\\pi}2+\\frac{4}{n^2\\pi^2}\\left(\\cos\\frac{n\\pi}{2}-1\\right)$",
    "$\\int_1^2\\cos\\frac{n\\pi x}{2}dx=-\\frac{2}{n\\pi}\\sin\\frac{n\\pi}{2}$ → $a_n=\\frac{4}{n^2\\pi^2}\\left(\\cos\\frac{n\\pi}{2}-1\\right)$"
   ]
  },
  {
   "id": "F4-46",
   "lv": 4,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}x,&amp;0\\lt x\\lt 1\\\\1,&amp;1\\le x\\lt 2\\end{cases}$ 를 푸리에 사인 급수로 전개할 때 계수 $b_n$ 을 구하시오.",
   "hint": "$b_n=\\int_0^1x\\sin\\frac{n\\pi x}{2}dx+\\int_1^2\\sin\\frac{n\\pi x}{2}dx$. 이번에는 $\\cos\\frac{n\\pi}{2}$ 항이 지워져요.",
   "ans": "$b_n=\\dfrac{4}{n^2\\pi^2}\\sin\\dfrac{n\\pi}{2}+\\dfrac{2(-1)^{n+1}}{n\\pi}$",
   "sol": [
    "$\\int_0^1x\\sin\\frac{n\\pi x}{2}dx=-\\frac{2}{n\\pi}\\cos\\frac{n\\pi}{2}+\\frac{4}{n^2\\pi^2}\\sin\\frac{n\\pi}{2}$",
    "$\\int_1^2\\sin\\frac{n\\pi x}{2}dx=-\\frac{2}{n\\pi}\\left(\\cos n\\pi-\\cos\\frac{n\\pi}{2}\\right)$",
    "합: $b_n=\\frac{4}{n^2\\pi^2}\\sin\\frac{n\\pi}{2}-\\frac{2(-1)^n}{n\\pi}$ ($\\frac1n$ 항은 기함수 확장이 $x=\\pm2$ 에서 끊기기 때문)"
   ]
  },
  {
   "id": "F4-47",
   "lv": 4,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "Zill 12.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\begin{cases}x,&amp;0\\lt x\\lt \\frac\\pi2\\\\\\pi-x,&amp;\\frac\\pi2\\le x\\lt \\pi\\end{cases}$ 의 사인 급수 $f(x)=\\dfrac4\\pi\\displaystyle\\sum_{k=0}^\\infty\\frac{(-1)^k}{(2k+1)^2}\\sin(2k+1)x$ 에 $x=\\dfrac\\pi4$ 를 대입해 $1-\\dfrac1{3^2}-\\dfrac1{5^2}+\\dfrac1{7^2}+\\dfrac1{9^2}-\\dfrac1{11^2}-\\cdots$ (부호가 $+,-,-,+$ 로 반복)의 값을 구하시오.",
   "hint": "$\\sin\\frac{(2k+1)\\pi}{4}=\\frac{\\sqrt2}{2}\\times(+,+,-,-,\\dots)$ 이고 여기에 $(-1)^k$ 를 곱하면 부호가 $+,-,-,+$ 로 반복돼요. $f\\left(\\frac\\pi4\\right)=\\frac\\pi4$.",
   "ans": "$\\dfrac{\\sqrt2\\,\\pi^2}{16}$",
   "sol": [
    "$x=\\frac\\pi4$: $\\frac\\pi4=\\frac4\\pi\\cdot\\frac{\\sqrt2}{2}\\left(1-\\frac{1}{3^2}-\\frac{1}{5^2}+\\frac{1}{7^2}+\\cdots\\right)$",
    "합 $S=\\frac\\pi4\\cdot\\frac{\\pi}{4}\\cdot\\frac{2}{\\sqrt2}=\\frac{\\pi^2}{8\\sqrt2}=\\frac{\\sqrt2\\pi^2}{16}$"
   ]
  },
  {
   "id": "F4-48",
   "lv": 4,
   "ch": 12,
   "sec": "12.3",
   "type": "12-half",
   "src": "수업 12.3 반구간 전개 (i)(ii)(iii) · 새 문제",
   "q": "$f(x)=\\sin x\\ (0\\lt x\\lt \\pi)$ 를 (i) 사인 급수, (ii) 코사인 급수, (iii) 주기 $\\pi$ 인 푸리에 급수(그대로 반복하는 확장)로 각각 전개하고, (ii) 와 (iii) 이 같은 급수가 되는 이유를 쓰시오.",
   "hint": "(iii) 은 $p=\\frac\\pi2$: $a_n=\\frac2\\pi\\int_0^\\pi\\sin x\\cos2nx\\,dx$, $b_n=\\frac2\\pi\\int_0^\\pi\\sin x\\sin2nx\\,dx$. 세 확장의 그래프를 그려 비교해요.",
   "ans": "(i) $\\sin x$ (한 항) $\\quad$ (ii)·(iii) $\\dfrac2\\pi-\\dfrac4\\pi\\displaystyle\\sum_{n=1}^\\infty\\frac{\\cos2nx}{4n^2-1}$ — 우함수 확장 $|\\sin x|$ 가 이미 주기 $\\pi$ 라서 두 확장이 같은 함수예요.",
   "sol": [
    "(i) 기함수 확장은 $\\sin x$ 그대로 → $b_1=1$, 나머지 $0$",
    "(ii) $a_0=\\frac4\\pi$, 홀수 차수 $a_{2n-1}=0$, 짝수 차수 $a_{2n}=\\frac2\\pi\\int_0^\\pi\\sin x\\cos2nx\\,dx=-\\frac{4}{\\pi(4n^2-1)}$",
    "(iii) $a_0=\\frac4\\pi$, $a_n=-\\frac{4}{\\pi(4n^2-1)}$, $b_n=\\frac2\\pi\\int_0^\\pi\\sin x\\sin2nx\\,dx=0$",
    "우함수 확장도, 주기 $\\pi$ 로 그대로 반복한 확장도 모두 $|\\sin x|$ 이므로 (ii) 와 (iii) 은 같은 급수예요."
   ]
  },
  {
   "id": "F4-49",
   "lv": 4,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=e^{-2x}\\ (x>0)$ 의 푸리에 코사인 적분과 사인 적분 표현을 각각 이용해, $x>0$ 일 때 (a) $\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha x}{\\alpha^2+4}\\,d\\alpha$ 와 (b) $\\displaystyle\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{\\alpha^2+4}\\,d\\alpha$ 를 구하시오.",
   "hint": "코사인: $A(\\alpha)=\\frac{2}{4+\\alpha^2}$, $f=\\frac2\\pi\\int_0^\\infty A\\cos\\alpha x\\,d\\alpha$. 사인: $B(\\alpha)=\\frac{\\alpha}{4+\\alpha^2}$, $f=\\frac2\\pi\\int_0^\\infty B\\sin\\alpha x\\,d\\alpha$.",
   "ans": "(a) $\\dfrac\\pi4e^{-2x}$ $\\quad$ (b) $\\dfrac\\pi2e^{-2x}$",
   "sol": [
    "(a) $e^{-2x}=\\frac2\\pi\\int_0^\\infty\\frac{2\\cos\\alpha x}{4+\\alpha^2}\\,d\\alpha$ → $\\int_0^\\infty\\frac{\\cos\\alpha x}{\\alpha^2+4}\\,d\\alpha=\\frac\\pi4e^{-2x}$",
    "(b) $e^{-2x}=\\frac2\\pi\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{4+\\alpha^2}\\,d\\alpha$ → $\\frac\\pi2e^{-2x}$",
    "(b) 는 (a) 를 $x$ 로 미분해 부호를 바꾼 것과도 같아요. 같은 함수를 우함수·기함수로 확장한 두 표현이에요."
   ]
  },
  {
   "id": "F4-50",
   "lv": 4,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$e^{-x}\\cos x=\\dfrac2\\pi\\displaystyle\\int_0^\\infty\\frac{\\alpha^2+2}{\\alpha^4+4}\\cos\\alpha x\\,d\\alpha\\ (x\\ge0)$ 를 이용해 (a) $\\displaystyle\\int_0^\\infty\\frac{\\alpha^2+2}{\\alpha^4+4}\\,d\\alpha$ 와 (b) $\\displaystyle\\int_0^\\infty\\frac{(\\alpha^2+2)\\cos\\alpha}{\\alpha^4+4}\\,d\\alpha$ 를 구하시오.",
   "hint": "우함수 확장 $e^{-|x|}\\cos x$ 는 모든 점에서 연속이에요. $x=0$ 과 $x=1$ 을 대입해요.",
   "ans": "(a) $\\dfrac\\pi2$ $\\quad$ (b) $\\dfrac{\\pi\\cos1}{2e}$",
   "sol": [
    "(a) $x=0$: $1=\\frac2\\pi\\int_0^\\infty\\frac{\\alpha^2+2}{\\alpha^4+4}\\,d\\alpha$ → $\\frac\\pi2$",
    "(b) $x=1$: $e^{-1}\\cos1=\\frac2\\pi\\int_0^\\infty\\frac{(\\alpha^2+2)\\cos\\alpha}{\\alpha^4+4}\\,d\\alpha$ → $\\frac{\\pi\\cos1}{2e}$"
   ]
  },
  {
   "id": "F4-51",
   "lv": 4,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=\\sin x\\ (0\\le x\\le\\pi)$, $0$ (그 밖) 의 푸리에 적분 표현 $f(x)=\\dfrac1\\pi\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha x+\\cos\\alpha(\\pi-x)}{1-\\alpha^2}\\,d\\alpha$ 에 $x=0$ 을 대입해 $\\displaystyle\\int_0^\\infty\\frac{1+\\cos\\alpha\\pi}{1-\\alpha^2}\\,d\\alpha$ 의 값을 구하시오. 또 피적분함수가 $\\alpha=1$ 에서 문제가 없는 이유를 쓰시오.",
   "hint": "$f$ 는 $x=0$ 에서 연속이고 $f(0)=0$. $\\alpha\\to1$ 일 때 분자 $1+\\cos\\alpha\\pi$ 도 $0$ 이 돼요.",
   "ans": "$0$ — $\\alpha=1$ 은 제거가능(분자가 2차로 $0$, 분모가 1차로 $0$ → 극한 $0$)",
   "sol": [
    "$x=0$: $0=f(0)=\\frac1\\pi\\int_0^\\infty\\frac{1+\\cos\\alpha\\pi}{1-\\alpha^2}\\,d\\alpha$ → 적분값 $0$",
    "$\\alpha=1$ 근처: $1+\\cos\\alpha\\pi\\approx\\frac{\\pi^2}{2}(\\alpha-1)^2$, $1-\\alpha^2\\approx-2(\\alpha-1)$ → 비는 $0$ 으로 가요. 진짜 특이점이 아니에요.",
    "($0\\lt \\alpha\\lt 1$ 에서 양수, $\\alpha>1$ 에서 음수라 서로 상쇄돼요.)"
   ]
  },
  {
   "id": "F4-52",
   "lv": 4,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "펄스 함수의 푸리에 적분에서 얻는 $\\displaystyle\\int_0^\\infty\\frac{\\sin c\\alpha}{\\alpha}\\,d\\alpha=\\frac\\pi2\\ (c>0)$ 를 이용해 $\\displaystyle\\int_0^\\infty\\frac{\\sin^3\\alpha}{\\alpha}\\,d\\alpha$ 를 구하시오.",
   "hint": "3배각 공식 $\\sin3\\alpha=3\\sin\\alpha-4\\sin^3\\alpha$ 로 $\\sin^3\\alpha$ 를 일차 사인들의 합으로 바꿔요.",
   "ans": "$\\dfrac\\pi4$",
   "sol": [
    "$\\sin^3\\alpha=\\frac{3\\sin\\alpha-\\sin3\\alpha}{4}$",
    "$\\int_0^\\infty\\frac{\\sin^3\\alpha}{\\alpha}\\,d\\alpha=\\frac34\\cdot\\frac\\pi2-\\frac14\\cdot\\frac\\pi2=\\frac\\pi4$"
   ]
  },
  {
   "id": "F4-53",
   "lv": 4,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 예제 유형 · 새 문제",
   "q": "$\\displaystyle\\frac2\\pi\\int_0^\\infty\\frac{\\sin a\\alpha\\cos\\alpha x}{\\alpha}\\,d\\alpha=\\begin{cases}1,&amp;|x|\\lt a\\\\\\frac12,&amp;|x|=a\\\\0,&amp;|x|>a\\end{cases}$ 를 이용해 (a) $\\displaystyle\\int_0^\\infty\\frac{\\sin\\alpha\\cos3\\alpha}{\\alpha}\\,d\\alpha$ 와 (b) $\\displaystyle\\int_0^\\infty\\frac{\\sin3\\alpha\\cos\\alpha}{\\alpha}\\,d\\alpha$ 를 구하시오.",
   "hint": "(a) 는 $a=1$, $x=3$ (펄스 밖), (b) 는 $a=3$, $x=1$ (펄스 안) 이에요.",
   "ans": "(a) $0$ $\\quad$ (b) $\\dfrac\\pi2$",
   "sol": [
    "(a) $a=1$, $x=3$: $|x|>a$ → $\\frac2\\pi\\int=0$ → $0$",
    "(b) $a=3$, $x=1$: $|x|\\lt a$ → $\\frac2\\pi\\int=1$ → $\\frac\\pi2$",
    "사인과 코사인의 인수를 맞바꾸면 값이 달라져요. (곱을 합으로 바꿔 $\\frac12\\int\\frac{\\sin4\\alpha\\mp\\sin2\\alpha}{\\alpha}d\\alpha$ 로도 확인)"
   ]
  },
  {
   "id": "F4-54",
   "lv": 4,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "$f(x)=xe^{-|x|}$ 의 푸리에 적분 표현을 구하고, 이를 이용해 $\\displaystyle\\int_0^\\infty\\frac{\\alpha\\sin\\alpha}{(1+\\alpha^2)^2}\\,d\\alpha$ 를 구하시오.",
   "hint": "기함수라 $A=0$, $B(\\alpha)=2\\int_0^\\infty xe^{-x}\\sin\\alpha x\\,dx=\\frac{4\\alpha}{(1+\\alpha^2)^2}$. $x=1$ 을 대입해요.",
   "ans": "$xe^{-|x|}=\\dfrac4\\pi\\displaystyle\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{(1+\\alpha^2)^2}\\,d\\alpha$, 적분값 $\\dfrac{\\pi}{4e}$",
   "sol": [
    "$\\int_0^\\infty xe^{-x}\\sin\\alpha x\\,dx=\\operatorname{Im}\\frac{1}{(1-i\\alpha)^2}=\\frac{2\\alpha}{(1+\\alpha^2)^2}$ → $B(\\alpha)=\\frac{4\\alpha}{(1+\\alpha^2)^2}$",
    "$f(x)=\\frac1\\pi\\int_0^\\infty B(\\alpha)\\sin\\alpha x\\,d\\alpha=\\frac4\\pi\\int_0^\\infty\\frac{\\alpha\\sin\\alpha x}{(1+\\alpha^2)^2}\\,d\\alpha$",
    "$x=1$: $e^{-1}=\\frac4\\pi\\int_0^\\infty\\frac{\\alpha\\sin\\alpha}{(1+\\alpha^2)^2}\\,d\\alpha$ → $\\frac{\\pi}{4e}$"
   ]
  },
  {
   "id": "F4-55",
   "lv": 4,
   "ch": 15,
   "sec": "15.3",
   "type": "15-fint",
   "src": "수업 15.3 복소형식 · 새 문제",
   "q": "$f(x)=\\begin{cases}0,&amp;x\\lt 0\\\\e^{-x},&amp;x>0\\end{cases}$ 의 푸리에 적분을 복소형식 $f(x)=\\dfrac{1}{2\\pi}\\displaystyle\\int_{-\\infty}^\\infty C(\\alpha)e^{-i\\alpha x}\\,d\\alpha$ 로 쓸 때 $C(\\alpha)$ 를 구하고, $C(\\alpha)=A(\\alpha)+iB(\\alpha)$ 임을 확인해 실수형 푸리에 적분 표현도 쓰시오.",
   "hint": "$C(\\alpha)=\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}dx=\\int_0^\\infty e^{-(1-i\\alpha)x}dx$. 분모를 실수화하면 실수부가 $A(\\alpha)$, 허수부가 $B(\\alpha)$ 예요.",
   "ans": "$C(\\alpha)=\\dfrac{1}{1-i\\alpha}=\\dfrac{1+i\\alpha}{1+\\alpha^2}$, $\\ f(x)=\\dfrac1\\pi\\displaystyle\\int_0^\\infty\\frac{\\cos\\alpha x+\\alpha\\sin\\alpha x}{1+\\alpha^2}\\,d\\alpha$",
   "sol": [
    "$C(\\alpha)=\\int_0^\\infty e^{-(1-i\\alpha)x}dx=\\frac{1}{1-i\\alpha}=\\frac{1+i\\alpha}{1+\\alpha^2}$",
    "$A(\\alpha)=\\int_0^\\infty e^{-x}\\cos\\alpha x\\,dx=\\frac{1}{1+\\alpha^2}$, $\\ B(\\alpha)=\\int_0^\\infty e^{-x}\\sin\\alpha x\\,dx=\\frac{\\alpha}{1+\\alpha^2}$ → $C=A+iB$",
    "실수형: $f(x)=\\frac1\\pi\\int_0^\\infty[A\\cos\\alpha x+B\\sin\\alpha x]\\,d\\alpha=\\frac1\\pi\\int_0^\\infty\\frac{\\cos\\alpha x+\\alpha\\sin\\alpha x}{1+\\alpha^2}\\,d\\alpha$"
   ]
  },
  {
   "id": "F4-56",
   "lv": 4,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "수업 15.4 연산 성질 · 새 문제",
   "q": "$f(x)=xe^{-x}\\ (x>0)$ 에 대해 $f'(x)=e^{-x}-f(x)$ 이다. 성질 $\\mathcal F_c\\{f'\\}=\\alpha\\mathcal F_s\\{f\\}-f(0)$, $\\ \\mathcal F_s\\{f'\\}=-\\alpha\\mathcal F_c\\{f\\}$ 와 $\\mathcal F_c\\{e^{-x}\\}=\\dfrac{1}{1+\\alpha^2}$, $\\mathcal F_s\\{e^{-x}\\}=\\dfrac{\\alpha}{1+\\alpha^2}$ 를 이용해, 적분하지 않고 $\\mathcal F_s\\{f\\}$ 와 $\\mathcal F_c\\{f\\}$ 를 구하시오.",
   "hint": "$f'=e^{-x}-f$ 의 양변에 코사인 변환, 사인 변환을 각각 취하면 $\\mathcal F_s\\{f\\}$, $\\mathcal F_c\\{f\\}$ 에 대한 연립방정식이 돼요. $f(0)=0$.",
   "ans": "$\\mathcal F_s\\{xe^{-x}\\}=\\dfrac{2\\alpha}{(1+\\alpha^2)^2}$, $\\ \\mathcal F_c\\{xe^{-x}\\}=\\dfrac{1-\\alpha^2}{(1+\\alpha^2)^2}$",
   "sol": [
    "$S=\\mathcal F_s\\{f\\}$, $C=\\mathcal F_c\\{f\\}$ 라 하면 코사인 변환: $\\frac{1}{1+\\alpha^2}-C=\\alpha S$",
    "사인 변환: $\\frac{\\alpha}{1+\\alpha^2}-S=-\\alpha C$ → $S=\\frac{\\alpha}{1+\\alpha^2}+\\alpha C$",
    "대입: $\\frac{1}{1+\\alpha^2}-C=\\frac{\\alpha^2}{1+\\alpha^2}+\\alpha^2C$ → $C=\\frac{1-\\alpha^2}{(1+\\alpha^2)^2}$",
    "$S=\\frac{\\alpha}{1+\\alpha^2}+\\frac{\\alpha(1-\\alpha^2)}{(1+\\alpha^2)^2}=\\frac{2\\alpha}{(1+\\alpha^2)^2}$"
   ]
  },
  {
   "id": "F4-57",
   "lv": 4,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "수업 15.4 연산 성질 · 새 문제",
   "q": "$g(x)=e^{-x}\\sin x$, $h(x)=e^{-x}\\cos x\\ (x>0)$ 에 대해 $g''=-2h$, $h''=2g$ 임을 확인하고, 성질 $\\mathcal F_s\\{f''(x)\\}=-\\alpha^2\\mathcal F_s\\{f\\}+\\alpha f(0)$ 를 두 함수에 적용해 $\\mathcal F_s\\{g\\}$ 와 $\\mathcal F_s\\{h\\}$ 를 구하시오.",
   "hint": "$G=\\mathcal F_s\\{g\\}$, $H=\\mathcal F_s\\{h\\}$ 로 놓으면 $-2H=-\\alpha^2G+\\alpha g(0)$, $\\ 2G=-\\alpha^2H+\\alpha h(0)$. $g(0)=0$, $h(0)=1$.",
   "ans": "$\\mathcal F_s\\{e^{-x}\\sin x\\}=\\dfrac{2\\alpha}{\\alpha^4+4}$, $\\ \\mathcal F_s\\{e^{-x}\\cos x\\}=\\dfrac{\\alpha^3}{\\alpha^4+4}$",
   "sol": [
    "$g'=h-g$, $h'=-h-g$ → $g''=h'-g'=-2h$, $\\ h''=-h'-g'=2g$",
    "$g$ 에 적용: $-2H=-\\alpha^2G$ → $H=\\frac{\\alpha^2}{2}G$",
    "$h$ 에 적용: $2G=-\\alpha^2H+\\alpha=-\\frac{\\alpha^4}{2}G+\\alpha$ → $G=\\frac{2\\alpha}{\\alpha^4+4}$",
    "$H=\\frac{\\alpha^2}{2}\\cdot\\frac{2\\alpha}{\\alpha^4+4}=\\frac{\\alpha^3}{\\alpha^4+4}$"
   ]
  },
  {
   "id": "F4-58",
   "lv": 4,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "숙제 15.4 #28 유형 · 숫자 바꾼 문제",
   "q": "적분방정식 $\\displaystyle\\int_0^\\infty f(x)\\cos\\alpha x\\,dx=\\begin{cases}2-\\alpha,&amp;0\\le\\alpha\\le2\\\\0,&amp;\\alpha>2\\end{cases}$ 을 만족하는 $f(x)$ 를 구하고, 이 결과에 $\\alpha=1$ 을 대입해 $\\displaystyle\\int_0^\\infty\\frac{\\sin^2x\\cos x}{x^2}\\,dx$ 의 값을 구하시오.",
   "hint": "좌변은 $\\mathcal F_c\\{f\\}$ 이므로 역변환 $f(x)=\\frac2\\pi\\int_0^\\infty F(\\alpha)\\cos\\alpha x\\,d\\alpha$ 를 써요. 그다음 $1-\\cos2x=2\\sin^2x$.",
   "ans": "$f(x)=\\dfrac{2(1-\\cos2x)}{\\pi x^2}=\\dfrac{4\\sin^2x}{\\pi x^2}$, $\\ \\displaystyle\\int_0^\\infty\\frac{\\sin^2x\\cos x}{x^2}\\,dx=\\frac\\pi4$",
   "sol": [
    "$f(x)=\\frac2\\pi\\int_0^2(2-\\alpha)\\cos\\alpha x\\,d\\alpha=\\frac2\\pi\\left[\\frac{(2-\\alpha)\\sin\\alpha x}{x}-\\frac{\\cos\\alpha x}{x^2}\\right]_0^2=\\frac{2(1-\\cos2x)}{\\pi x^2}$",
    "$1-\\cos2x=2\\sin^2x$ 이므로 $f(x)=\\frac{4\\sin^2x}{\\pi x^2}$",
    "주어진 식에 $\\alpha=1$: $\\int_0^\\infty\\frac{4\\sin^2x}{\\pi x^2}\\cos x\\,dx=2-1=1$ → $\\int_0^\\infty\\frac{\\sin^2x\\cos x}{x^2}\\,dx=\\frac\\pi4$"
   ]
  },
  {
   "id": "F4-59",
   "lv": 4,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "숙제 15.4 #28 유형 · 새 문제",
   "q": "적분방정식 $\\displaystyle\\int_0^\\infty f(x)\\sin\\alpha x\\,dx=e^{-\\alpha}\\ (\\alpha>0)$ 을 만족하는 $f(x)$ 를 구하고, 이 결과를 이용해 $\\displaystyle\\int_0^\\infty\\frac{x\\sin2x}{1+x^2}\\,dx$ 를 구하시오.",
   "hint": "좌변은 $\\mathcal F_s\\{f\\}$ 예요. 역변환 $f(x)=\\frac2\\pi\\int_0^\\infty e^{-\\alpha}\\sin\\alpha x\\,d\\alpha$ 를 계산하고, 구한 $f$ 를 주어진 식에 다시 넣어 $\\alpha=2$ 를 대입해요.",
   "ans": "$f(x)=\\dfrac{2x}{\\pi(1+x^2)}$, $\\ \\displaystyle\\int_0^\\infty\\frac{x\\sin2x}{1+x^2}\\,dx=\\frac{\\pi}{2e^2}$",
   "sol": [
    "$f(x)=\\frac2\\pi\\int_0^\\infty e^{-\\alpha}\\sin\\alpha x\\,d\\alpha=\\frac2\\pi\\cdot\\frac{x}{1+x^2}$",
    "주어진 식에 대입: $\\frac2\\pi\\int_0^\\infty\\frac{x\\sin\\alpha x}{1+x^2}\\,dx=e^{-\\alpha}$",
    "$\\alpha=2$: $\\int_0^\\infty\\frac{x\\sin2x}{1+x^2}\\,dx=\\frac\\pi2e^{-2}$"
   ]
  },
  {
   "id": "F4-60",
   "lv": 4,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "Zill 15.3 연습문제 유형 · 새 문제",
   "q": "적분방정식 $\\displaystyle\\int_0^\\infty f(x)\\sin\\alpha x\\,dx=\\alpha e^{-\\alpha}\\ (\\alpha>0)$ 을 만족하는 $f(x)$ 를 구하시오.",
   "hint": "사인 역변환 $f(x)=\\frac2\\pi\\int_0^\\infty\\alpha e^{-\\alpha}\\sin\\alpha x\\,d\\alpha$. $\\int_0^\\infty\\alpha e^{-(1-ix)\\alpha}d\\alpha=\\frac{1}{(1-ix)^2}$ 의 허수부를 써요.",
   "ans": "$f(x)=\\dfrac{4x}{\\pi(1+x^2)^2}$",
   "sol": [
    "$\\int_0^\\infty\\alpha e^{-\\alpha}\\sin\\alpha x\\,d\\alpha=\\operatorname{Im}\\frac{1}{(1-ix)^2}=\\operatorname{Im}\\frac{(1+ix)^2}{(1+x^2)^2}=\\frac{2x}{(1+x^2)^2}$",
    "$f(x)=\\frac2\\pi\\cdot\\frac{2x}{(1+x^2)^2}=\\frac{4x}{\\pi(1+x^2)^2}$"
   ]
  },
  {
   "id": "F4-61",
   "lv": 4,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "수업 15.4 변환쌍 · 새 문제",
   "q": "$f(x)=\\begin{cases}e^{2x},&amp;x\\lt 0\\\\e^{-x},&amp;x>0\\end{cases}$ 의 푸리에 변환 $F(\\alpha)=\\displaystyle\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}dx$ 를 구하고, 역변환에 $x=0$ 을 대입해 $\\displaystyle\\int_{-\\infty}^\\infty\\left[\\frac{1}{1+\\alpha^2}+\\frac{2}{4+\\alpha^2}\\right]d\\alpha$ 의 값을 구하시오.",
   "hint": "$x\\lt 0$, $x>0$ 으로 나눠 적분해요. 역변환 $f(0)=\\frac{1}{2\\pi}\\int_{-\\infty}^\\infty F(\\alpha)\\,d\\alpha$ 에서 $F$ 의 허수부는 기함수라 적분에 기여하지 않아요.",
   "ans": "$F(\\alpha)=\\dfrac{1}{1-i\\alpha}+\\dfrac{1}{2+i\\alpha}$, 적분값 $2\\pi$",
   "sol": [
    "$\\int_0^\\infty e^{-(1-i\\alpha)x}dx=\\frac{1}{1-i\\alpha}$, $\\ \\int_{-\\infty}^0e^{(2+i\\alpha)x}dx=\\frac{1}{2+i\\alpha}$",
    "$F(\\alpha)=\\frac{1+i\\alpha}{1+\\alpha^2}+\\frac{2-i\\alpha}{4+\\alpha^2}$ → 실수부 $\\frac{1}{1+\\alpha^2}+\\frac{2}{4+\\alpha^2}$, 허수부는 $\\alpha$ 의 기함수",
    "$f$ 는 $x=0$ 에서 연속이고 $f(0)=1$: $1=\\frac{1}{2\\pi}\\int_{-\\infty}^\\infty\\left[\\frac{1}{1+\\alpha^2}+\\frac{2}{4+\\alpha^2}\\right]d\\alpha$",
    "적분값 $=2\\pi$ (직접 계산해도 $\\pi+\\pi$)"
   ]
  },
  {
   "id": "F4-62",
   "lv": 4,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "수업 15.4 변환쌍 · 새 문제",
   "q": "$f(x)=\\begin{cases}\\sin x,&amp;0\\lt x\\lt \\pi\\\\0,&amp;x>\\pi\\end{cases}$ 의 푸리에 사인 변환을 구하고, 역변환에 $x=\\dfrac\\pi2$ 를 대입해 $\\displaystyle\\int_0^\\infty\\frac{\\sin\\alpha\\pi\\,\\sin\\frac{\\alpha\\pi}{2}}{1-\\alpha^2}\\,d\\alpha$ 의 값을 구하시오.",
   "hint": "$\\sin x\\sin\\alpha x=\\frac12[\\cos(1-\\alpha)x-\\cos(1+\\alpha)x]$, $\\ \\sin(1\\mp\\alpha)\\pi=\\pm\\sin\\alpha\\pi$. 역변환은 $f(x)=\\frac2\\pi\\int_0^\\infty F(\\alpha)\\sin\\alpha x\\,d\\alpha$.",
   "ans": "$\\mathcal F_s\\{f\\}=\\dfrac{\\sin\\alpha\\pi}{1-\\alpha^2}$, 적분값 $\\dfrac\\pi2$",
   "sol": [
    "$\\mathcal F_s\\{f\\}=\\frac12\\left[\\frac{\\sin(1-\\alpha)\\pi}{1-\\alpha}-\\frac{\\sin(1+\\alpha)\\pi}{1+\\alpha}\\right]=\\frac{\\sin\\alpha\\pi}{2}\\left[\\frac{1}{1-\\alpha}+\\frac{1}{1+\\alpha}\\right]=\\frac{\\sin\\alpha\\pi}{1-\\alpha^2}$",
    "역변환: $f(x)=\\frac2\\pi\\int_0^\\infty\\frac{\\sin\\alpha\\pi}{1-\\alpha^2}\\sin\\alpha x\\,d\\alpha$",
    "$x=\\frac\\pi2$ (연속, $f=1$): $1=\\frac2\\pi\\int_0^\\infty\\frac{\\sin\\alpha\\pi\\sin\\frac{\\alpha\\pi}{2}}{1-\\alpha^2}\\,d\\alpha$ → $\\frac\\pi2$"
   ]
  },
  {
   "id": "F4-63",
   "lv": 4,
   "ch": 15,
   "sec": "15.4",
   "type": "15-ftrans",
   "src": "수업 15.4 정의 (세 변환의 관계) · 새 문제",
   "q": "$\\mathcal F_c\\{e^{-2x}\\}=\\dfrac{2}{4+\\alpha^2}$, $\\mathcal F_s\\{e^{-2x}\\}=\\dfrac{\\alpha}{4+\\alpha^2}$ 를 이용해 (a) 우함수 $g(x)=e^{-2|x|}$, (b) 기함수 $h(x)=\\begin{cases}e^{-2x},&amp;x>0\\\\-e^{2x},&amp;x\\lt 0\\end{cases}$, (c) $k(x)=\\begin{cases}e^{-2x},&amp;x>0\\\\0,&amp;x\\lt 0\\end{cases}$ 의 푸리에 변환 $\\mathcal F\\{\\cdot\\}=\\int_{-\\infty}^\\infty(\\cdot)\\,e^{i\\alpha x}dx$ 를 각각 구하시오.",
   "hint": "우함수면 $\\mathcal F=2\\mathcal F_c$, 기함수면 $\\mathcal F=2i\\mathcal F_s$. 그리고 $k=\\frac{g+h}{2}$ 예요.",
   "ans": "(a) $\\dfrac{4}{4+\\alpha^2}$ $\\quad$ (b) $\\dfrac{2i\\alpha}{4+\\alpha^2}$ $\\quad$ (c) $\\dfrac{2+i\\alpha}{4+\\alpha^2}=\\dfrac{1}{2-i\\alpha}$",
   "sol": [
    "(a) 우함수: $\\mathcal F\\{g\\}=2\\int_0^\\infty e^{-2x}\\cos\\alpha x\\,dx=2\\mathcal F_c\\{e^{-2x}\\}=\\frac{4}{4+\\alpha^2}$",
    "(b) 기함수: $\\mathcal F\\{h\\}=2i\\int_0^\\infty e^{-2x}\\sin\\alpha x\\,dx=2i\\mathcal F_s\\{e^{-2x}\\}=\\frac{2i\\alpha}{4+\\alpha^2}$",
    "(c) $k=\\frac{g+h}{2}$ → $\\mathcal F\\{k\\}=\\frac{2+i\\alpha}{4+\\alpha^2}=\\frac{1}{2-i\\alpha}$. 즉 $x\\lt 0$ 에서 $0$ 인 함수는 $\\mathcal F=\\mathcal F_c+i\\mathcal F_s$"
   ]
  },
  {
   "id": "F4-64",
   "lv": 4,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 연습문제 유형 · 새 문제",
   "q": "복소수 계수 이차방정식 $z^2-(2+i)z+(1+i)=0$ 의 해를 구하시오.",
   "hint": "근의 공식은 복소수 계수에서도 성립해요. 판별식 $(2+i)^2-4(1+i)$ 을 계산하고 그 제곱근을 구해요.",
   "ans": "$z=1,\\ \\ 1+i$",
   "sol": [
    "판별식: $(2+i)^2-4(1+i)=3+4i-4-4i=-1$ → 제곱근 $\\pm i$",
    "$z=\\frac{(2+i)\\pm i}{2}$ → $z=1+i$ 또는 $z=1$",
    "(확인: 두 근의 합 $2+i$, 곱 $1+i$)"
   ]
  },
  {
   "id": "F4-65",
   "lv": 4,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 연습문제 유형 · 새 문제",
   "q": "방정식 $z^4=-8+8\\sqrt3\\,i$ 의 해를 모두 직교형식으로 구하시오.",
   "hint": "$|-8+8\\sqrt3i|=16$, 편각 $\\frac{2\\pi}{3}$. $w_k=2\\left[\\cos\\left(\\frac\\pi6+\\frac{k\\pi}{2}\\right)+i\\sin\\left(\\frac\\pi6+\\frac{k\\pi}{2}\\right)\\right]$.",
   "ans": "$\\sqrt3+i,\\ \\ -1+\\sqrt3\\,i,\\ \\ -\\sqrt3-i,\\ \\ 1-\\sqrt3\\,i$",
   "sol": [
    "$-8+8\\sqrt3i=16\\left(\\cos\\frac{2\\pi}3+i\\sin\\frac{2\\pi}3\\right)$ → 크기 $16^{1/4}=2$, 편각 $\\frac{2\\pi/3+2k\\pi}{4}=\\frac\\pi6+\\frac{k\\pi}2$",
    "$k=0$: $\\sqrt3+i$, $\\ k=1$: $-1+\\sqrt3i$, $\\ k=2$: $-\\sqrt3-i$, $\\ k=3$: $1-\\sqrt3i$",
    "네 근은 원 $|z|=2$ 위에 $90^\\circ$ 간격으로 놓여요 (앞의 근에 $i$ 를 곱하면 다음 근)."
   ]
  },
  {
   "id": "F4-66",
   "lv": 4,
   "ch": 17,
   "sec": "17.2",
   "type": "17-roots",
   "src": "Zill 17.2 연습문제 유형 · 새 문제",
   "q": "$(\\sqrt3+i)^n$ 이 양의 실수가 되는 가장 작은 자연수 $n$ 과 그때의 값을 구하시오.",
   "hint": "$\\sqrt3+i=2e^{i\\pi/6}$ 이므로 편각 $\\frac{n\\pi}{6}$ 이 $2\\pi$ 의 정수배가 되어야 해요. ($\\pi$ 의 홀수배이면 음의 실수)",
   "ans": "$n=12$, 값 $2^{12}=4096$",
   "sol": [
    "$(\\sqrt3+i)^n=2^n\\left(\\cos\\frac{n\\pi}{6}+i\\sin\\frac{n\\pi}{6}\\right)$",
    "양의 실수 ⇔ $\\frac{n\\pi}{6}=2m\\pi$ ⇔ $n=12m$ → 최소 $n=12$",
    "$n=6$ 이면 $2^6(\\cos\\pi)=-64$ 로 음수. $n=12$ 에서 $2^{12}=4096$"
   ]
  },
  {
   "id": "F4-67",
   "lv": 4,
   "ch": 17,
   "sec": "17.3",
   "type": "17-roots",
   "src": "Zill 17.3 연습문제 유형 · 새 문제",
   "q": "$|z-1|=2|z+1|$ 을 만족하는 점 $z$ 의 자취가 원임을 보이고, 중심과 반지름을 구하시오.",
   "hint": "$z=x+iy$ 를 넣고 양변을 제곱한 뒤 완전제곱으로 정리해요.",
   "ans": "중심 $-\\dfrac53$, 반지름 $\\dfrac43$ 인 원 $\\left|z+\\dfrac53\\right|=\\dfrac43$",
   "sol": [
    "$(x-1)^2+y^2=4\\left[(x+1)^2+y^2\\right]$ → $3x^2+3y^2+10x+3=0$",
    "$x^2+\\frac{10}3x+y^2=-1$ → $\\left(x+\\frac53\\right)^2+y^2=\\frac{25}{9}-1=\\frac{16}{9}$",
    "두 점까지의 거리의 비가 일정($\\ne1$)한 점의 자취는 원이에요 (아폴로니우스의 원)."
   ]
  },
  {
   "id": "F4-68",
   "lv": 4,
   "ch": 17,
   "sec": "17.4",
   "type": "17-cr",
   "src": "Zill 17.4 연습문제 (사상) 유형 · 새 문제",
   "q": "사상 $w=\\dfrac1z$ 에 의해 직선 $\\operatorname{Re}z=1$ 이 $w$ 평면에서 어떤 곡선으로 옮겨지는지 구하시오.",
   "hint": "$z=1+iy$ 를 넣어 $u=\\frac{1}{1+y^2}$, $v=\\frac{-y}{1+y^2}$ 을 얻고 $u^2+v^2$ 을 계산해 봐요.",
   "ans": "원 $\\left|w-\\dfrac12\\right|=\\dfrac12$ (점 $w=0$ 제외)",
   "sol": [
    "$w=\\frac{1}{1+iy}=\\frac{1-iy}{1+y^2}$ → $u=\\frac{1}{1+y^2}$, $v=-\\frac{y}{1+y^2}$",
    "$u^2+v^2=\\frac{1}{1+y^2}=u$ → $\\left(u-\\frac12\\right)^2+v^2=\\frac14$",
    "$y\\to\\pm\\infty$ 일 때 $w\\to0$ 이지만 $0$ 자체는 상이 아니에요. 원점을 지나지 않는 직선은 원점을 지나는 원으로 옮겨져요."
   ]
  },
  {
   "id": "F4-69",
   "lv": 4,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "Zill 17.5 연습문제 유형 (증명) · 새 문제",
   "q": "$f=u+iv$ 가 영역 $D$ 에서 해석적이고 $D$ 의 모든 점에서 실숫값만 가지면 $f$ 는 $D$ 에서 상수임을 코시-리만 방정식으로 보이시오.",
   "hint": "실숫값만 가진다는 것은 $v\\equiv0$ 이라는 뜻이에요. C-R 방정식에 넣어 $u_x,\\ u_y$ 를 구해요.",
   "ans": "$v\\equiv0$ → $u_x=v_y=0$, $u_y=-v_x=0$ → $u$ 가 상수 → $f$ 는 상수",
   "sol": [
    "$f$ 가 실숫값 → $v(x,y)=0$ → $v_x=v_y=0$",
    "C-R 방정식: $u_x=v_y=0$, $u_y=-v_x=0$",
    "영역(연결집합) $D$ 에서 $\\nabla u=\\mathbf 0$ 이므로 $u$ 는 상수, 따라서 $f=u$ 는 상수. (같은 방법으로 $|f|$ 가 상수인 해석함수도 상수임을 보일 수 있어요.)"
   ]
  },
  {
   "id": "F4-70",
   "lv": 4,
   "ch": 17,
   "sec": "17.5",
   "type": "17-cr",
   "src": "수업 17.5 예제 유형 · 새 문제",
   "q": "$f(z)=e^{x^2-y^2}\\cos2xy+ie^{x^2-y^2}\\sin2xy$ 가 모든 점에서 코시-리만 방정식을 만족함을 보이고, $f(z)$ 와 $f'(z)$ 를 $z$ 의 식으로 나타내시오.",
   "hint": "곱의 미분으로 $u_x,u_y,v_x,v_y$ 를 구해요. $x^2-y^2$ 과 $2xy$ 는 $z^2$ 의 실수부·허수부예요.",
   "ans": "$f(z)=e^{z^2}$, $\\ f'(z)=2ze^{z^2}$",
   "sol": [
    "$E=e^{x^2-y^2}$ 라 하면 $u_x=E(2x\\cos2xy-2y\\sin2xy)$, $\\ v_y=E(-2y\\sin2xy+2x\\cos2xy)$ → $u_x=v_y$",
    "$u_y=E(-2y\\cos2xy-2x\\sin2xy)$, $\\ v_x=E(2x\\sin2xy+2y\\cos2xy)$ → $u_y=-v_x$",
    "편도함수가 연속이고 C-R 을 만족하므로 전해석함수. $f=e^{x^2-y^2}e^{2ixy}=e^{z^2}$",
    "$f'=u_x+iv_x=E(2x+2iy)(\\cos2xy+i\\sin2xy)=2ze^{z^2}$"
   ]
  },
  {
   "id": "F4-71",
   "lv": 4,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 연습문제 유형 · 새 문제",
   "q": "$u(x,y)=e^{x^2-y^2}\\cos(2xy)$ 가 조화함수임을 (직접 미분하지 않고) 설명하고, $v(0,0)=0$ 인 조화켤레함수 $v$ 와 $f=u+iv$ 를 $z$ 의 식으로 구하시오.",
   "hint": "$z^2=(x^2-y^2)+i(2xy)$ 이고 $e^{a+ib}=e^a(\\cos b+i\\sin b)$ 예요. $u$ 가 어떤 해석함수의 실수부인지 찾아요.",
   "ans": "$f(z)=e^{z^2}$, $\\ v=e^{x^2-y^2}\\sin(2xy)$",
   "sol": [
    "$e^{z^2}=e^{(x^2-y^2)+2ixy}=e^{x^2-y^2}[\\cos2xy+i\\sin2xy]$",
    "$u=\\operatorname{Re}e^{z^2}$ 이고 $e^{z^2}$ 은 전해석함수(해석함수의 합성) → 실수부 $u$ 는 조화함수",
    "허수부 $v=e^{x^2-y^2}\\sin2xy$ 가 조화켤레 ($v(0,0)=0$ 만족)"
   ]
  },
  {
   "id": "F4-72",
   "lv": 4,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5 연습문제 유형 · 새 문제",
   "q": "$u(x,y)=x+\\dfrac{x}{x^2+y^2}$ 를 실수부로 하는 해석함수 $f(z)$ ($z\\ne0$) 와 조화켤레함수 $v$ 를 구하고, 단위원 $|z|=1$ 위에서 $v$ 의 값을 구하시오.",
   "hint": "$\\frac1z=\\frac{x-iy}{x^2+y^2}$ 의 실수부가 $\\frac{x}{x^2+y^2}$ 이에요.",
   "ans": "$f(z)=z+\\dfrac1z$, $\\ v=y-\\dfrac{y}{x^2+y^2}$, 단위원 위에서 $v=0$",
   "sol": [
    "$z+\\frac1z=\\left(x+\\frac{x}{x^2+y^2}\\right)+i\\left(y-\\frac{y}{x^2+y^2}\\right)$ → $u=\\operatorname{Re}\\left(z+\\frac1z\\right)$",
    "$v=y-\\frac{y}{x^2+y^2}=y\\left(1-\\frac{1}{x^2+y^2}\\right)$",
    "$x^2+y^2=1$ 이면 $v=0$: 단위원은 $v$ 의 등위선이에요 ($f$ 는 단위원을 실수축의 선분 $[-2,2]$ 로 보냄)."
   ]
  },
  {
   "id": "F4-73",
   "lv": 4,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "Zill 17.5·17.7 연습문제 유형 · 새 문제",
   "q": "$u(x,y)=\\sinh x\\cos y$ 가 조화함수임을 보이고, $v(0,0)=0$ 인 조화켤레함수 $v$, 해석함수 $f=u+iv$ 와 $f'(z)$ 를 $z$ 의 식으로 구하시오.",
   "hint": "$v_y=u_x=\\cosh x\\cos y$ 를 적분해요. $\\sinh(x+iy)=\\sinh x\\cos y+i\\cosh x\\sin y$.",
   "ans": "$v=\\cosh x\\sin y$, $\\ f(z)=\\sinh z$, $\\ f'(z)=\\cosh z$",
   "sol": [
    "$u_{xx}=\\sinh x\\cos y$, $u_{yy}=-\\sinh x\\cos y$ → 합 $0$",
    "$v=\\int\\cosh x\\cos y\\,dy=\\cosh x\\sin y+h(x)$, $\\ v_x=\\sinh x\\sin y+h'=-u_y=\\sinh x\\sin y$ → $h=0$",
    "$f=\\sinh x\\cos y+i\\cosh x\\sin y=\\sinh z$, $\\ f'(z)=u_x+iv_x=\\cosh x\\cos y+i\\sinh x\\sin y=\\cosh z$"
   ]
  },
  {
   "id": "F4-74",
   "lv": 4,
   "ch": 17,
   "sec": "17.5",
   "type": "17-harmonic",
   "src": "수업 17.5 예제 유형 · 새 문제",
   "q": "$u(x,y)=ax^2y-y^3+2xy$ 가 조화함수가 되도록 실수 $a$ 를 정하고, $v(0,0)=0$ 인 조화켤레함수 $v$ 와 해석함수 $f=u+iv$ 를 $z$ 의 식으로 구하시오.",
   "hint": "$u_{xx}+u_{yy}=0$ 에서 $a$ 를 정해요. $v_y=u_x$ 를 $y$ 로 적분한 뒤 $v_x=-u_y$ 로 $h(x)$ 를 정해요.",
   "ans": "$a=3$, $\\ v=3xy^2+y^2-x^3-x^2$, $\\ f(z)=-i\\left(z^3+z^2\\right)$",
   "sol": [
    "$u_{xx}+u_{yy}=2ay-6y=0$ → $a=3$",
    "$v_y=u_x=6xy+2y$ → $v=3xy^2+y^2+h(x)$",
    "$v_x=3y^2+h'(x)=-u_y=-3x^2+3y^2-2x$ → $h=-x^3-x^2$ ($v(0,0)=0$)",
    "$-iz^3=(3x^2y-y^3)+i(3xy^2-x^3)$, $\\ -iz^2=2xy+i(y^2-x^2)$ → $f=-i(z^3+z^2)$"
   ]
  },
  {
   "id": "F4-75",
   "lv": 4,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 연습문제 유형 · 새 문제",
   "q": "방정식 $e^{2z}+e^z-2=0$ 을 만족하는 복소수 $z$ 를 모두 구하시오.",
   "hint": "$w=e^z$ 로 두면 $w^2+w-2=(w-1)(w+2)=0$. 실수에서는 버렸던 $e^z=-2$ 도 복소수에서는 해가 있어요.",
   "ans": "$z=2n\\pi i$ 또는 $z=\\ln2+(2n+1)\\pi i\\ (n\\in\\mathbb Z)$",
   "sol": [
    "$(e^z-1)(e^z+2)=0$",
    "$e^z=1$ → $z=2n\\pi i$",
    "$e^z=-2$ → $z=\\ln2+i(\\pi+2n\\pi)=\\ln2+(2n+1)\\pi i$"
   ]
  },
  {
   "id": "F4-76",
   "lv": 4,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 연습문제 유형 · 새 문제",
   "q": "(a) $i^{\\,1+i}$ 의 주값과 (b) $1^{\\,i}$ 의 모든 값을 구하시오.",
   "hint": "$z^\\alpha=e^{\\alpha\\ln z}$. (a) $\\operatorname{Ln}i=\\frac\\pi2i$. (b) $\\ln1=2n\\pi i$ 로 여러 값이에요.",
   "ans": "(a) $ie^{-\\pi/2}$ $\\quad$ (b) $e^{-2n\\pi}\\ (n\\in\\mathbb Z)$ — 주값은 $1$",
   "sol": [
    "(a) $(1+i)\\cdot\\frac\\pi2i=\\frac\\pi2i-\\frac\\pi2$ → $e^{-\\pi/2}e^{i\\pi/2}=ie^{-\\pi/2}$",
    "(b) $1^i=e^{i\\ln1}=e^{i\\cdot2n\\pi i}=e^{-2n\\pi}$: $\\dots,e^{2\\pi},1,e^{-2\\pi},\\dots$ 처럼 무한히 많은 양의 실수",
    "밑이 $1$ 이어도 복소 거듭제곱은 여러 값을 가질 수 있어요."
   ]
  },
  {
   "id": "F4-77",
   "lv": 4,
   "ch": 17,
   "sec": "17.6",
   "type": "17-trans",
   "src": "Zill 17.6 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\operatorname{Ln}(z^2+1)$ 이 해석적이지 않은 점의 집합을 구하시오.",
   "hint": "$\\operatorname{Ln}w$ 는 $w$ 가 $0$ 또는 음의 실수일 때(절단 $w\\le0$) 해석적이지 않아요. $z^2+1\\le0$ 인 실수가 되는 $z$ 를 찾아요.",
   "ans": "허수축 위의 두 반직선 $\\{z=iy\\mid y\\ge1\\ \\text{또는}\\ y\\le-1\\}$",
   "sol": [
    "$z^2+1=(x^2-y^2+1)+2ixy$ 가 실수이려면 $xy=0$",
    "$y=0$ 이면 $x^2+1>0$ 이라 절단에 걸리지 않아요. $x=0$ 이면 $1-y^2\\le0$ ⇔ $|y|\\ge1$",
    "따라서 $z=iy\\ (|y|\\ge1)$ 에서 해석적이지 않아요 (끝점 $\\pm i$ 는 분기점)."
   ]
  },
  {
   "id": "F4-78",
   "lv": 4,
   "ch": 17,
   "sec": "17.7",
   "type": "17-trans",
   "src": "Zill 17.7 연습문제 유형 · 새 문제",
   "q": "방정식 $\\sin z=i$ 를 만족하는 복소수 $z$ 를 모두 구하시오.",
   "hint": "$w=e^{iz}$: $\\frac{w-w^{-1}}{2i}=i$ → $w^2+2w-1=0$ → $w=-1\\pm\\sqrt2$. 양수 근과 음수 근의 편각이 달라요.",
   "ans": "$z=2n\\pi+i\\ln(1+\\sqrt2)$ 또는 $z=(2n+1)\\pi-i\\ln(1+\\sqrt2)\\ (n\\in\\mathbb Z)$",
   "sol": [
    "$w-\\frac1w=2i\\cdot i=-2$ → $w^2+2w-1=0$ → $w=-1\\pm\\sqrt2$",
    "$w=\\sqrt2-1>0$: $iz=\\ln(\\sqrt2-1)+2n\\pi i$ → $z=2n\\pi-i\\ln(\\sqrt2-1)=2n\\pi+i\\ln(1+\\sqrt2)$",
    "$w=-(1+\\sqrt2)\\lt 0$: $iz=\\ln(1+\\sqrt2)+(2n+1)\\pi i$ → $z=(2n+1)\\pi-i\\ln(1+\\sqrt2)$"
   ]
  },
  {
   "id": "F4-79",
   "lv": 4,
   "ch": 17,
   "sec": "17.7",
   "type": "17-trans",
   "src": "Zill 17.7 연습문제 유형 · 새 문제",
   "q": "방정식 $\\tan z=i$ 는 복소수 범위에서도 해가 없음을 보이시오.",
   "hint": "$w=e^{iz}$ 로 두면 $\\tan z=\\frac{\\sin z}{\\cos z}=\\frac{w-w^{-1}}{i(w+w^{-1})}=\\frac{w^2-1}{i(w^2+1)}$. $e^{iz}$ 가 가질 수 없는 값이 무엇인지 생각해요.",
   "ans": "$\\tan z=i$ ⇔ $e^{2iz}=0$ 인데 지수함수는 $0$ 이 될 수 없으므로 해가 없어요.",
   "sol": [
    "$\\frac{w^2-1}{i(w^2+1)}=i$ → $w^2-1=i^2(w^2+1)=-w^2-1$ → $2w^2=0$",
    "$w^2=e^{2iz}=0$ 이어야 하는데 $e^\\zeta\\ne0$ (모든 $\\zeta$) → 해 없음",
    "(같은 이유로 $\\tan z=-i$ 도 해가 없어요. $\\tan z$ 는 $\\pm i$ 를 뺀 모든 복소수 값을 가져요.)"
   ]
  },
  {
   "id": "F4-80",
   "lv": 4,
   "ch": 17,
   "sec": "17.7",
   "type": "17-trans",
   "src": "Zill 17.7 연습문제 유형 · 새 문제",
   "q": "방정식 $\\cosh z=-2$ 를 만족하는 복소수 $z$ 를 모두 구하시오.",
   "hint": "$w=e^z$: $w+\\frac1w=-4$ → $w^2+4w+1=0$ → $w=-2\\pm\\sqrt3$ (둘 다 음수). 음수의 로그는 편각 $\\pi$.",
   "ans": "$z=\\pm\\ln(2+\\sqrt3)+(2n+1)\\pi i\\ (n\\in\\mathbb Z)$",
   "sol": [
    "$w=-2\\pm\\sqrt3\\lt 0$ → $|w|=2\\mp\\sqrt3$, $\\arg w=\\pi+2n\\pi$",
    "$z=\\ln(2\\mp\\sqrt3)+(2n+1)\\pi i$",
    "$\\ln(2-\\sqrt3)=-\\ln(2+\\sqrt3)$ 이므로 $z=\\pm\\ln(2+\\sqrt3)+(2n+1)\\pi i$"
   ]
  },
  {
   "id": "F4-81",
   "lv": 4,
   "ch": 17,
   "sec": "17.8",
   "type": "17-trans",
   "src": "Zill 17.8 예제 유형 · 새 문제",
   "q": "공식 $\\cos^{-1}z=-i\\ln\\left[z+i(1-z^2)^{1/2}\\right]$ 를 이용해 $\\cos w=3$ 을 만족하는 $w$ 를 모두 구하시오.",
   "hint": "$(1-9)^{1/2}=\\pm2\\sqrt2\\,i$ 두 값을 모두 써요. $(3+2\\sqrt2)(3-2\\sqrt2)=1$ 이라 두 로그는 부호만 달라요.",
   "ans": "$w=2n\\pi\\pm i\\ln(3+2\\sqrt2)\\ (n\\in\\mathbb Z)$",
   "sol": [
    "$(1-z^2)^{1/2}=(-8)^{1/2}=\\pm2\\sqrt2i$ → $z+i(\\pm2\\sqrt2i)=3\\mp2\\sqrt2$ (양의 실수)",
    "$w=-i\\ln(3\\mp2\\sqrt2)=-i\\left[\\ln(3\\mp2\\sqrt2)+2n\\pi i\\right]=2n\\pi-i\\ln(3\\mp2\\sqrt2)$",
    "$\\ln(3-2\\sqrt2)=-\\ln(3+2\\sqrt2)$ → $w=2n\\pi\\pm i\\ln(3+2\\sqrt2)$"
   ]
  },
  {
   "id": "F4-82",
   "lv": 4,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 연습문제 유형 · 새 문제",
   "q": "$C$ 가 타원 $\\dfrac{x^2}{4}+y^2=1$ (양의 방향)일 때 $\\displaystyle\\oint_C\\left(\\bar z+z^2\\right)dz$ 를 구하시오.",
   "hint": "$z^2$ 부분은 코시-구르사 정리로 $0$. $\\bar z$ 부분은 $\\oint(x-iy)(dx+i\\,dy)$ 에 그린 정리를 쓰면 $2i\\times$(넓이) 가 돼요.",
   "ans": "$4\\pi i$",
   "sol": [
    "$\\oint_Cz^2\\,dz=0$ (전해석함수)",
    "$\\oint_C\\bar z\\,dz=\\oint(x\\,dx+y\\,dy)+i\\oint(x\\,dy-y\\,dx)=0+i\\cdot2A=2iA$ (그린 정리)",
    "타원의 넓이 $A=\\pi\\cdot2\\cdot1=2\\pi$ → $2i\\cdot2\\pi=4\\pi i$"
   ]
  },
  {
   "id": "F4-83",
   "lv": 4,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1·19.6 (ML 부등식) 유형 · 새 문제",
   "q": "$C_R$ 가 상반평면의 반원 $z=Re^{i\\theta}\\ (0\\le\\theta\\le\\pi,\\ R>1)$ 일 때 ML 부등식으로 $\\left|\\displaystyle\\int_{C_R}\\frac{e^{iz}}{z^2+1}\\,dz\\right|\\le\\dfrac{\\pi R}{R^2-1}$ 임을 보이고, $R\\to\\infty$ 일 때의 극한을 구하시오.",
   "hint": "$|e^{iz}|=e^{-y}\\le1$ ($y\\ge0$), $\\ |z^2+1|\\ge|z|^2-1=R^2-1$, $\\ L=\\pi R$.",
   "ans": "$M=\\dfrac{1}{R^2-1}$, $L=\\pi R$ → 상계 $\\dfrac{\\pi R}{R^2-1}\\to0$",
   "sol": [
    "$z=x+iy$, $y\\ge0$: $|e^{iz}|=|e^{ix}e^{-y}|=e^{-y}\\le1$",
    "$|z^2+1|\\ge|z|^2-1=R^2-1$ → $\\left|\\frac{e^{iz}}{z^2+1}\\right|\\le\\frac{1}{R^2-1}$",
    "$L=\\pi R$ → $\\left|\\int_{C_R}\\right|\\le\\frac{\\pi R}{R^2-1}\\to0$. 이것이 $\\int_{-\\infty}^\\infty\\frac{\\cos x}{x^2+1}dx$ 를 유수로 구할 때 반원 부분을 버리는 근거예요."
   ]
  },
  {
   "id": "F4-84",
   "lv": 4,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $C:\\ |z-1|=2$ 위에서는 $(z-1)(\\bar z-1)=4$ 임을 이용해 $\\bar z$ 를 $z$ 의 식으로 바꾸고, $\\displaystyle\\oint_C\\bar z\\,dz$ 를 구하시오.",
   "hint": "$\\bar z=1+\\frac{4}{z-1}$ ($C$ 위에서만 성립). 이제 $z$ 만의 식이라 $\\oint\\frac{dz}{z-1}=2\\pi i$ 를 쓸 수 있어요.",
   "ans": "$8\\pi i$",
   "sol": [
    "$|z-1|^2=(z-1)\\overline{(z-1)}=4$ → $\\bar z-1=\\frac{4}{z-1}$ → $\\bar z=1+\\frac{4}{z-1}$",
    "$\\oint_C\\bar z\\,dz=\\oint_C1\\,dz+4\\oint_C\\frac{dz}{z-1}=0+4\\cdot2\\pi i=8\\pi i$",
    "($2i\\times$넓이 $=2i\\cdot4\\pi=8\\pi i$ 와 일치)"
   ]
  },
  {
   "id": "F4-85",
   "lv": 4,
   "ch": 18,
   "sec": "18.1",
   "type": "18-path",
   "src": "Zill 18.1 연습문제 유형 · 새 문제",
   "q": "양의 방향 단위원 $C:\\ |z|=1$ 에 대하여 $\\displaystyle\\oint_C(\\operatorname{Re}z)^3\\,dz$ 를 구하시오.",
   "hint": "단위원 위에서 $\\bar z=\\frac1z$ 이므로 $\\operatorname{Re}z=\\frac12\\left(z+\\frac1z\\right)$. 세제곱을 전개해 $\\frac1z$ 항의 계수만 보면 돼요.",
   "ans": "$\\dfrac{3\\pi i}{4}$",
   "sol": [
    "$(\\operatorname{Re}z)^3=\\frac18\\left(z+\\frac1z\\right)^3=\\frac18\\left(z^3+3z+\\frac3z+\\frac{1}{z^3}\\right)$",
    "$\\oint z^n\\,dz$ 는 $n=-1$ 일 때만 $2\\pi i$ → $\\frac18\\cdot3\\cdot2\\pi i=\\frac{3\\pi i}{4}$",
    "(매개화로 확인: $\\int_0^{2\\pi}\\cos^3\\theta\\cdot ie^{i\\theta}d\\theta=i\\int_0^{2\\pi}\\cos^4\\theta\\,d\\theta=\\frac{3\\pi}{4}i$)"
   ]
  },
  {
   "id": "F4-86",
   "lv": 4,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 연습문제 유형 · 새 문제",
   "q": "$\\displaystyle\\oint_C\\frac{dz}{z^3-z}$ 를 (a) $C:\\ |z|=2$, (b) $C:\\ |z-1|=\\frac12$, (c) $C:\\ |z|=\\frac12$ (모두 양의 방향)에 대하여 구하시오.",
   "hint": "$\\frac{1}{z(z-1)(z+1)}=-\\frac1z+\\frac{1/2}{z-1}+\\frac{1/2}{z+1}$. 경로 안에 있는 특이점의 항만 $2\\pi i$ 씩 기여해요.",
   "ans": "(a) $0$ $\\quad$ (b) $\\pi i$ $\\quad$ (c) $-2\\pi i$",
   "sol": [
    "부분분수: $-\\frac1z+\\frac{1}{2(z-1)}+\\frac{1}{2(z+1)}$",
    "(a) 세 점 모두 안: $2\\pi i\\left(-1+\\frac12+\\frac12\\right)=0$",
    "(b) $z=1$ 만 안: $2\\pi i\\cdot\\frac12=\\pi i$.&emsp;(c) $z=0$ 만 안: $2\\pi i\\cdot(-1)=-2\\pi i$"
   ]
  },
  {
   "id": "F4-87",
   "lv": 4,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 연습문제 (8자 경로) 유형 · 새 문제",
   "q": "$C$ 는 $z=0$ 둘레를 반시계 방향으로 한 번, 이어서 $z=2$ 둘레를 시계 방향으로 한 번 도는 8자 모양의 닫힌 경로이다 (두 고리는 $z=1$ 에서 만난다). $\\displaystyle\\oint_C\\left(\\frac1z+\\frac{3}{z-2}\\right)dz$ 를 구하시오.",
   "hint": "8자 경로를 두 개의 단순닫힌경로로 나눠요. 시계 방향 고리는 부호가 반대예요.",
   "ans": "$-4\\pi i$",
   "sol": [
    "왼쪽 고리($z=0$ 을 반시계로): $\\oint\\frac{dz}{z}=2\\pi i$, $\\frac{3}{z-2}$ 는 이 안에서 해석적이라 $0$",
    "오른쪽 고리($z=2$ 를 시계로): $\\oint\\frac{3\\,dz}{z-2}=-3\\cdot2\\pi i=-6\\pi i$, $\\frac1z$ 은 $0$",
    "합: $2\\pi i-6\\pi i=-4\\pi i$"
   ]
  },
  {
   "id": "F4-88",
   "lv": 4,
   "ch": 18,
   "sec": "18.2",
   "type": "18-cif",
   "src": "Zill 18.2 연습문제 유형 · 새 문제",
   "q": "$\\displaystyle\\oint_{|z|=1}e^z\\,dz=0$ 에 $z=e^{i\\theta}$ 를 대입해 실수부와 허수부를 비교함으로써 $\\displaystyle\\int_0^{2\\pi}e^{\\cos\\theta}\\cos(\\theta+\\sin\\theta)\\,d\\theta$ 와 $\\displaystyle\\int_0^{2\\pi}e^{\\cos\\theta}\\sin(\\theta+\\sin\\theta)\\,d\\theta$ 의 값을 구하시오.",
   "hint": "$e^z=e^{\\cos\\theta}e^{i\\sin\\theta}$, $dz=ie^{i\\theta}d\\theta$ → $e^z\\,dz=ie^{\\cos\\theta}e^{i(\\theta+\\sin\\theta)}d\\theta$.",
   "ans": "두 적분 모두 $0$",
   "sol": [
    "$\\oint e^zdz=i\\int_0^{2\\pi}e^{\\cos\\theta}\\left[\\cos(\\theta+\\sin\\theta)+i\\sin(\\theta+\\sin\\theta)\\right]d\\theta=0$",
    "실수부: $-\\int_0^{2\\pi}e^{\\cos\\theta}\\sin(\\theta+\\sin\\theta)\\,d\\theta=0$",
    "허수부: $\\int_0^{2\\pi}e^{\\cos\\theta}\\cos(\\theta+\\sin\\theta)\\,d\\theta=0$ — 코시-구르사 정리 하나로 실적분 두 개를 얻어요."
   ]
  },
  {
   "id": "F4-89",
   "lv": 4,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 연습문제 유형 · 새 문제",
   "q": "$C$ 가 $z(t)=e^{it}\\ (0\\le t\\le3\\pi)$ 로 주어진, 단위원을 한 바퀴 반 도는 경로($1$ 에서 $-1$ 까지)일 때 $\\displaystyle\\int_C\\frac{dz}{z}$ 를 구하고, 위쪽 반원만 따라간 값 $\\pi i$ 와 비교하시오.",
   "hint": "매개화하면 $\\frac{dz}{z}=i\\,dt$. 시작점과 끝점이 같아도 원점을 몇 번 감았는지에 따라 값이 달라져요.",
   "ans": "$3\\pi i$ — 위쪽 반원의 값 $\\pi i$ 보다 $2\\pi i$ (원점을 한 바퀴 더 감은 만큼) 커요.",
   "sol": [
    "$\\int_C\\frac{dz}{z}=\\int_0^{3\\pi}i\\,dt=3\\pi i$",
    "시작점 $1$, 끝점 $-1$ 은 위쪽 반원과 같지만 원점을 한 번 더 돌아 $\\oint\\frac{dz}{z}=2\\pi i$ 가 더해져요.",
    "$\\frac1z$ 의 적분은 $\\ln z$ 의 가지를 따라 편각이 얼마나 변했는지를 잽니다: $i\\cdot\\Delta\\arg z=3\\pi i$"
   ]
  },
  {
   "id": "F4-90",
   "lv": 4,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 연습문제 유형 · 새 문제",
   "q": "$C$ 가 단위원의 위쪽 반($1$ 에서 $-1$ 까지)일 때 $\\displaystyle\\int_C\\frac{z+1}{z}\\,dz$ 를 구하시오.",
   "hint": "$\\frac{z+1}{z}=1+\\frac1z$ 로 나눠요. $1$ 은 역도함수 $z$, $\\frac1z$ 은 위쪽 반평면에서 $\\operatorname{Ln}z$ 를 쓸 수 있어요.",
   "ans": "$-2+\\pi i$",
   "sol": [
    "$\\int_C1\\,dz=[z]_1^{-1}=-2$",
    "$\\int_C\\frac{dz}{z}=\\int_0^\\pi i\\,d\\theta=\\pi i$ (위쪽 반원에서 편각이 $0\\to\\pi$)",
    "합: $-2+\\pi i$"
   ]
  },
  {
   "id": "F4-91",
   "lv": 4,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3 연습문제 유형 · 새 문제",
   "q": "$C$ 가 제1사분면 안에서 $1$ 부터 $i$ 까지 가는 곡선일 때 $\\displaystyle\\int_C\\operatorname{Ln}z\\,dz$ 를 구하시오.",
   "hint": "부분적분: $\\int\\operatorname{Ln}z\\,dz=z\\operatorname{Ln}z-z$. $\\operatorname{Ln}i=\\frac\\pi2i$, $\\operatorname{Ln}1=0$.",
   "ans": "$\\left(1-\\dfrac\\pi2\\right)-i$",
   "sol": [
    "절단(음의 실수축)을 만나지 않으므로 역도함수 $z\\operatorname{Ln}z-z$ 를 써요.",
    "$z=i$: $i\\cdot\\frac\\pi2i-i=-\\frac\\pi2-i$.&emsp;$z=1$: $0-1=-1$",
    "차: $-\\frac\\pi2-i+1=\\left(1-\\frac\\pi2\\right)-i$"
   ]
  },
  {
   "id": "F4-92",
   "lv": 4,
   "ch": 18,
   "sec": "18.3",
   "type": "18-path",
   "src": "Zill 18.3·18.4 연습문제 유형 · 새 문제",
   "q": "$\\displaystyle\\int_C\\frac{dz}{1+z^2}$ 를 (a) $C_1$: $0$ 에서 $1$ 까지의 선분, (b) $C_2$: 꺾은선 $0\\to-1\\to-1+2i\\to1+2i\\to1$ 에 대하여 각각 구하고, 두 값이 다른 이유를 쓰시오.",
   "hint": "(a) 역도함수 $\\tan^{-1}z$. (b) $C_2$ 뒤에 선분 $1\\to0$ 을 이으면 $z=i$ 를 <b>시계 방향</b>으로 한 번 도는 닫힌 경로가 돼요.",
   "ans": "(a) $\\dfrac\\pi4$ $\\quad$ (b) $\\dfrac\\pi4-\\pi=-\\dfrac{3\\pi}{4}$",
   "sol": [
    "(a) $\\left[\\tan^{-1}z\\right]_0^1=\\frac\\pi4$",
    "(b) $C_2-C_1$ 은 $z=i$ 를 시계 방향으로 한 번 감아요: $\\int_{C_2}-\\int_{C_1}=-2\\pi i\\cdot\\frac{1}{2i}=-\\pi$ ($z=i$ 둘레에서 $\\frac{1}{1+z^2}=\\frac{1/(z+i)}{z-i}$)",
    "$\\int_{C_2}=\\frac\\pi4-\\pi=-\\frac{3\\pi}{4}$. 두 경로 사이에 특이점 $z=i$ 가 있어 경로 무관성이 성립하지 않아요."
   ]
  },
  {
   "id": "F4-93",
   "lv": 4,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=3$ 에 대하여 $\\displaystyle\\oint\\frac{\\sin\\frac{\\pi z}{2}}{z^2-1}\\,dz$ 를 구하시오.",
   "hint": "$z=\\pm1$ 둘레로 나눠 코시 적분 공식을 두 번 써요. $\\sin\\left(-\\frac\\pi2\\right)=-1$ 의 부호에 주의해요.",
   "ans": "$2\\pi i$",
   "sol": [
    "$z=1$: $f(z)=\\frac{\\sin(\\pi z/2)}{z+1}$ → $2\\pi i\\cdot\\frac{1}{2}=\\pi i$",
    "$z=-1$: $f(z)=\\frac{\\sin(\\pi z/2)}{z-1}$ → $2\\pi i\\cdot\\frac{-1}{-2}=\\pi i$",
    "합: $2\\pi i$"
   ]
  },
  {
   "id": "F4-94",
   "lv": 4,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=3$ 에 대하여 $\\displaystyle\\oint\\frac{e^{iz}}{(z^2+4)^2}\\,dz$ 를 구하시오.",
   "hint": "$(z^2+4)^2=(z-2i)^2(z+2i)^2$. 각 점에서 도함수 공식 $2\\pi if'(z_0)$ 를 써요: $z=2i$ 둘레는 $f=\\frac{e^{iz}}{(z+2i)^2}$, $z=-2i$ 둘레는 $f=\\frac{e^{iz}}{(z-2i)^2}$.",
   "ans": "$\\dfrac{\\pi\\left(e^2+3e^{-2}\\right)}{16}$",
   "sol": [
    "$\\frac{d}{dz}\\frac{e^{iz}}{(z+2i)^2}=\\frac{e^{iz}\\left[i(z+2i)-2\\right]}{(z+2i)^3}$ → $z=2i$: $\\frac{e^{-2}(-6)}{(4i)^3}=\\frac{3e^{-2}}{32i}$",
    "$\\frac{d}{dz}\\frac{e^{iz}}{(z-2i)^2}=\\frac{e^{iz}\\left[i(z-2i)-2\\right]}{(z-2i)^3}$ → $z=-2i$: $\\frac{e^{2}(2)}{(-4i)^3}=\\frac{e^2}{32i}$",
    "$2\\pi i\\left(\\frac{3e^{-2}}{32i}+\\frac{e^2}{32i}\\right)=\\frac{\\pi(e^2+3e^{-2})}{16}$"
   ]
  },
  {
   "id": "F4-95",
   "lv": 4,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 연습문제 유형 · 새 문제",
   "q": "$C$ 가 양의 방향 원 $|\\zeta|=3$ 일 때 $g(z)=\\displaystyle\\oint_C\\frac{2\\zeta^2-\\zeta-2}{\\zeta-z}\\,d\\zeta$ 로 정의한다. $g(2)$, $g'(1)$, $g(4)$ 를 구하시오.",
   "hint": "$z$ 가 원 안이면 코시 적분 공식으로 $g(z)=2\\pi i(2z^2-z-2)$. $z$ 가 원 밖이면 피적분함수가 원 안에서 해석적이에요.",
   "ans": "$g(2)=8\\pi i$, $\\ g'(1)=6\\pi i$, $\\ g(4)=0$",
   "sol": [
    "$|z|\\lt 3$: $g(z)=2\\pi i\\,(2z^2-z-2)$ → $g(2)=2\\pi i(8-2-2)=8\\pi i$",
    "$g'(z)=2\\pi i(4z-1)$ → $g'(1)=6\\pi i$ (도함수 공식 $\\oint\\frac{f(\\zeta)}{(\\zeta-z)^2}d\\zeta=2\\pi if'(z)$ 와 같아요)",
    "$|4|>3$: $\\frac{2\\zeta^2-\\zeta-2}{\\zeta-4}$ 는 $C$ 와 그 내부에서 해석적 → $g(4)=0$"
   ]
  },
  {
   "id": "F4-96",
   "lv": 4,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 연습문제 유형 · 새 문제",
   "q": "양의 방향 단위원 위에서 $\\displaystyle\\oint\\frac{e^z}{z^3}\\,dz$ 를 구하고, $z=e^{i\\theta}$ 를 대입해 $\\displaystyle\\int_0^{2\\pi}e^{\\cos\\theta}\\cos(\\sin\\theta-2\\theta)\\,d\\theta$ 의 값을 구하시오.",
   "hint": "도함수 공식 $\\frac{2\\pi i}{2!}f''(0)$. 매개화하면 $\\frac{e^z}{z^3}dz=ie^{\\cos\\theta}e^{i(\\sin\\theta-2\\theta)}d\\theta$.",
   "ans": "$\\displaystyle\\oint\\frac{e^z}{z^3}dz=\\pi i$, $\\ \\displaystyle\\int_0^{2\\pi}e^{\\cos\\theta}\\cos(\\sin\\theta-2\\theta)\\,d\\theta=\\pi$",
   "sol": [
    "$f(z)=e^z$, $f''(0)=1$ → $\\oint\\frac{e^z}{z^3}dz=\\frac{2\\pi i}{2!}=\\pi i$",
    "$z=e^{i\\theta}$: $\\frac{e^{\\cos\\theta+i\\sin\\theta}}{e^{3i\\theta}}\\cdot ie^{i\\theta}d\\theta=ie^{\\cos\\theta}e^{i(\\sin\\theta-2\\theta)}d\\theta$",
    "허수부 비교: $\\int_0^{2\\pi}e^{\\cos\\theta}\\cos(\\sin\\theta-2\\theta)\\,d\\theta=\\pi$ (실수부에서 사인 쪽 적분은 $0$)"
   ]
  },
  {
   "id": "F4-97",
   "lv": 4,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "수업 18장 복습문제 유형 · 숫자 바꾼 문제",
   "q": "$\\displaystyle\\oint_C\\frac{dz}{(z+1)^2(z-2)}$ 를 (a) $C:|z+1|=1$, (b) $C:|z-2|=1$, (c) $C:|z|=4$ 에 대하여 각각 구하시오. (모두 반시계 방향)",
   "hint": "(a) 는 $f(z)=\\frac{1}{z-2}$ 로 도함수에 대한 코시 적분 공식, (b) 는 $f(z)=\\frac{1}{(z+1)^2}$ 로 코시 적분 공식. (c) 는 두 특이점을 각각 감싸는 작은 원으로 나눠요.",
   "ans": "(a) $-\\dfrac{2\\pi i}{9}$ $\\quad$ (b) $\\dfrac{2\\pi i}{9}$ $\\quad$ (c) $0$",
   "sol": [
    "(a) $\\oint\\frac{f(z)}{(z+1)^2}dz=2\\pi if'(-1)$, $f'(z)=-\\frac{1}{(z-2)^2}$ → $2\\pi i\\cdot\\left(-\\frac19\\right)=-\\frac{2\\pi i}{9}$",
    "(b) $\\oint\\frac{f(z)}{z-2}dz=2\\pi if(2)=2\\pi i\\cdot\\frac{1}{9}=\\frac{2\\pi i}{9}$",
    "(c) 다중연결 영역에 대한 코시-구르사 정리: $|z|=4$ 위의 적분 = (a) + (b) $=0$"
   ]
  },
  {
   "id": "F4-98",
   "lv": 4,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{z^3}{(z^2+1)(z-1)}\\,dz$ 를 구하시오.",
   "hint": "특이점 $1,\\ i,\\ -i$ 가 모두 원 안에 있어요. 세 점 둘레로 나눠 코시 적분 공식을 써요. $\\frac{1}{i-1}=\\frac{-1-i}{2}$.",
   "ans": "$2\\pi i$",
   "sol": [
    "$z=1$: $\\frac{z^3}{z^2+1}\\Big|_{1}=\\frac12$",
    "$z=i$: $\\frac{z^3}{(z+i)(z-1)}\\Big|_{i}=\\frac{-i}{2i(i-1)}=\\frac{1+i}{4}$, $\\ z=-i$: 켤레인 $\\frac{1-i}{4}$",
    "$2\\pi i\\left(\\frac12+\\frac{1+i}{4}+\\frac{1-i}{4}\\right)=2\\pi i\\cdot1=2\\pi i$"
   ]
  },
  {
   "id": "F4-99",
   "lv": 4,
   "ch": 18,
   "sec": "18.4",
   "type": "18-cif",
   "src": "Zill 18.4 (코시 부등식·리우빌 정리) 유형 · 새 문제",
   "q": "$f$ 가 전해석함수이고 모든 $z$ 에서 $|f(z)|\\le2|z|+1$ 이면 $f(z)=az+b$ 꼴(일차 이하의 다항식)임을 코시 부등식 $\\left|f^{(n)}(z_0)\\right|\\le\\dfrac{n!\\,M}{r^n}$ 으로 보이시오. ($M$ 은 원 $|z-z_0|=r$ 위에서 $|f|$ 의 상계)",
   "hint": "$n=2$ 로 놓고, 원 $|z-z_0|=r$ 위에서 $|z|\\le|z_0|+r$ 임을 써서 $M$ 을 잡은 뒤 $r\\to\\infty$.",
   "ans": "임의의 $z_0$ 에서 $|f''(z_0)|\\le\\dfrac{2\\left(2|z_0|+2r+1\\right)}{r^2}\\to0$ → $f''\\equiv0$ → $f(z)=az+b$",
   "sol": [
    "원 $|z-z_0|=r$ 위: $|f(z)|\\le2|z|+1\\le2(|z_0|+r)+1=M$",
    "코시 부등식($n=2$): $|f''(z_0)|\\le\\frac{2!\\,M}{r^2}=\\frac{2(2|z_0|+2r+1)}{r^2}$",
    "$r\\to\\infty$ 이면 우변 $\\to0$ → 모든 $z_0$ 에서 $f''(z_0)=0$ → $f'$ 는 상수 $a$, $f(z)=az+b$ (리우빌 정리 증명과 같은 방법)"
   ]
  },
  {
   "id": "F4-100",
   "lv": 4,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 연습문제 유형 · 새 문제",
   "q": "기하급수 $\\displaystyle\\sum_{k=0}^\\infty\\left(\\frac{e^{i\\theta}}{2}\\right)^k$ 의 합을 구하고, 실수부와 허수부를 비교해 $\\displaystyle\\sum_{k=0}^\\infty\\frac{\\cos k\\theta}{2^k}$ 와 $\\displaystyle\\sum_{k=0}^\\infty\\frac{\\sin k\\theta}{2^k}$ 를 구하시오.",
   "hint": "공비 $z=\\frac{e^{i\\theta}}{2}$, $|z|=\\frac12$. $\\frac{1}{1-z}=\\frac{2}{2-\\cos\\theta-i\\sin\\theta}$ 의 분모를 실수로 만들어요. $(2-\\cos\\theta)^2+\\sin^2\\theta=5-4\\cos\\theta$.",
   "ans": "$\\displaystyle\\sum_{k=0}^\\infty\\frac{\\cos k\\theta}{2^k}=\\frac{4-2\\cos\\theta}{5-4\\cos\\theta}$, $\\ \\displaystyle\\sum_{k=0}^\\infty\\frac{\\sin k\\theta}{2^k}=\\frac{2\\sin\\theta}{5-4\\cos\\theta}$",
   "sol": [
    "$\\sum_{k=0}^\\infty z^k=\\frac{1}{1-\\frac12e^{i\\theta}}=\\frac{2}{(2-\\cos\\theta)-i\\sin\\theta}=\\frac{2\\left[(2-\\cos\\theta)+i\\sin\\theta\\right]}{5-4\\cos\\theta}$",
    "$z^k=\\frac{\\cos k\\theta+i\\sin k\\theta}{2^k}$ 이므로 실수부·허수부를 비교하면",
    "$\\sum\\frac{\\cos k\\theta}{2^k}=\\frac{4-2\\cos\\theta}{5-4\\cos\\theta}$, $\\ \\sum\\frac{\\sin k\\theta}{2^k}=\\frac{2\\sin\\theta}{5-4\\cos\\theta}$"
   ]
  },
  {
   "id": "F4-101",
   "lv": 4,
   "ch": 19,
   "sec": "19.1",
   "type": "19-laurent",
   "src": "Zill 19.1 연습문제 유형 · 새 문제",
   "q": "멱급수 $\\displaystyle\\sum_{k=1}^\\infty\\frac{k^k}{k!}z^k$ 의 수렴 반지름을 구하시오.",
   "hint": "비판정법: $\\frac{a_{k+1}}{a_k}=\\frac{(k+1)^{k+1}}{(k+1)!}\\cdot\\frac{k!}{k^k}=\\left(1+\\frac1k\\right)^k$.",
   "ans": "$R=\\dfrac1e$",
   "sol": [
    "$\\frac{a_{k+1}}{a_k}=\\frac{(k+1)^{k+1}}{(k+1)\\,k^k}=\\left(\\frac{k+1}{k}\\right)^k=\\left(1+\\frac1k\\right)^k\\to e$",
    "$\\frac1R=e$ → $R=\\frac1e$"
   ]
  },
  {
   "id": "F4-102",
   "lv": 4,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z^2-5z+6}$ 의 매클로린 급수의 일반항과 수렴 반지름을 구하시오.",
   "hint": "$\\frac{1}{(z-2)(z-3)}=\\frac{1}{z-3}-\\frac{1}{z-2}$ 로 나누고 각각 기하급수로 펼쳐요.",
   "ans": "$\\sum_{k=0}^\\infty\\left(\\dfrac{1}{2^{k+1}}-\\dfrac{1}{3^{k+1}}\\right)z^k$, 수렴 반지름 $2$",
   "sol": [
    "$-\\frac{1}{z-2}=\\frac12\\cdot\\frac{1}{1-z/2}=\\sum\\frac{z^k}{2^{k+1}}$ ($|z|\\lt 2$)",
    "$\\frac{1}{z-3}=-\\frac13\\cdot\\frac{1}{1-z/3}=-\\sum\\frac{z^k}{3^{k+1}}$ ($|z|\\lt 3$)",
    "합: $\\sum\\left(\\frac{1}{2^{k+1}}-\\frac{1}{3^{k+1}}\\right)z^k$, 두 조건을 모두 만족하는 $|z|\\lt 2$ (가까운 특이점 $z=2$)"
   ]
  },
  {
   "id": "F4-103",
   "lv": 4,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 연습문제 유형 · 새 문제",
   "q": "실수 $z$ 에서 $e^z\\cos z=\\operatorname{Re}\\,e^{(1+i)z}$ 임을 이용해 $f(z)=e^z\\cos z$ 의 매클로린 급수를 $z^4$ 항까지 구하시오.",
   "hint": "$e^{(1+i)z}=\\sum\\frac{(1+i)^k}{k!}z^k$ 의 계수의 실수부를 구해요. $(1+i)^2=2i$, $(1+i)^3=-2+2i$, $(1+i)^4=-4$.",
   "ans": "$1+z-\\dfrac{z^3}{3}-\\dfrac{z^4}{6}+\\cdots$ $\\ \\left(\\text{일반항 }\\dfrac{2^{k/2}\\cos\\frac{k\\pi}{4}}{k!}z^k\\right)$",
   "sol": [
    "$z^k$ 의 계수: $\\frac{\\operatorname{Re}(1+i)^k}{k!}=\\frac{(\\sqrt2)^k\\cos\\frac{k\\pi}{4}}{k!}$",
    "$k=0,1,2,3,4$: $1,\\ 1,\\ \\frac{0}{2},\\ \\frac{-2}{6},\\ \\frac{-4}{24}$",
    "$e^z\\cos z=1+z-\\frac{z^3}{3}-\\frac{z^4}{6}+\\cdots$ (두 급수가 실수축에서 같으므로 복소수 $z$ 에서도 성립)"
   ]
  },
  {
   "id": "F4-104",
   "lv": 4,
   "ch": 19,
   "sec": "19.2",
   "type": "19-laurent",
   "src": "Zill 19.2 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{1-z}$ 을 $z_0=-1$ 중심의 테일러 급수로 전개하고, 계수를 이용해 $f^{(10)}(-1)$ 을 구하시오.",
   "hint": "$1-z=2-(z+1)$. 테일러 계수는 $a_k=\\frac{f^{(k)}(z_0)}{k!}$ 이에요.",
   "ans": "$\\sum_{k=0}^\\infty\\dfrac{(z+1)^k}{2^{k+1}}\\ (|z+1|\\lt 2)$, $\\ f^{(10)}(-1)=\\dfrac{10!}{2^{11}}=\\dfrac{14175}{8}$",
   "sol": [
    "$\\frac{1}{1-z}=\\frac{1}{2-(z+1)}=\\frac12\\sum_{k=0}^\\infty\\left(\\frac{z+1}{2}\\right)^k=\\sum_{k=0}^\\infty\\frac{(z+1)^k}{2^{k+1}}$",
    "$a_{10}=\\frac{1}{2^{11}}=\\frac{f^{(10)}(-1)}{10!}$ → $f^{(10)}(-1)=\\frac{10!}{2^{11}}=\\frac{3628800}{2048}=\\frac{14175}{8}$"
   ]
  },
  {
   "id": "F4-105",
   "lv": 4,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z(z-1)(z-2)}$ 을 환형 영역 $1\\lt |z|\\lt 2$ 에서 로랑 급수로 전개하고, $\\dfrac1z$ 의 계수 $a_{-1}$ 을 이용해 양의 방향 원 $|z|=\\dfrac32$ 위의 $\\displaystyle\\oint f(z)\\,dz$ 를 구하시오.",
   "hint": "$f=\\frac{1}{2z}-\\frac{1}{z-1}+\\frac{1}{2(z-2)}$. $|z|>1$ 이라 가운데 항은 $\\frac1z$ 의 거듭제곱, $|z|\\lt 2$ 라 마지막 항은 $z$ 의 거듭제곱으로 펼쳐요.",
   "ans": "$f(z)=-\\dfrac{1}{2z}-\\displaystyle\\sum_{k=2}^\\infty\\frac{1}{z^k}-\\sum_{k=0}^\\infty\\frac{z^k}{2^{k+2}}$, $\\ a_{-1}=-\\dfrac12$, $\\ \\displaystyle\\oint f\\,dz=-\\pi i$",
   "sol": [
    "$-\\frac{1}{z-1}=-\\sum_{k=0}^\\infty\\frac{1}{z^{k+1}}$ ($|z|>1$), $\\ \\frac{1}{2(z-2)}=-\\sum_{k=0}^\\infty\\frac{z^k}{2^{k+2}}$ ($|z|\\lt 2$)",
    "$\\frac1z$ 의 계수: $\\frac12-1=-\\frac12$",
    "환형 영역 안의 닫힌 경로에서 $\\oint f\\,dz=2\\pi ia_{-1}=-\\pi i$ (경로 안의 유수 $\\operatorname{Res}(0)+\\operatorname{Res}(1)=\\frac12-1$ 과 일치)"
   ]
  },
  {
   "id": "F4-106",
   "lv": 4,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{e^z}{(z-1)^2}$ 을 $0\\lt |z-1|$ 에서 로랑 급수로 전개하고 $\\operatorname{Res}(f,1)$ 을 구하시오.",
   "hint": "$e^z=e\\cdot e^{z-1}=e\\sum\\frac{(z-1)^k}{k!}$ 로 $z=1$ 중심 급수를 만들어요.",
   "ans": "$e\\displaystyle\\sum_{k=0}^\\infty\\frac{(z-1)^{k-2}}{k!}=\\frac{e}{(z-1)^2}+\\frac{e}{z-1}+\\frac e2+\\cdots$, $\\ \\operatorname{Res}(f,1)=e$",
   "sol": [
    "$e^z=e\\,e^{z-1}=e\\left[1+(z-1)+\\frac{(z-1)^2}{2!}+\\cdots\\right]$",
    "$(z-1)^2$ 으로 나누면 $\\frac{e}{(z-1)^2}+\\frac{e}{z-1}+\\frac{e}{2}+\\frac{e(z-1)}{6}+\\cdots$",
    "$\\frac{1}{z-1}$ 의 계수 → $\\operatorname{Res}(f,1)=e$"
   ]
  },
  {
   "id": "F4-107",
   "lv": 4,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3·19.5 연습문제 유형 · 새 문제",
   "q": "$f(z)=(z+1)\\sin\\dfrac1z$ 의 $0\\lt |z|$ 에서의 로랑 급수를 $\\dfrac{1}{z^3}$ 항까지 쓰고, $z=0$ 의 특이점 종류와 양의 방향 원 $|z|=1$ 위의 $\\displaystyle\\oint f(z)\\,dz$ 를 구하시오.",
   "hint": "$\\sin\\frac1z=\\frac1z-\\frac{1}{3!z^3}+\\cdots$ 에 $(z+1)$ 을 곱해 같은 차수끼리 모아요.",
   "ans": "$1+\\dfrac1z-\\dfrac{1}{6z^2}-\\dfrac{1}{6z^3}+\\cdots$, 본질적 특이점, $\\displaystyle\\oint f\\,dz=2\\pi i$",
   "sol": [
    "$(z+1)\\left(\\frac1z-\\frac{1}{6z^3}+\\frac{1}{120z^5}-\\cdots\\right)=1+\\frac1z-\\frac{1}{6z^2}-\\frac{1}{6z^3}+\\cdots$",
    "음의 거듭제곱 항이 무한히 많아 본질적 특이점 (유수 공식은 못 쓰고 급수에서 읽어요)",
    "$\\operatorname{Res}(f,0)=1$ → $\\oint f\\,dz=2\\pi i$"
   ]
  },
  {
   "id": "F4-108",
   "lv": 4,
   "ch": 19,
   "sec": "19.3",
   "type": "19-laurent",
   "src": "Zill 19.3 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{1}{z^2+1}$ 을 $0\\lt |z-i|\\lt 2$ 에서 로랑 급수로 전개하시오. (처음 세 항과 일반항)",
   "hint": "$z^2+1=(z-i)(z+i)$, $\\ z+i=2i+(z-i)$. $\\frac{1}{z+i}=\\frac{1}{2i}\\cdot\\frac{1}{1+\\frac{z-i}{2i}}$ 을 기하급수로 펼쳐요.",
   "ans": "$\\displaystyle\\sum_{k=0}^\\infty\\frac{(-1)^k}{(2i)^{k+1}}(z-i)^{k-1}=-\\frac{i}{2(z-i)}+\\frac14+\\frac{i}{8}(z-i)-\\cdots$",
   "sol": [
    "$\\frac{1}{z+i}=\\frac{1}{2i}\\sum_{k=0}^\\infty\\left(-\\frac{z-i}{2i}\\right)^k=\\sum_{k=0}^\\infty\\frac{(-1)^k(z-i)^k}{(2i)^{k+1}}$ ($|z-i|\\lt 2$)",
    "$\\frac{1}{z-i}$ 을 곱해 $\\sum\\frac{(-1)^k}{(2i)^{k+1}}(z-i)^{k-1}$",
    "$k=0$: $\\frac{1}{2i}=-\\frac i2$, $\\ k=1$: $-\\frac{1}{(2i)^2}=\\frac14$, $\\ k=2$: $\\frac{1}{(2i)^3}=\\frac i8$. 수렴 범위 $2$ 는 다른 특이점 $-i$ 까지의 거리"
   ]
  },
  {
   "id": "F4-109",
   "lv": 4,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4–19.5 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{z}{\\sin z}$ 의 특이점을 모두 분류하고, 극점에서의 유수를 구하시오.",
   "hint": "$\\sin z=0$ 인 점은 $z=n\\pi$. $n=0$ 일 때는 분자도 $0$ 이라 따로 봐야 해요.",
   "ans": "$z=0$: 제거가능 특이점,&emsp;$z=n\\pi\\ (n\\ne0)$: 1차 극점, $\\operatorname{Res}(f,n\\pi)=(-1)^nn\\pi$",
   "sol": [
    "$z=0$: 분자·분모 모두 1차 영점 → 상쇄, $\\lim_{z\\to0}\\frac{z}{\\sin z}=1$ → 제거가능",
    "$z=n\\pi\\ (n\\ne0)$: 분모는 1차 영점, 분자 $n\\pi\\ne0$ → 1차 극점",
    "$\\operatorname{Res}(f,n\\pi)=\\frac{z}{\\cos z}\\Big|_{z=n\\pi}=\\frac{n\\pi}{(-1)^n}=(-1)^nn\\pi$"
   ]
  },
  {
   "id": "F4-110",
   "lv": 4,
   "ch": 19,
   "sec": "19.4",
   "type": "19-res",
   "src": "Zill 19.4 연습문제 유형 · 새 문제",
   "q": "$f(z)=\\dfrac{z\\left(e^z-1\\right)^2}{\\sin^3z}$ 의 특이점 $z=0$ 과 $z=\\pi$ 를 각각 분류하시오.",
   "hint": "각 점에서 분자의 영점 차수와 분모의 영점 차수를 세요. $e^z-1$ 과 $\\sin z$ 는 $z=0$ 에서 1차 영점이에요.",
   "ans": "$z=0$: 제거가능 특이점 (극한 $1$),&emsp;$z=\\pi$: 3차 극점",
   "sol": [
    "$z=0$: 분자 $z(e^z-1)^2$ 은 $1+2=3$ 차 영점, 분모 $\\sin^3z$ 도 3차 영점 → 상쇄되어 제거가능, $\\lim_{z\\to0}f=1$",
    "$z=\\pi$: 분모는 3차 영점, 분자 $\\pi(e^\\pi-1)^2\\ne0$ → 3차 극점"
   ]
  },
  {
   "id": "F4-111",
   "lv": 4,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 연습문제 유형 · 새 문제",
   "q": "$\\cot z=\\dfrac1z-\\dfrac z3-\\dfrac{z^3}{45}-\\cdots$ 를 이용해 $f(z)=\\dfrac{\\cot z}{z^2}$ 의 $z=0$ 에서의 유수를 구하고, 양의 방향 원 $|z|=1$ 위의 $\\displaystyle\\oint f(z)\\,dz$ 를 구하시오.",
   "hint": "$z=0$ 은 3차 극점이라 미분 공식보다 급수가 편해요. $\\frac{1}{z^2}$ 을 곱한 뒤 $\\frac1z$ 의 계수를 읽어요.",
   "ans": "$\\operatorname{Res}(f,0)=-\\dfrac13$, $\\ \\displaystyle\\oint f\\,dz=-\\dfrac{2\\pi i}{3}$",
   "sol": [
    "$\\frac{\\cot z}{z^2}=\\frac{1}{z^3}-\\frac{1}{3z}-\\frac{z}{45}-\\cdots$",
    "$\\frac1z$ 의 계수: $-\\frac13$",
    "$|z|=1$ 안의 특이점은 $z=0$ 뿐($\\pm\\pi$ 는 밖) → $2\\pi i\\cdot\\left(-\\frac13\\right)=-\\frac{2\\pi i}{3}$"
   ]
  },
  {
   "id": "F4-112",
   "lv": 4,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{z^5}{z^6-1}\\,dz$ 를 구하시오.",
   "hint": "$z^6=1$ 의 여섯 근이 모두 원 안에 있어요. 각 근 $z_k$ 에서 $\\operatorname{Res}=\\frac{g(z_k)}{h'(z_k)}=\\frac{z_k^5}{6z_k^5}$.",
   "ans": "$2\\pi i$",
   "sol": [
    "$z^6-1=0$ 의 근 $z_k$ ($k=0,\\dots,5$) 는 모두 $|z_k|=1\\lt 2$, 각각 1차 극점",
    "$\\operatorname{Res}(f,z_k)=\\frac{z_k^5}{6z_k^5}=\\frac16$ (근의 값과 무관)",
    "$2\\pi i\\cdot6\\cdot\\frac16=2\\pi i$"
   ]
  },
  {
   "id": "F4-113",
   "lv": 4,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z-1|=1$ 에 대하여 $\\displaystyle\\oint\\frac{dz}{z^4+1}$ 를 구하시오.",
   "hint": "$z^4=-1$ 의 근 $e^{\\pm i\\pi/4},\\ e^{\\pm3i\\pi/4}$ 중 원 $|z-1|=1$ 안에 있는 것은 오른쪽 반평면의 두 개예요. $\\operatorname{Res}=\\frac{1}{4z_0^3}=-\\frac{z_0}{4}$.",
   "ans": "$-\\dfrac{\\sqrt2}{2}\\pi i$",
   "sol": [
    "$|e^{\\pm i\\pi/4}-1|=2\\sin\\frac\\pi8\\lt 1$ (안), $\\ |e^{\\pm3i\\pi/4}-1|=2\\sin\\frac{3\\pi}8>1$ (밖)",
    "$\\operatorname{Res}(f,z_0)=\\frac{1}{4z_0^3}=\\frac{z_0}{4z_0^4}=-\\frac{z_0}{4}$",
    "합: $-\\frac14\\left(e^{i\\pi/4}+e^{-i\\pi/4}\\right)=-\\frac{\\sqrt2}{4}$ → $2\\pi i\\cdot\\left(-\\frac{\\sqrt2}{4}\\right)=-\\frac{\\sqrt2}{2}\\pi i$"
   ]
  },
  {
   "id": "F4-114",
   "lv": 4,
   "ch": 19,
   "sec": "19.5",
   "type": "19-res",
   "src": "Zill 19.5 연습문제 유형 · 새 문제",
   "q": "양의 방향 원 $|z|=2$ 에 대하여 $\\displaystyle\\oint\\frac{e^{1/z}}{z-1}\\,dz$ 를 구하시오.",
   "hint": "원 안의 특이점은 1차 극점 $z=1$ 과 본질적 특이점 $z=0$. $z=0$ 근처($|z|\\lt 1$)에서는 $\\frac{1}{z-1}=-\\sum z^j$ 와 $e^{1/z}=\\sum\\frac{1}{k!z^k}$ 를 곱해 $\\frac1z$ 의 계수를 모아요.",
   "ans": "$2\\pi i$",
   "sol": [
    "$\\operatorname{Res}(f,1)=e^{1/1}=e$",
    "$z=0$: $-\\left(\\sum_{j\\ge0}z^j\\right)\\left(\\sum_{k\\ge0}\\frac{1}{k!z^k}\\right)$ 에서 $\\frac1z$ 항은 $k=j+1$ 일 때 → 계수 $-\\sum_{k=1}^\\infty\\frac{1}{k!}=-(e-1)$",
    "$2\\pi i\\left[e-(e-1)\\right]=2\\pi i$"
   ]
  },
  {
   "id": "F4-115",
   "lv": 4,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 예제 유형 · 새 문제",
   "q": "복소적분을 이용해 $\\displaystyle\\int_0^{2\\pi}\\frac{d\\theta}{(5+4\\cos\\theta)^2}$ 를 구하시오.",
   "hint": "$z=e^{i\\theta}$: $5+4\\cos\\theta=\\frac{2z^2+5z+2}{z}$ → $\\oint\\frac{z\\,dz}{i(2z^2+5z+2)^2}=\\oint\\frac{z\\,dz}{4i\\left(z+\\frac12\\right)^2(z+2)^2}$. 단위원 안에는 2차 극점 $z=-\\frac12$.",
   "ans": "$\\dfrac{10\\pi}{27}$",
   "sol": [
    "$\\frac{1}{(5+4\\cos\\theta)^2}d\\theta=\\frac{z^2}{(2z^2+5z+2)^2}\\cdot\\frac{dz}{iz}=\\frac{z\\,dz}{4i\\left(z+\\frac12\\right)^2(z+2)^2}$",
    "$\\frac{d}{dz}\\frac{z}{(z+2)^2}=\\frac{2-z}{(z+2)^3}$ → $z=-\\frac12$ 에서 $\\frac{5/2}{27/8}=\\frac{20}{27}$ → $\\operatorname{Res}=\\frac{1}{4i}\\cdot\\frac{20}{27}=\\frac{5}{27i}$",
    "$2\\pi i\\cdot\\frac{5}{27i}=\\frac{10\\pi}{27}$"
   ]
  },
  {
   "id": "F4-116",
   "lv": 4,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 연습문제 유형 · 새 문제",
   "q": "복소적분을 이용해 $\\displaystyle\\int_0^{2\\pi}\\frac{\\cos2\\theta}{5-4\\cos\\theta}\\,d\\theta$ 를 구하시오.",
   "hint": "$\\cos2\\theta=\\frac{z^2+z^{-2}}{2}$, $\\cos\\theta=\\frac{z+z^{-1}}{2}$ → $\\oint\\frac{-(z^4+1)}{2iz^2(2z-1)(z-2)}dz$. 단위원 안의 극점은 $z=0$ (2차) 과 $z=\\frac12$.",
   "ans": "$\\dfrac\\pi6$",
   "sol": [
    "$\\frac{(z^4+1)/(2z^2)}{5-2(z+z^{-1})}\\cdot\\frac{dz}{iz}=\\frac{z^4+1}{2iz^2(-2z^2+5z-2)}dz=\\frac{-(z^4+1)}{2iz^2(2z-1)(z-2)}dz$",
    "$\\operatorname{Res}\\left(\\frac12\\right)=\\frac{-(17/16)}{2i\\cdot\\frac14\\cdot2\\cdot\\left(-\\frac32\\right)}=\\frac{17}{24i}$, $\\ \\operatorname{Res}(0)=-\\frac{1}{2i}\\cdot\\frac{d}{dz}\\frac{z^4+1}{2z^2-5z+2}\\Big|_0=-\\frac{1}{2i}\\cdot\\frac54=-\\frac{5}{8i}$",
    "$2\\pi i\\left(\\frac{17}{24i}-\\frac{15}{24i}\\right)=2\\pi\\cdot\\frac{1}{12}=\\frac\\pi6$"
   ]
  },
  {
   "id": "F4-117",
   "lv": 4,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 연습문제 유형 · 새 문제",
   "q": "유수 정리를 이용해 $\\displaystyle\\int_{-\\infty}^{\\infty}\\frac{\\cos x}{(x^2+1)^2}\\,dx$ 를 구하시오.",
   "hint": "$\\oint\\frac{e^{iz}}{(z^2+1)^2}dz$ 를 상반평면 반원에서 계산하고 실수부를 취해요. $z=i$ 는 2차 극점: $\\frac{d}{dz}\\frac{e^{iz}}{(z+i)^2}$.",
   "ans": "$\\dfrac\\pi e$",
   "sol": [
    "$\\frac{d}{dz}\\frac{e^{iz}}{(z+i)^2}=\\frac{e^{iz}\\left[i(z+i)-2\\right]}{(z+i)^3}$ → $z=i$: $\\frac{e^{-1}(-4)}{(2i)^3}=\\frac{e^{-1}}{2i}$",
    "$\\int_{-\\infty}^\\infty\\frac{e^{ix}}{(x^2+1)^2}dx=2\\pi i\\cdot\\frac{1}{2ie}=\\frac\\pi e$ (반원 위 적분은 $R\\to\\infty$ 에서 $0$)",
    "실수부: $\\int_{-\\infty}^\\infty\\frac{\\cos x}{(x^2+1)^2}dx=\\frac\\pi e$"
   ]
  },
  {
   "id": "F4-118",
   "lv": 4,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 연습문제 유형 · 새 문제",
   "q": "유수 정리를 이용해 $\\displaystyle\\int_0^\\infty\\frac{dx}{x^6+1}$ 을 구하시오.",
   "hint": "우함수라 $\\frac12\\int_{-\\infty}^\\infty$. 상반평면의 극점은 $e^{i\\pi/6},\\ i,\\ e^{5i\\pi/6}$ 이고 $\\operatorname{Res}=\\frac{1}{6z_0^5}=-\\frac{z_0}{6}$.",
   "ans": "$\\dfrac\\pi3$",
   "sol": [
    "$z^6=-1$ → 상반평면의 근 $z_0=e^{i\\pi/6},\\ e^{i\\pi/2},\\ e^{5i\\pi/6}$, $\\ \\operatorname{Res}=\\frac{1}{6z_0^5}=\\frac{z_0}{6z_0^6}=-\\frac{z_0}{6}$",
    "$z_0$ 의 합: $\\left(\\frac{\\sqrt3}{2}+\\frac i2\\right)+i+\\left(-\\frac{\\sqrt3}{2}+\\frac i2\\right)=2i$ → 유수의 합 $-\\frac i3$",
    "$\\int_{-\\infty}^\\infty\\frac{dx}{x^6+1}=2\\pi i\\cdot\\left(-\\frac i3\\right)=\\frac{2\\pi}{3}$ → $\\int_0^\\infty=\\frac\\pi3$"
   ]
  },
  {
   "id": "F4-119",
   "lv": 4,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 예제 (우회 경로) 유형 · 새 문제",
   "q": "우회 경로(실수축 위의 극점 $z=0$ 을 작은 반원으로 피해 가는 상반평면 경로)를 이용해 $\\text{P.V.}\\displaystyle\\int_{-\\infty}^\\infty\\frac{e^{ix}}{x}\\,dx$ 를 구하고, 이로부터 $\\displaystyle\\int_{-\\infty}^\\infty\\frac{\\sin x}{x}\\,dx$ 를 구하시오.",
   "hint": "실수축 위의 1차 극점은 유수의 절반만 기여해요: $\\text{P.V.}\\int=\\pi i\\operatorname{Res}(f,0)$ (상반평면에 다른 극점이 없을 때).",
   "ans": "$\\text{P.V.}\\displaystyle\\int_{-\\infty}^\\infty\\frac{e^{ix}}{x}dx=\\pi i$, $\\ \\displaystyle\\int_{-\\infty}^\\infty\\frac{\\sin x}{x}dx=\\pi$",
   "sol": [
    "$f(z)=\\frac{e^{iz}}{z}$: 닫힌 경로 안에 극점이 없어 $\\oint f=0$. 큰 반원 위 적분은 $R\\to\\infty$ 에서 $0$ (분모 차수 $\\ge$ 분자 차수 $+1$)",
    "작은 반원(시계 방향)의 기여는 $-\\pi i\\operatorname{Res}(f,0)=-\\pi i$ → $\\text{P.V.}\\int_{-\\infty}^\\infty\\frac{e^{ix}}{x}dx=\\pi i$",
    "허수부: $\\int_{-\\infty}^\\infty\\frac{\\sin x}{x}dx=\\pi$ (실수부 $\\text{P.V.}\\int\\frac{\\cos x}{x}dx=0$ 은 기함수라 당연)"
   ]
  },
  {
   "id": "F4-120",
   "lv": 4,
   "ch": 19,
   "sec": "19.6",
   "type": "19-indent",
   "src": "Zill 19.6 연습문제 (우회 경로) 유형 · 새 문제",
   "q": "우회 경로를 이용해 코시 주값 $\\text{P.V.}\\displaystyle\\int_{-\\infty}^\\infty\\frac{\\cos x}{x^2-1}\\,dx$ 를 구하시오.",
   "hint": "$f(z)=\\frac{e^{iz}}{z^2-1}$ 의 극점 $z=\\pm1$ 이 모두 실수축 위에 있어요. $\\text{P.V.}\\int f\\,dx=\\pi i\\left[\\operatorname{Res}(f,1)+\\operatorname{Res}(f,-1)\\right]$ 의 실수부를 취해요.",
   "ans": "$-\\pi\\sin1$",
   "sol": [
    "$\\operatorname{Res}(f,1)=\\frac{e^{i}}{2}$, $\\ \\operatorname{Res}(f,-1)=\\frac{e^{-i}}{-2}$",
    "$\\text{P.V.}\\int_{-\\infty}^\\infty\\frac{e^{ix}}{x^2-1}dx=\\pi i\\cdot\\frac{e^i-e^{-i}}{2}=\\pi i\\cdot i\\sin1=-\\pi\\sin1$",
    "이 값이 실수이므로 $\\text{P.V.}\\int\\frac{\\cos x}{x^2-1}dx=-\\pi\\sin1$ (사인 쪽은 기함수라 $0$)"
   ]
  }
 ]
};
