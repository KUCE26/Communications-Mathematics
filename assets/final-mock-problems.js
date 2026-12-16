/* 자동 생성 파일 — tools/final/mock_sets.py 를 고친 뒤 python3 tools/final/build_final.py 로 다시 만드세요. */
window.CM_MOCK = {
 "exam": "기말고사",
 "range": "Ch.12 · 15 · 17 – 19",
 "planNote": "문항은 교재 단원 순서(12 → 15 → 17 → 18 → 19)대로 놓았어요.",
 "topics": [
  [
   1,
   "직교함수·푸리에 급수 계수"
  ],
  [
   2,
   "반구간 전개(FCS·FSS)·급수의 합"
  ],
  [
   3,
   "푸리에 적분·특이적분 계산"
  ],
  [
   4,
   "푸리에(사인·코사인) 변환과 성질"
  ],
  [
   5,
   "복소수 극형식·n제곱근"
  ],
  [
   6,
   "코시-리만 방정식·해석성 판별"
  ],
  [
   7,
   "조화함수·조화켤레함수 복원"
  ],
  [
   8,
   "복소 로그·삼각·쌍곡선 방정식"
  ],
  [
   9,
   "복소 선적분·경로 무관성"
  ],
  [
   10,
   "코시 적분 공식(고계 도함수 포함)"
  ],
  [
   11,
   "테일러·로랑 급수 (환형 영역 전개)"
  ],
  [
   12,
   "고립 특이점 분류·영점과 극점의 상쇄"
  ],
  [
   13,
   "유수 계산·유수 정리"
  ],
  [
   14,
   "삼각함수 유리식 정적분 (단위원)"
  ],
  [
   15,
   "실수 이상적분·우회 경로(P.V.)"
  ]
 ],
 "sets": [
  {
   "id": "fa",
   "no": 1,
   "label": "A",
   "title": "모의고사 A세트",
   "focus": "15개 주제 · 10문항 · 각 10점",
   "lead": "기말 범위의 15개 주제를 10문항에 모두 담은 첫 번째 세트예요. |x| 의 푸리에 급수와 급수의 합으로 시작해서 사각 펄스의 푸리에 적분, 지수함수의 사인 변환, 세제곱근, 조화켤레함수, 복소 지수·로그 방정식, 역도함수와 코시 적분 공식, 로랑 급수, 2차 극점의 유수, 상반평면 반원으로 구하는 이상적분을 다뤄요. 권장 시간 합은 시험 시간(75–90분)에 맞췄어요.",
   "mins": 81,
   "problems": [
    {
     "id": "q1",
     "no": "1",
     "type": "푸리에 급수 · 무한급수 합",
     "ref": "12.2",
     "mins": 8,
     "topics": [
      [
       1,
       "직교함수·푸리에 급수 계수"
      ],
      [
       2,
       "반구간 전개(FCS·FSS)·급수의 합"
      ]
     ],
     "types": [
      [
       "12-fs",
       "푸리에 급수 전개 (대칭성 활용)",
       4
      ],
      [
       "12-half",
       "반구간 전개 (FCS·FSS)·무한급수 합",
       4
      ]
     ],
     "stem": "구간 $-\\pi \\lt  x \\lt  \\pi$에서 정의된 함수 <span class=\"nw\">$f(x) = |x|$에</span> 대하여",
     "parts": [
      [
       "a",
       "<span class=\"nw\">$f(x)$의</span> 푸리에 급수를 구하시오. [6점]"
      ],
      [
       "b",
       "(a)를 이용하여 무한급수 $\\displaystyle\\sum_{k=0}^{\\infty} \\frac{1}{(2k+1)^2}$의 값을 구하시오. [4점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$f(x) = \\frac{\\pi}{2} - \\frac{4}{\\pi}\\sum_{k=0}^{\\infty} \\frac{\\cos((2k+1)x)}{(2k+1)^2}$"
      ],
      [
       "b",
       "급수 합 $= \\frac{\\pi^2}{8}$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "<span class=\"nw\">$f(x)=|x|$는</span> 우함수이므로 <span class=\"nw\">$b_n = 0$입니다.</span>",
        "① $a_0 = \\frac{2}{\\pi}\\int_0^\\pi x\\,dx = \\pi \\implies \\frac{a_0}{2} = \\frac{\\pi}{2}\\text{.}$",
        "② $a_n = \\frac{2}{\\pi}\\int_0^\\pi x\\cos(nx)\\,dx = \\frac{2}{\\pi}\\left[\\frac{x\\sin nx}{n} + \\frac{\\cos nx}{n^2}\\right]_0^\\pi = \\frac{2((-1)^n - 1)}{\\pi n^2}\\text{.}$",
        "짝수항은 <span class=\"nw\">$0$이고</span> <span class=\"nw\">$n=2k+1$일</span> 때 $a_{2k+1} = -\\frac{4}{\\pi(2k+1)^2}$입니다."
       ]
      ],
      [
       "b",
       [
        "③ 연속점 <span class=\"nw\">$x=0$을</span> 대입하면 $0 = \\frac{\\pi}{2} - \\frac{4}{\\pi}\\sum_{k=0}^{\\infty}\\frac{1}{(2k+1)^2} \\implies \\sum_{k=0}^{\\infty}\\frac{1}{(2k+1)^2} = \\frac{\\pi^2}{8}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q2",
     "no": "2",
     "type": "푸리에 적분 · 특이적분 계산",
     "ref": "15.3",
     "mins": 7,
     "topics": [
      [
       3,
       "푸리에 적분·특이적분 계산"
      ]
     ],
     "types": [
      [
       "15-fint",
       "푸리에 적분 표현·특이적분 계산",
       4
      ]
     ],
     "stem": "함수 $f(x) = \\begin{cases} 1, &amp; |x| \\lt  1 \\\\ 0, &amp; |x| > 1 \\end{cases}$에 대하여",
     "parts": [
      [
       "a",
       "<span class=\"nw\">$f(x)$를</span> 푸리에 적분으로 나타내시오. [6점]"
      ],
      [
       "b",
       "(a)를 이용하여 $\\displaystyle\\int_0^{\\infty} \\frac{\\sin\\alpha \\cos(\\alpha/2)}{\\alpha}\\,d\\alpha$의 값을 구하시오. [4점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$f(x) \\sim \\frac{2}{\\pi}\\int_0^\\infty \\frac{\\sin\\alpha\\cos(\\alpha x)}{\\alpha}\\,d\\alpha$"
      ],
      [
       "b",
       "적분값 $= \\frac{\\pi}{2}$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "<span class=\"nw\">$f(x)$는</span> 우함수이므로 <span class=\"nw\">$B(\\alpha)=0$이고,</span> $A(\\alpha) = 2\\int_0^1 \\cos(\\alpha t)\\,dt = \\frac{2\\sin\\alpha}{\\alpha}$입니다.",
        "따라서 $f(x) \\sim \\frac{2}{\\pi}\\int_0^\\infty \\frac{\\sin\\alpha\\cos(\\alpha x)}{\\alpha}\\,d\\alpha\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "<span class=\"nw\">$x = \\frac{1}{2}$에서</span> <span class=\"nw\">$f$는</span> 연속이고 함숫값이 <span class=\"nw\">$1$이므로</span> $1 = \\frac{2}{\\pi}\\int_0^\\infty \\frac{\\sin\\alpha\\cos(\\alpha/2)}{\\alpha}\\,d\\alpha \\implies \\frac{\\pi}{2}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q3",
     "no": "3",
     "type": "푸리에 사인 변환 역산",
     "ref": "15.4",
     "mins": 7,
     "topics": [
      [
       4,
       "푸리에(사인·코사인) 변환과 성질"
      ]
     ],
     "types": [
      [
       "15-ftrans",
       "푸리에 변환·사인/코사인 변환 역산",
       4
      ]
     ],
     "stem": "<span class=\"nw\">$x > 0$에서</span> 정의된 함수 <span class=\"nw\">$f(x) = e^{-2x}$에</span> 대하여",
     "parts": [
      [
       "a",
       "푸리에 사인 변환 $\\mathcal{F}_s\\{f(x)\\}$를 구하시오. [5점]"
      ],
      [
       "b",
       "역변환 공식을 이용하여 $\\displaystyle\\int_0^{\\infty} \\frac{\\alpha\\sin(\\alpha x)}{\\alpha^2 + 4}\\,d\\alpha$ (<span class=\"nw\">$x > 0$)를</span> 계산하시오. [5점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$\\mathcal{F}_s\\{e^{-2x}\\} = \\frac{\\alpha}{\\alpha^2 + 4}$"
      ],
      [
       "b",
       "적분값 $= \\frac{\\pi}{2}e^{-2x}$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "부분적분 공식에 의해 $\\mathcal{F}_s\\{e^{-2x}\\} = \\int_0^\\infty e^{-2x}\\sin(\\alpha x)\\,dx = \\frac{\\alpha}{\\alpha^2 + 4}$입니다."
       ]
      ],
      [
       "b",
       [
        "사인 역변환 공식 $f(x) = \\frac{2}{\\pi}\\int_0^\\infty \\mathcal{F}_s\\{f\\}\\sin(\\alpha x)\\,d\\alpha$에 대입하면:",
        "$e^{-2x} = \\frac{2}{\\pi}\\int_0^\\infty \\frac{\\alpha}{\\alpha^2 + 4}\\sin(\\alpha x)\\,d\\alpha \\implies \\int_0^\\infty \\frac{\\alpha\\sin(\\alpha x)}{\\alpha^2 + 4}\\,d\\alpha = \\frac{\\pi}{2}e^{-2x}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q4",
     "no": "4",
     "type": "복소수 극형식 · n제곱근",
     "ref": "17.2",
     "mins": 7,
     "topics": [
      [
       5,
       "복소수 극형식·n제곱근"
      ]
     ],
     "types": [
      [
       "17-roots",
       "복소수 거듭제곱·n제곱근",
       4
      ]
     ],
     "stem": "복소수 <span class=\"nw\">$z = -8i$의</span> 세제곱근을 모두 구하여 직교형식(<span class=\"nw\">$a + bi$)으로</span> 나타내시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$w_0 = \\sqrt{3} - i,\\quad w_1 = 2i,\\quad w_2 = -\\sqrt{3} - i$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$-8i = 8\\left(\\cos\\left(-\\frac{\\pi}{2}\\right) + i\\sin\\left(-\\frac{\\pi}{2}\\right)\\right)$이므로 <span class=\"nw\">$r^{1/3} = 2$입니다.</span>",
        "$w_k = 2\\left[\\cos\\left(\\frac{-\\pi/2 + 2k\\pi}{3}\\right) + i\\sin\\left(\\frac{-\\pi/2 + 2k\\pi}{3}\\right)\\right]$ (<span class=\"nw\">$k=0,1,2$).</span>",
        "• $k=0$ ($\\theta = -\\frac{\\pi}{6}\\text{):}$ $2(\\frac{\\sqrt{3}}{2} - \\frac{1}{2}i) = \\sqrt{3} - i$",
        "• $k=1$ ($\\theta = \\frac{\\pi}{2}\\text{):}$ $2i$",
        "• $k=2$ ($\\theta = \\frac{7\\pi}{6}\\text{):}$ $2(-\\frac{\\sqrt{3}}{2} - \\frac{1}{2}i) = -\\sqrt{3} - i$"
       ]
      ]
     ]
    },
    {
     "id": "q5",
     "no": "5",
     "type": "조화함수 · 조화켤레함수 복원",
     "ref": "17.5",
     "mins": 8,
     "topics": [
      [
       6,
       "코시-리만 방정식·해석성 판별"
      ],
      [
       7,
       "조화함수·조화켤레함수 복원"
      ]
     ],
     "types": [
      [
       "17-cr",
       "코시-리만 방정식·해석성 판별",
       4
      ],
      [
       "17-harmonic",
       "조화함수·조화켤레함수",
       4
      ]
     ],
     "stem": "실함수 $u(x,y) = x^3 - 3xy^2 + 2y$에 대하여",
     "parts": [
      [
       "a",
       "<span class=\"nw\">$u$가</span> 조화함수(harmonic function)임을 보이시오. [3점]"
      ],
      [
       "b",
       "<span class=\"nw\">$v(0,0) = 1$을</span> 만족하는 조화켤레함수 <span class=\"nw\">$v(x,y)$를</span> 구하시오. [7점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$u_{xx} + u_{yy} = 6x - 6x = 0$이므로 조화함수"
      ],
      [
       "b",
       "$v(x,y) = 3x^2y - y^3 - 2x + 1$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "① <span class=\"nw\">$u_{xx} = 6x$,</span> $u_{yy} = -6x \\implies u_{xx} + u_{yy} = 0$이므로 조화함수입니다."
       ]
      ],
      [
       "b",
       [
        "② 코시-리만 방정식 $v_y = u_x = 3x^2 - 3y^2$을 <span class=\"nw\">$y$로</span> 적분하면 $v(x,y) = 3x^2y - y^3 + h(x)\\text{.}$",
        "③ $v_x = 6xy + h'(x) = -u_y = 6xy - 2 \\implies h'(x) = -2 \\implies h(x) = -2x + C\\text{.}$",
        "④ <span class=\"nw\">$v(0,0) = C = 1$이므로</span> $v(x,y) = 3x^2y - y^3 - 2x + 1\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q6",
     "no": "6",
     "type": "복소 지수·로그 방정식",
     "ref": "17.6",
     "mins": 8,
     "topics": [
      [
       8,
       "복소 로그·삼각·쌍곡선 방정식"
      ]
     ],
     "types": [
      [
       "17-trans",
       "복소 지수·삼각방정식",
       4
      ]
     ],
     "stem": "다음 물음에 답하시오.",
     "parts": [
      [
       "a",
       "복소 방정식 $e^{2z} = -1 + \\sqrt{3}i$의 모든 해 <span class=\"nw\">$z$를</span> 구하시오. [6점]"
      ],
      [
       "b",
       "주분지 로그 <span class=\"nw\">$\\text{Ln}(-e^2)$의</span> 값을 구하시오. [4점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$z = \\frac{1}{2}\\ln 2 + i\\left(\\frac{\\pi}{3} + n\\pi\\right)$ (<span class=\"nw\">$n \\in \\mathbb{Z}$)</span>"
      ],
      [
       "b",
       "$2 + \\pi i$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "<span class=\"nw\">$|-1+\\sqrt{3}i| = 2$,</span> $\\text{Arg}(-1+\\sqrt{3}i) = \\frac{2\\pi}{3}$이므로 $2z = \\ln(-1+\\sqrt{3}i) = \\ln 2 + i\\left(\\frac{2\\pi}{3} + 2n\\pi\\right)\\text{.}$ 양변을 <span class=\"nw\">$2$로</span> 나누면 $z = \\frac{1}{2}\\ln 2 + i\\left(\\frac{\\pi}{3} + n\\pi\\right)\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "<span class=\"nw\">$|-e^2| = e^2$,</span> $\\text{Arg}(-e^2) = \\pi$이므로 $\\text{Ln}(-e^2) = \\ln(e^2) + i\\pi = 2 + \\pi i\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q7",
     "no": "7",
     "type": "경로 무관성 · 코시 적분 공식",
     "ref": "18.3–4",
     "mins": 8,
     "topics": [
      [
       9,
       "복소 선적분·경로 무관성"
      ],
      [
       10,
       "코시 적분 공식(고계 도함수 포함)"
      ]
     ],
     "types": [
      [
       "18-path",
       "경로 무관성·역도함수 적분",
       4
      ],
      [
       "18-cif",
       "코시 적분 공식 적용",
       4
      ]
     ],
     "stem": "다음 두 복소 선적분을 계산하시오. (단, 닫힌 경로는 양의 방향이다.)",
     "parts": [
      [
       "a",
       "$\\displaystyle\\int_{i}^{1+i} z e^{z^2}\\,dz$ [4점]"
      ],
      [
       "b",
       "$\\displaystyle\\oint_{|z|=2} \\frac{\\cos(\\pi z)}{z^2 - 1}\\,dz$ [6점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$\\frac{1}{2}(e^{2i} - e^{-1})$"
      ],
      [
       "b",
       "$0$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "<span class=\"nw\">$z e^{z^2}$는</span> 전해석함수이므로 역도함수 $F(z) = \\frac{1}{2}e^{z^2}$을 대입하면 $\\frac{1}{2}\\big(e^{(1+i)^2} - e^{i^2}\\big) = \\frac{1}{2}(e^{2i} - e^{-1})\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "특이점 $z = 1, -1$ 모두 원 $|z|=2$ 내부에 있습니다. 유수정리(또는 부분분수 CIF)에 의해:",
        "$\\text{Res}(f, 1) = \\frac{\\cos\\pi}{2} = -\\frac{1}{2}\\text{,}$ $\\text{Res}(f, -1) = \\frac{\\cos(-\\pi)}{-2} = \\frac{1}{2}\\text{.}$",
        "합이 <span class=\"nw\">$0$이므로</span> 적분값은 $2\\pi i(-\\frac{1}{2} + \\frac{1}{2}) = 0\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q8",
     "no": "8",
     "type": "로랑 급수 (환형 영역 전개)",
     "ref": "19.3",
     "mins": 9,
     "topics": [
      [
       11,
       "테일러·로랑 급수 (환형 영역 전개)"
      ],
      [
       12,
       "고립 특이점 분류·영점과 극점의 상쇄"
      ]
     ],
     "types": [
      [
       "19-laurent",
       "환형 영역별 로랑 급수 전개",
       4
      ],
      [
       "19-res",
       "유수 계산·본질적 특이점 적분",
       4
      ]
     ],
     "stem": "함수 $f(z) = \\frac{1}{(z-1)(z-3)}$을 환형 영역 <span class=\"nw\">$1 \\lt  |z| \\lt  3$에서</span> 로랑 급수(Laurent series)로 전개하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$-\\frac{1}{2}\\sum_{k=0}^{\\infty} \\frac{z^k}{3^{k+1}} - \\frac{1}{2}\\sum_{k=1}^{\\infty} \\frac{1}{z^k}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "부분분수 분해: $f(z) = \\frac{1}{2}\\left(\\frac{1}{z-3} - \\frac{1}{z-1}\\right)\\text{.}$",
        "① <span class=\"nw\">$|z| \\lt  3$이므로</span> <span class=\"nw\">$|z/3| \\lt  1$:</span> $\\frac{1}{z-3} = -\\frac{1}{3}\\cdot\\frac{1}{1 - z/3} = -\\sum_{k=0}^\\infty \\frac{z^k}{3^{k+1}}\\text{.}$",
        "② <span class=\"nw\">$|z| > 1$이므로</span> <span class=\"nw\">$|1/z| \\lt  1$:</span> $-\\frac{1}{z-1} = -\\frac{1}{z}\\cdot\\frac{1}{1 - 1/z} = -\\sum_{k=0}^\\infty \\frac{1}{z^{k+1}} = -\\sum_{k=1}^\\infty \\frac{1}{z^k}\\text{.}$",
        "두 급수를 합치면 $-\\frac{1}{2}\\sum_{k=0}^\\infty \\frac{z^k}{3^{k+1}} - \\frac{1}{2}\\sum_{k=1}^\\infty \\frac{1}{z^k}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q9",
     "no": "9",
     "type": "코시 유수정리 (2차 극점)",
     "ref": "19.5",
     "mins": 9,
     "topics": [
      [
       13,
       "유수 계산·유수 정리"
      ]
     ],
     "types": [
      [
       "19-res",
       "유수 계산·본질적 특이점 적분",
       4
      ]
     ],
     "stem": "반시계 방향 원 <span class=\"nw\">$C: |z| = 2$에</span> 대하여 복소 선적분 $\\displaystyle\\oint_C \\frac{z^2 + 1}{(z-1)^2(z+4)}\\,dz$의 값을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$\\frac{16\\pi i}{25}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "특이점 중 <span class=\"nw\">$z = -4$는</span> $|z|=2$ 외부에 있고, <span class=\"nw\">$z = 1$만</span> 내부에 있는 2차 극점입니다.",
        "$\\text{Res}(f, 1) = \\lim_{z\\to 1}\\frac{d}{dz}\\left(\\frac{z^2+1}{z+4}\\right) = \\left.\\frac{2z(z+4) - (z^2+1)}{(z+4)^2}\\right|_{z=1} = \\frac{10 - 2}{25} = \\frac{8}{25}\\text{.}$",
        "코시 유수정리에 의해 $\\oint_C f(z)\\,dz = 2\\pi i \\cdot \\frac{8}{25} = \\frac{16\\pi i}{25}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q10",
     "no": "10",
     "type": "실수 유리함수 이상적분",
     "ref": "19.6",
     "mins": 10,
     "topics": [
      [
       14,
       "삼각함수 유리식 정적분 (단위원)"
      ],
      [
       15,
       "실수 이상적분·우회 경로(P.V.)"
      ]
     ],
     "types": [
      [
       "19-indent",
       "실수 이상적분·우회 경로(P.V.)",
       4
      ]
     ],
     "stem": "유수정리를 이용하여 실수 이상적분 $\\displaystyle\\int_{-\\infty}^{\\infty} \\frac{dx}{(x^2 + 1)(x^2 + 4)}$의 값을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$\\frac{\\pi}{6}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "상반평면(<span class=\"nw\">$\\text{Im}\\,z > 0$)에</span> 속한 단순극점은 <span class=\"nw\">$z = i$와</span> <span class=\"nw\">$z = 2i$입니다.</span>",
        "• $\\text{Res}(f, i) = \\lim_{z\\to i}\\frac{1}{(z+i)(z^2+4)} = \\frac{1}{(2i)(3)} = \\frac{1}{6i}\\text{.}$",
        "• $\\text{Res}(f, 2i) = \\lim_{z\\to 2i}\\frac{1}{(z^2+1)(z+2i)} = \\frac{1}{(-3)(4i)} = -\\frac{1}{12i}\\text{.}$",
        "따라서 $\\int_{-\\infty}^\\infty f(x)\\,dx = 2\\pi i\\left(\\frac{1}{6i} - \\frac{1}{12i}\\right) = 2\\pi i \\cdot \\frac{1}{12i} = \\frac{\\pi}{6}\\text{.}$"
       ]
      ]
     ]
    }
   ]
  },
  {
   "id": "fb",
   "no": 2,
   "label": "B",
   "title": "모의고사 B세트",
   "focus": "15개 주제 · 10문항 · 각 10점",
   "lead": "같은 15개 주제를 다른 조합으로 묶은 두 번째 세트예요. sin x 의 반구간 코사인 급수, 사각 펄스의 푸리에 변환, 코사인 변환으로 푸는 적분방정식, 복소 거듭제곱의 주값, z Re z 의 미분가능성, sin z = 2, 두 극점을 감싸는 코시 적분 공식, 특이점 분류와 유수, 세 인수 유리함수의 로랑 급수, 단위원 치환 정적분을 다뤄요. 권장 시간 합은 시험 시간(75–90분)에 맞췄어요.",
   "mins": 81,
   "problems": [
    {
     "id": "q1",
     "no": "1",
     "type": "반구간 코사인 급수 · 급수 합",
     "ref": "12.3",
     "mins": 8,
     "topics": [
      [
       1,
       "직교함수·푸리에 급수 계수"
      ],
      [
       2,
       "반구간 전개(FCS·FSS)·급수의 합"
      ]
     ],
     "types": [
      [
       "12-fs",
       "푸리에 급수 전개 (대칭성 활용)",
       4
      ],
      [
       "12-half",
       "반구간 전개 (FCS·FSS)·무한급수 합",
       4
      ]
     ],
     "stem": "구간 <span class=\"nw\">$0 \\lt  x \\lt  \\pi$에서</span> <span class=\"nw\">$f(x) = \\sin x$에</span> 대하여",
     "parts": [
      [
       "a",
       "<span class=\"nw\">$f$를</span> 푸리에 코사인 급수(FCS)로 전개하시오. [6점]"
      ],
      [
       "b",
       "(a)를 이용해 $\\displaystyle\\sum_{k=1}^{\\infty} \\frac{1}{4k^2 - 1}$의 값을 구하시오. [4점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$\\sin x = \\frac{2}{\\pi} - \\frac{4}{\\pi}\\sum_{k=1}^{\\infty} \\frac{\\cos(2kx)}{4k^2 - 1}$"
      ],
      [
       "b",
       "급수 합 $= \\frac{1}{2}$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "$a_0 = \\frac{2}{\\pi}\\int_0^\\pi \\sin x\\,dx = \\frac{4}{\\pi} \\implies \\frac{a_0}{2} = \\frac{2}{\\pi}\\text{.}$",
        "$a_n = \\frac{2}{\\pi}\\int_0^\\pi \\sin x\\cos(nx)\\,dx = \\frac{1}{\\pi}\\int_0^\\pi [\\sin((n+1)x) - \\sin((n-1)x)]\\,dx\\text{.}$",
        "<span class=\"nw\">$n=1$이면</span> <span class=\"nw\">$0$,</span> <span class=\"nw\">$n \\ge 2$일</span> 때 <span class=\"nw\">$n=2k$(짝수)이면</span> $a_{2k} = \\frac{1}{\\pi}\\left(\\frac{2}{2k+1} - \\frac{2}{2k-1}\\right) = -\\frac{4}{\\pi(4k^2-1)}\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "<span class=\"nw\">$x=0$을</span> 대입하면 $0 = \\frac{2}{\\pi} - \\frac{4}{\\pi}\\sum_{k=1}^\\infty \\frac{1}{4k^2-1} \\implies \\sum_{k=1}^\\infty \\frac{1}{4k^2-1} = \\frac{1}{2}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q2",
     "no": "2",
     "type": "푸리에 변환 · 사각 펄스",
     "ref": "15.3–4",
     "mins": 7,
     "topics": [
      [
       3,
       "푸리에 적분·특이적분 계산"
      ],
      [
       4,
       "푸리에(사인·코사인) 변환과 성질"
      ]
     ],
     "types": [
      [
       "15-fint",
       "푸리에 적분 표현·특이적분 계산",
       4
      ],
      [
       "15-ftrans",
       "푸리에 변환·사인/코사인 변환 역산",
       4
      ]
     ],
     "stem": "실수 <span class=\"nw\">$a > 0$에</span> 대하여 $f(x) = \\begin{cases} 1, &amp; |x| \\lt  a \\\\ 0, &amp; |x| > a \\end{cases}$의 푸리에 변환 $\\mathcal{F}\\{f(x)\\} = \\int_{-\\infty}^{\\infty} f(x)e^{i\\alpha x}\\,dx$를 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$F(\\alpha) = \\frac{2\\sin(\\alpha a)}{\\alpha}$ (<span class=\"nw\">$\\alpha \\ne 0$),</span> $\\ F(0) = 2a$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$F(\\alpha) = \\int_{-a}^a e^{i\\alpha x}\\,dx = \\left[\\frac{e^{i\\alpha x}}{i\\alpha}\\right]_{-a}^a = \\frac{e^{i\\alpha a} - e^{-i\\alpha a}}{i\\alpha} = \\frac{2\\sin(\\alpha a)}{\\alpha}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q3",
     "no": "3",
     "type": "푸리에 코사인 역변환 적분방정식",
     "ref": "15.4",
     "mins": 8,
     "topics": [
      [
       4,
       "푸리에(사인·코사인) 변환과 성질"
      ]
     ],
     "types": [
      [
       "15-ftrans",
       "푸리에 변환·사인/코사인 변환 역산",
       4
      ]
     ],
     "stem": "모든 <span class=\"nw\">$\\alpha > 0$에</span> 대하여 $\\displaystyle\\int_0^{\\infty} f(x)\\cos(\\alpha x)\\,dx = e^{-\\alpha}$를 만족하는 함수 $f(x)$ (<span class=\"nw\">$x > 0$)를</span> 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$f(x) = \\frac{2}{\\pi(1 + x^2)}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "좌변이 $\\mathcal{F}_c\\{f(x)\\} = e^{-\\alpha}$이므로, 푸리에 코사인 역변환 공식을 바로 적용합니다:",
        "$f(x) = \\frac{2}{\\pi}\\int_0^\\infty e^{-\\alpha}\\cos(\\alpha x)\\,d\\alpha = \\frac{2}{\\pi}\\cdot\\frac{1}{1 + x^2}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q4",
     "no": "4",
     "type": "복소 거듭제곱 주값",
     "ref": "17.6",
     "mins": 8,
     "topics": [
      [
       5,
       "복소수 극형식·n제곱근"
      ],
      [
       8,
       "복소 로그·삼각·쌍곡선 방정식"
      ]
     ],
     "types": [
      [
       "17-roots",
       "복소수 거듭제곱·n제곱근",
       4
      ],
      [
       "17-trans",
       "복소 지수·삼각방정식",
       4
      ]
     ],
     "stem": "복소 거듭제곱 <span class=\"nw\">$(-1 + i)^i$의</span> 주값(principal value)을 $a + bi$ 형태로 나타내시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$e^{-3\\pi/4}\\left[\\cos(\\ln\\sqrt{2}) + i\\sin(\\ln\\sqrt{2})\\right]$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "주값 정의에 의해 $(-1+i)^i = e^{i\\,\\text{Ln}(-1+i)}$입니다.",
        "<span class=\"nw\">$|-1+i| = \\sqrt{2}$,</span> $\\text{Arg}(-1+i) = \\frac{3\\pi}{4}$이므로 $\\text{Ln}(-1+i) = \\ln\\sqrt{2} + i\\frac{3\\pi}{4}\\text{.}$",
        "지수에 <span class=\"nw\">$i$를</span> 곱하면 $-\\frac{3\\pi}{4} + i\\ln\\sqrt{2}$이므로 $e^{-3\\pi/4}[\\cos(\\ln\\sqrt{2}) + i\\sin(\\ln\\sqrt{2})]\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q5",
     "no": "5",
     "type": "코시-리만 방정식 · 해석성 판별",
     "ref": "17.4",
     "mins": 8,
     "topics": [
      [
       6,
       "코시-리만 방정식·해석성 판별"
      ],
      [
       7,
       "조화함수·조화켤레함수 복원"
      ]
     ],
     "types": [
      [
       "17-cr",
       "코시-리만 방정식·해석성 판별",
       4
      ],
      [
       "17-harmonic",
       "조화함수·조화켤레함수",
       4
      ]
     ],
     "stem": "복소함수 $f(z) = z\\,\\text{Re}(z)$에 대하여 다음을 구하고 그 이유를 서술하시오.",
     "parts": [
      [
       "a",
       "<span class=\"nw\">$f$가</span> 미분가능한 점의 집합 [6점]"
      ],
      [
       "b",
       "<span class=\"nw\">$f$가</span> 해석적인 점의 집합 [4점]"
      ]
     ],
     "answer": [
      [
       "a",
       "원점 <span class=\"nw\">$z = 0$에서만</span> 미분가능 (<span class=\"nw\">$f'(0) = 0$)</span>"
      ],
      [
       "b",
       "어디에서도 해석적이지 않음(nowhere analytic)"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "<span class=\"nw\">$z = x + iy$로</span> 두면 $f(z) = (x+iy)x = x^2 + ixy\\text{,}$ 즉 <span class=\"nw\">$u = x^2$,</span> <span class=\"nw\">$v = xy$입니다.</span>",
        "코시-리만 방정식: $u_x = 2x = v_y = x \\implies x = 0\\text{,}$ 그리고 $u_y = 0 = -v_x = -y \\implies y = 0\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "편도함수들이 연속이므로 오직 한 점 <span class=\"nw\">$z = 0$에서만</span> 미분가능하며, <span class=\"nw\">$z=0$의</span> 어떤 열린 근방에서도 미분가능하지 않으므로 nowhere analytic입니다."
       ]
      ]
     ]
    },
    {
     "id": "q6",
     "no": "6",
     "type": "복소 삼각방정식",
     "ref": "17.7",
     "mins": 8,
     "topics": [
      [
       8,
       "복소 로그·삼각·쌍곡선 방정식"
      ]
     ],
     "types": [
      [
       "17-trans",
       "복소 지수·삼각방정식",
       4
      ]
     ],
     "stem": "복소 방정식 <span class=\"nw\">$\\sin z = 4$를</span> 만족하는 모든 복소수 <span class=\"nw\">$z$를</span> 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$z = \\frac{\\pi}{2} + 2n\\pi \\pm i\\ln(4 + \\sqrt{15})$ (<span class=\"nw\">$n \\in \\mathbb{Z}$)</span>"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$\\frac{e^{iz} - e^{-iz}}{2i} = 4 \\implies (e^{iz})^2 - 8i e^{iz} - 1 = 0\\text{.}$",
        "근의 공식에 의해 $e^{iz} = 4i \\pm \\sqrt{-16 + 1} = (4 \\pm \\sqrt{15})i\\text{.}$",
        "$4 \\pm \\sqrt{15} > 0$이므로 편각은 <span class=\"nw\">$\\frac{\\pi}{2}$입니다.</span>",
        "$iz = \\ln(4 \\pm \\sqrt{15}) + i\\left(\\frac{\\pi}{2} + 2n\\pi\\right) \\implies z = \\frac{\\pi}{2} + 2n\\pi - i\\ln(4 \\pm \\sqrt{15})\\text{.}$ $(4-\\sqrt{15})(4+\\sqrt{15})=1$ 이므로 $z = \\frac{\\pi}{2} + 2n\\pi \\pm i\\ln(4 + \\sqrt{15})\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q7",
     "no": "7",
     "type": "다중연결영역 · 코시 적분 공식",
     "ref": "18.4",
     "mins": 8,
     "topics": [
      [
       9,
       "복소 선적분·경로 무관성"
      ],
      [
       10,
       "코시 적분 공식(고계 도함수 포함)"
      ]
     ],
     "types": [
      [
       "18-path",
       "경로 무관성·역도함수 적분",
       4
      ],
      [
       "18-cif",
       "코시 적분 공식 적용",
       4
      ]
     ],
     "stem": "양의 방향 원 $C: \\left|z - \\frac{1}{2}\\right| = 1$에 대하여 $\\displaystyle\\oint_C \\frac{e^{z^2}}{z(z-1)^2}\\,dz$의 값을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$2\\pi i(1 + e)$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "원 <span class=\"nw\">$C$의</span> 중심은 <span class=\"nw\">$1/2$,</span> 반지름은 <span class=\"nw\">$1$이므로</span> <span class=\"nw\">$z = 0$과</span> $z = 1$ 모두 원 내부에 있습니다.",
        "• $\\text{Res}(f, 0) = \\lim_{z\\to 0}\\frac{e^{z^2}}{(z-1)^2} = 1\\text{.}$",
        "• $\\text{Res}(f, 1) = \\lim_{z\\to 1}\\frac{d}{dz}\\left(\\frac{e^{z^2}}{z}\\right) = \\left.\\frac{2z^2 e^{z^2} - e^{z^2}}{z^2}\\right|_{z=1} = e\\text{.}$",
        "따라서 적분값은 <span class=\"nw\">$2\\pi i(1 + e)$입니다.</span>"
       ]
      ]
     ]
    },
    {
     "id": "q8",
     "no": "8",
     "type": "고립 특이점 분류 · 영점-극점 상쇄",
     "ref": "19.3–4",
     "mins": 8,
     "topics": [
      [
       12,
       "고립 특이점 분류·영점과 극점의 상쇄"
      ],
      [
       13,
       "유수 계산·유수 정리"
      ]
     ],
     "types": [
      [
       "19-res",
       "유수 계산·본질적 특이점 적분",
       4
      ]
     ],
     "stem": "함수 $f(z) = \\frac{\\sin z}{z^3 - \\pi z^2}$의 모든 고립 특이점을 찾고, 각각의 특이점 유형(제거가능 특이점, <span class=\"nw\">$m$차</span> 극점 등)과 유수(Residue)를 구하시오.",
     "parts": [
      [
       "a",
       "모든 고립 특이점을 찾고, <span class=\"nw\">$z = 0$의</span> 유형과 유수 [5점]"
      ],
      [
       "b",
       "나머지 특이점의 유형과 유수 [5점]"
      ]
     ],
     "answer": [
      [
       "a",
       "고립 특이점 $z = 0,\\ \\pi$ · <span class=\"nw\">$z=0$은</span> 1차 극점, $\\text{Res}(f,0) = -\\frac{1}{\\pi}$"
      ],
      [
       "b",
       "<span class=\"nw\">$z=\\pi$는</span> 제거가능 특이점, $\\text{Res}(f,\\pi) = 0$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "분모 <span class=\"nw\">$z^2(z-\\pi) = 0$에서</span> 후보점은 <span class=\"nw\">$z = 0, \\pi$입니다.</span>",
        "<span class=\"nw\">$z = 0$:</span> 분자 <span class=\"nw\">$\\sin z$가</span> <span class=\"nw\">$1$차</span> 영점, 분모가 <span class=\"nw\">$2$차</span> 영점이므로 상쇄되어 <b>1차 극점(simple pole)</b>입니다. $\\text{Res}(f, 0) = \\lim_{z\\to 0}\\frac{\\sin z}{z(z-\\pi)} = -\\frac{1}{\\pi}\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "<span class=\"nw\">$z = \\pi$:</span> $\\lim_{z\\to\\pi}\\frac{\\sin z}{z^2(z-\\pi)} = \\lim_{z\\to\\pi}\\frac{\\cos z}{3z^2 - 2\\pi z} = -\\frac{1}{\\pi^2}$(유한)이므로 <b>제거가능 특이점(removable singularity)</b>이며 유수는 <span class=\"nw\">$0$입니다.</span>"
       ]
      ]
     ]
    },
    {
     "id": "q9",
     "no": "9",
     "type": "환형 영역 로랑 급수 전개",
     "ref": "19.3",
     "mins": 9,
     "topics": [
      [
       11,
       "테일러·로랑 급수 (환형 영역 전개)"
      ]
     ],
     "types": [
      [
       "19-laurent",
       "환형 영역별 로랑 급수 전개",
       4
      ]
     ],
     "stem": "함수 $f(z) = \\frac{1}{z(z-1)(z-2)}$을 환형 영역 <span class=\"nw\">$1 \\lt  |z| \\lt  2$에서</span> 로랑 급수로 전개하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$-\\frac{1}{2z} - \\sum_{k=2}^{\\infty} \\frac{1}{z^k} - \\sum_{k=0}^{\\infty} \\frac{z^k}{2^{k+2}}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "부분분수 분해: $f(z) = \\frac{1}{2z} - \\frac{1}{z-1} + \\frac{1}{2(z-2)}\\text{.}$",
        "• <span class=\"nw\">$|z| > 1$:</span> $-\\frac{1}{z-1} = -\\frac{1}{z}\\cdot\\frac{1}{1-1/z} = -\\sum_{k=1}^\\infty \\frac{1}{z^k}\\text{.}$",
        "• <span class=\"nw\">$|z| \\lt  2$:</span> $\\frac{1}{2(z-2)} = -\\frac{1}{4}\\cdot\\frac{1}{1-z/2} = -\\sum_{k=0}^\\infty \\frac{z^k}{2^{k+2}}\\text{.}$",
        "<span class=\"nw\">$\\frac{1}{2z}$와</span> <span class=\"nw\">$-\\frac{1}{z}$를</span> 합치면 $-\\frac{1}{2z} - \\sum_{k=2}^\\infty \\frac{1}{z^k} - \\sum_{k=0}^\\infty \\frac{z^k}{2^{k+2}}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q10",
     "no": "10",
     "type": "삼각함수 유리식 정적분",
     "ref": "19.6",
     "mins": 9,
     "topics": [
      [
       14,
       "삼각함수 유리식 정적분 (단위원)"
      ],
      [
       15,
       "실수 이상적분·우회 경로(P.V.)"
      ]
     ],
     "types": [
      [
       "19-indent",
       "실수 이상적분·우회 경로(P.V.)",
       4
      ]
     ],
     "stem": "단위원 $C: |z| = 1$ 위에서의 복소 선적분을 이용하여 정적분 $\\displaystyle\\int_0^{2\\pi} \\frac{\\cos 2\\theta}{5 - 4\\cos\\theta}\\,d\\theta$의 값을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$\\frac{\\pi}{6}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "<span class=\"nw\">$z = e^{i\\theta}$로</span> 두면 $\\cos\\theta = \\frac{z+z^{-1}}{2}\\text{,}$ $d\\theta = \\frac{dz}{iz}$이고 $\\cos 2\\theta = \\text{Re}(z^2)$입니다.",
        "주어진 적분 $= \\text{Re}\\oint_{|z|=1} \\frac{z^2}{5 - 2(z+z^{-1})}\\frac{dz}{iz} = \\text{Re}\\left[-\\frac{1}{i}\\oint_{|z|=1}\\frac{z^2}{(2z-1)(z-2)}\\,dz\\right]\\text{.}$",
        "단위원 내부 극점은 <span class=\"nw\">$z = \\frac{1}{2}$뿐이므로</span> $\\text{Res} = \\frac{(1/2)^2}{2(1/2 - 2)} = -\\frac{1}{12}\\text{.}$",
        "따라서 $\\text{Re}\\left[-\\frac{1}{i}\\cdot 2\\pi i\\left(-\\frac{1}{12}\\right)\\right] = \\frac{\\pi}{6}\\text{.}$"
       ]
      ]
     ]
    }
   ]
  },
  {
   "id": "fc",
   "no": 3,
   "label": "C",
   "title": "모의고사 C세트",
   "focus": "15개 주제 · 10문항 · 각 10점",
   "lead": "15개 주제를 세 번째 조합으로 묶은 세트예요. eˣ 의 푸리에 급수, e^(−a|x|) 의 푸리에 변환, 푸리에 변환의 미분 성질, ln(x²+y²) 의 조화켤레, cosh z = 1/2, 고계 도함수 코시 적분 공식, 켤레 z̄ 의 선적분, 중심을 옮긴 로랑 급수, 본질적 특이점의 유수, cos 2x 가 들어간 이상적분을 다뤄요. 권장 시간 합은 시험 시간(75–90분)에 맞췄어요.",
   "mins": 81,
   "problems": [
    {
     "id": "q1",
     "no": "1",
     "type": "지수함수의 푸리에 급수 · 급수 합",
     "ref": "12.2",
     "mins": 8,
     "topics": [
      [
       1,
       "직교함수·푸리에 급수 계수"
      ],
      [
       2,
       "반구간 전개(FCS·FSS)·급수의 합"
      ]
     ],
     "types": [
      [
       "12-fs",
       "푸리에 급수 전개 (대칭성 활용)",
       4
      ],
      [
       "12-half",
       "반구간 전개 (FCS·FSS)·무한급수 합",
       4
      ]
     ],
     "stem": "구간 $-\\pi \\lt  x \\lt  \\pi$에서 <span class=\"nw\">$f(x) = e^x$에</span> 대하여",
     "parts": [
      [
       "a",
       "<span class=\"nw\">$f$의</span> 푸리에 급수를 구하시오. [6점]"
      ],
      [
       "b",
       "(a)를 이용하여 $\\displaystyle\\sum_{n=1}^{\\infty} \\frac{(-1)^n}{n^2 + 1}$의 값을 구하시오. [4점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$e^x = \\frac{\\sinh\\pi}{\\pi} + \\frac{2\\sinh\\pi}{\\pi}\\sum_{n=1}^{\\infty} \\frac{(-1)^n}{n^2+1}(\\cos nx - n\\sin nx)$"
      ],
      [
       "b",
       "합 $= \\frac{\\pi}{2\\sinh\\pi} - \\frac{1}{2}$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "$a_0 = \\frac{1}{\\pi}\\int_{-\\pi}^\\pi e^x\\,dx = \\frac{e^\\pi - e^{-\\pi}}{\\pi} = \\frac{2\\sinh\\pi}{\\pi}\\text{.}$",
        "$a_n = \\frac{1}{\\pi}\\int_{-\\pi}^\\pi e^x\\cos(nx)\\,dx = \\frac{2(-1)^n\\sinh\\pi}{\\pi(n^2+1)}\\text{,}$ $b_n = -\\frac{2n(-1)^n\\sinh\\pi}{\\pi(n^2+1)}\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "<span class=\"nw\">$x = 0$을</span> 대입하면 $1 = \\frac{\\sinh\\pi}{\\pi} + \\frac{2\\sinh\\pi}{\\pi}\\sum_{n=1}^\\infty \\frac{(-1)^n}{n^2+1} \\implies \\frac{\\pi}{2\\sinh\\pi} - \\frac{1}{2}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q2",
     "no": "2",
     "type": "양측 지수함수 푸리에 변환",
     "ref": "15.4",
     "mins": 8,
     "topics": [
      [
       3,
       "푸리에 적분·특이적분 계산"
      ],
      [
       4,
       "푸리에(사인·코사인) 변환과 성질"
      ]
     ],
     "types": [
      [
       "15-fint",
       "푸리에 적분 표현·특이적분 계산",
       4
      ],
      [
       "15-ftrans",
       "푸리에 변환·사인/코사인 변환 역산",
       4
      ]
     ],
     "stem": "양수 <span class=\"nw\">$a > 0$에</span> 대하여 $f(x) = e^{-a|x|}$ ($-\\infty \\lt  x \\lt  \\infty\\text{)}$일 때",
     "parts": [
      [
       "a",
       "푸리에 변환 $\\mathcal{F}\\{f(x)\\}$를 구하시오. [5점]"
      ],
      [
       "b",
       "역변환을 이용하여 $\\displaystyle\\int_{-\\infty}^{\\infty} \\frac{\\cos(\\alpha x)}{a^2 + \\alpha^2}\\,d\\alpha$를 구하시오. [5점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$F(\\alpha) = \\frac{2a}{a^2 + \\alpha^2}$"
      ],
      [
       "b",
       "적분값 $= \\frac{\\pi}{a}e^{-a|x|}$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "$F(\\alpha) = \\int_{-\\infty}^0 e^{(a+i\\alpha)x}\\,dx + \\int_0^\\infty e^{-(a-i\\alpha)x}\\,dx = \\frac{1}{a+i\\alpha} + \\frac{1}{a-i\\alpha} = \\frac{2a}{a^2+\\alpha^2}\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "역변환 공식 $e^{-a|x|} = \\frac{1}{2\\pi}\\int_{-\\infty}^\\infty \\frac{2a}{a^2+\\alpha^2}e^{-i\\alpha x}\\,d\\alpha$에서 양변의 실수부를 취하면 $\\int_{-\\infty}^\\infty \\frac{\\cos(\\alpha x)}{a^2+\\alpha^2}\\,d\\alpha = \\frac{\\pi}{a}e^{-a|x|}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q3",
     "no": "3",
     "type": "푸리에 변환 미분 성질 (Zill 규약)",
     "ref": "15.4",
     "mins": 7,
     "topics": [
      [
       4,
       "푸리에(사인·코사인) 변환과 성질"
      ]
     ],
     "types": [
      [
       "15-ftrans",
       "푸리에 변환·사인/코사인 변환 역산",
       4
      ]
     ],
     "stem": "Zill 교재의 푸리에 변환 정의 $F(\\alpha) = \\int_{-\\infty}^{\\infty} f(x)e^{i\\alpha x}\\,dx$를 따를 때 ($\\lim_{|x|\\to\\infty} f(x) = 0$ 가정), 다음을 <span class=\"nw\">$F(\\alpha)$로</span> 나타내시오. ($\\lim_{|x|\\to\\infty} f'(x) = 0$ 도 가정)",
     "parts": [
      [
       "a",
       "$\\mathcal{F}\\{f'(x)\\}$ [5점]"
      ],
      [
       "b",
       "$\\mathcal{F}\\{f''(x)\\}$ [5점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$-i\\alpha F(\\alpha)$"
      ],
      [
       "b",
       "$-\\alpha^2 F(\\alpha)$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "부분적분: $\\int_{-\\infty}^\\infty f'(x)e^{i\\alpha x}\\,dx = \\big[f(x)e^{i\\alpha x}\\big]_{-\\infty}^\\infty - i\\alpha\\int_{-\\infty}^\\infty f(x)e^{i\\alpha x}\\,dx = -i\\alpha F(\\alpha)\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "(a)의 결과를 <span class=\"nw\">$f'$에</span> 한 번 더 적용합니다: $\\mathcal{F}\\{f''(x)\\} = -i\\alpha\\,\\mathcal{F}\\{f'(x)\\} = (-i\\alpha)^2 F(\\alpha) = -\\alpha^2 F(\\alpha)\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q4",
     "no": "4",
     "type": "조화켤레 · 복소 함수 복원",
     "ref": "17.5",
     "mins": 8,
     "topics": [
      [
       5,
       "복소수 극형식·n제곱근"
      ],
      [
       6,
       "코시-리만 방정식·해석성 판별"
      ],
      [
       7,
       "조화함수·조화켤레함수 복원"
      ]
     ],
     "types": [
      [
       "17-roots",
       "복소수 거듭제곱·n제곱근",
       4
      ],
      [
       "17-cr",
       "코시-리만 방정식·해석성 판별",
       4
      ],
      [
       "17-harmonic",
       "조화함수·조화켤레함수",
       4
      ]
     ],
     "stem": "우반평면 <span class=\"nw\">$x > 0$에서</span> 정의된 조화함수 $u(x,y) = \\ln(x^2 + y^2)$에 대하여",
     "parts": [
      [
       "a",
       "조화켤레함수 <span class=\"nw\">$v(x,y)$를</span> 구하시오. [4점]"
      ],
      [
       "b",
       "<span class=\"nw\">$f(z) = u + iv$를</span> 주분지 로그 <span class=\"nw\">$\\text{Ln}\\,z$를</span> 써서 나타내시오. [3점]"
      ],
      [
       "c",
       "코시-리만 방정식으로 <span class=\"nw\">$f$가</span> 우반평면 <span class=\"nw\">$x > 0$에서</span> 해석적임을 확인하시오. [3점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$v(x,y) = 2\\tan^{-1}\\!\\left(\\frac{y}{x}\\right) + C$"
      ],
      [
       "b",
       "$f(z) = 2\\,\\text{Ln}\\,z + iC$"
      ],
      [
       "c",
       "$u_x = v_y = \\frac{2x}{x^2+y^2}\\text{,}$ $\\ u_y = -v_x = \\frac{2y}{x^2+y^2}$가 $x > 0$ 전체에서 성립하고 편도함수가 연속 → 해석적"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "$v_y = u_x = \\frac{2x}{x^2+y^2}$을 <span class=\"nw\">$y$로</span> 적분하면 $v = 2\\tan^{-1}(y/x) + h(x)\\text{.}$",
        "$v_x = \\frac{-2y}{x^2+y^2} + h'(x) = -u_y = \\frac{-2y}{x^2+y^2} \\implies h'(x) = 0 \\implies h(x) = C\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "<span class=\"nw\">$x>0$에서</span> $\\text{Ln}\\,z = \\frac{1}{2}\\ln(x^2+y^2) + i\\tan^{-1}(y/x)$이므로 $f(z) = 2\\,\\text{Ln}\\,z + iC\\text{.}$"
       ]
      ],
      [
       "c",
       [
        "(a)의 <span class=\"nw\">$v$로</span> $u_x = \\frac{2x}{x^2+y^2} = v_y\\text{,}$ $\\ u_y = \\frac{2y}{x^2+y^2} = -v_x$입니다.",
        "네 편도함수가 열린 영역 <span class=\"nw\">$x > 0$에서</span> 연속이고 코시-리만 방정식이 그 영역 전체에서 성립하므로, <span class=\"nw\">$f$는</span> 우반평면에서 해석적입니다."
       ]
      ]
     ]
    },
    {
     "id": "q5",
     "no": "5",
     "type": "복소 쌍곡선 방정식",
     "ref": "17.7",
     "mins": 7,
     "topics": [
      [
       8,
       "복소 로그·삼각·쌍곡선 방정식"
      ]
     ],
     "types": [
      [
       "17-trans",
       "복소 지수·삼각방정식",
       4
      ]
     ],
     "stem": "복소 방정식 $\\cosh z = \\frac{1}{2}$의 모든 해 <span class=\"nw\">$z$를</span> 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$z = i\\left(\\pm\\frac{\\pi}{3} + 2n\\pi\\right)$ (<span class=\"nw\">$n \\in \\mathbb{Z}$)</span>"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$\\frac{e^z + e^{-z}}{2} = \\frac{1}{2} \\implies e^{2z} - e^z + 1 = 0 \\implies e^z = \\frac{1 \\pm \\sqrt{3}i}{2} = e^{\\pm i\\pi/3}\\text{.}$",
        "따라서 $z = \\ln(e^{\\pm i\\pi/3}) = i\\left(\\pm\\frac{\\pi}{3} + 2n\\pi\\right)$ (<span class=\"nw\">$n \\in \\mathbb{Z}$).</span>"
       ]
      ]
     ]
    },
    {
     "id": "q6",
     "no": "6",
     "type": "고계 코시 적분 공식",
     "ref": "18.4",
     "mins": 8,
     "topics": [
      [
       10,
       "코시 적분 공식(고계 도함수 포함)"
      ]
     ],
     "types": [
      [
       "18-cif",
       "코시 적분 공식 적용",
       4
      ]
     ],
     "stem": "반시계 방향 원 <span class=\"nw\">$C: |z| = 2$에</span> 대하여 $\\displaystyle\\oint_C \\frac{z^3 + 2z}{(z - i)^3}\\,dz$의 값을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$-6\\pi$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "<span class=\"nw\">$f(z) = z^3 + 2z$는</span> 전해석함수이고 <span class=\"nw\">$z_0 = i$는</span> $|z|=2$ 내부에 있습니다 (<span class=\"nw\">$n=2$).</span>",
        "<span class=\"nw\">$f'(z) = 3z^2 + 2$,</span> $f''(z) = 6z \\implies f''(i) = 6i\\text{.}$",
        "고계 코시 적분 공식에 의해 $\\frac{2\\pi i}{2!} f''(i) = \\pi i(6i) = -6\\pi\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q7",
     "no": "7",
     "type": "비해석 함수의 매개변수 선적분",
     "ref": "18.1–3",
     "mins": 8,
     "topics": [
      [
       9,
       "복소 선적분·경로 무관성"
      ]
     ],
     "types": [
      [
       "18-path",
       "경로 무관성·역도함수 적분",
       4
      ]
     ],
     "stem": "반원 경로 $C: z(t) = 2e^{it}$ (<span class=\"nw\">$0 \\le t \\le \\pi$)에</span> 대하여",
     "parts": [
      [
       "a",
       "$\\displaystyle\\int_C \\bar{z}\\,dz$를 계산하시오. [6점]"
      ],
      [
       "b",
       "왜 복소 선적분의 기본정리(역도함수 대입)를 사용할 수 없는지 서술하시오. [4점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$4\\pi i$"
      ],
      [
       "b",
       "<span class=\"nw\">$\\bar{z}$는</span> 코시-리만 방정식을 만족하지 않아 nowhere analytic하므로 역도함수가 존재하지 않음"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "매개변수화로 직접 계산하면 $\\int_0^\\pi (2e^{-it})(2ie^{it})\\,dt = \\int_0^\\pi 4i\\,dt = 4\\pi i\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "<span class=\"nw\">$\\bar{z} = x - iy$는</span> $u_x = 1 \\ne v_y = -1$이므로 어디에서도 미분가능하지 않아 역도함수가 존재하지 않습니다."
       ]
      ]
     ]
    },
    {
     "id": "q8",
     "no": "8",
     "type": "중심 이동 로랑 급수 전개",
     "ref": "19.3",
     "mins": 9,
     "topics": [
      [
       11,
       "테일러·로랑 급수 (환형 영역 전개)"
      ]
     ],
     "types": [
      [
       "19-laurent",
       "환형 영역별 로랑 급수 전개",
       4
      ]
     ],
     "stem": "함수 $f(z) = \\frac{1}{(z-1)^2}$을 중심이 <span class=\"nw\">$z_0 = 2$인</span> 영역 <span class=\"nw\">$|z - 2| > 1$에서</span> 로랑 급수로 전개하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$\\sum_{k=0}^{\\infty} \\frac{(-1)^k (k+1)}{(z-2)^{k+2}}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$w = z - 2$ (<span class=\"nw\">$|w| > 1$)로</span> 치환하면 <span class=\"nw\">$z - 1 = w + 1$입니다.</span>",
        "$\\frac{1}{(w+1)^2} = \\frac{1}{w^2(1 + 1/w)^2} = \\frac{1}{w^2}\\sum_{k=0}^\\infty (-1)^k (k+1)\\left(\\frac{1}{w}\\right)^k = \\sum_{k=0}^\\infty \\frac{(-1)^k (k+1)}{(z-2)^{k+2}}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q9",
     "no": "9",
     "type": "본질적 특이점 유수 계산",
     "ref": "19.5",
     "mins": 9,
     "topics": [
      [
       12,
       "고립 특이점 분류·영점과 극점의 상쇄"
      ],
      [
       13,
       "유수 계산·유수 정리"
      ]
     ],
     "types": [
      [
       "19-res",
       "유수 계산·본질적 특이점 적분",
       4
      ]
     ],
     "stem": "양의 방향 단위원 <span class=\"nw\">$C: |z| = 1$에</span> 대하여 $\\displaystyle\\oint_C z^3 e^{2/z^2}\\,dz$의 값을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$4\\pi i$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "<span class=\"nw\">$z=0$은</span> 본질적 특이점이므로 급수 전개로 <span class=\"nw\">$1/z$의</span> 계수를 찾습니다.",
        "$z^3 e^{2/z^2} = z^3\\left(1 + \\frac{2}{z^2} + \\frac{2^2}{2! z^4} + \\frac{2^3}{3! z^6} + \\cdots\\right) = z^3 + 2z + \\frac{2}{z} + \\frac{4}{3z^3} + \\cdots\\text{.}$",
        "<span class=\"nw\">$a_{-1} = 2$이므로</span> 적분값은 <span class=\"nw\">$2\\pi i(2) = 4\\pi i$.</span>"
       ]
      ]
     ]
    },
    {
     "id": "q10",
     "no": "10",
     "type": "푸리에형 실수 이상적분",
     "ref": "19.6",
     "mins": 9,
     "topics": [
      [
       14,
       "삼각함수 유리식 정적분 (단위원)"
      ],
      [
       15,
       "실수 이상적분·우회 경로(P.V.)"
      ]
     ],
     "types": [
      [
       "19-indent",
       "실수 이상적분·우회 경로(P.V.)",
       4
      ]
     ],
     "stem": "유수정리를 이용하여 이상적분 $\\displaystyle\\int_0^{\\infty} \\frac{\\cos(2x)}{x^2 + 9}\\,dx$의 값을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$\\frac{\\pi e^{-6}}{6}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "우함수 성질에 의해 $\\frac{1}{2}\\int_{-\\infty}^\\infty \\frac{\\cos(2x)}{x^2+9}\\,dx = \\frac{1}{2}\\text{Re}\\oint_{C_R} \\frac{e^{2iz}}{z^2+9}\\,dz\\text{.}$",
        "상반평면 극점은 <span class=\"nw\">$z = 3i$뿐이며</span> $\\text{Res}\\left(\\frac{e^{2iz}}{z^2+9}, 3i\\right) = \\frac{e^{2i(3i)}}{6i} = \\frac{e^{-6}}{6i}\\text{.}$",
        "따라서 $\\frac{1}{2}\\text{Re}\\left(2\\pi i \\cdot \\frac{e^{-6}}{6i}\\right) = \\frac{\\pi e^{-6}}{6}\\text{.}$"
       ]
      ]
     ]
    }
   ]
  },
  {
   "id": "fd",
   "no": 4,
   "label": "D",
   "title": "모의고사 D세트",
   "focus": "15개 주제 · 10문항 · 각 10점",
   "lead": "15개 주제를 네 번째 조합으로 묶은 세트예요. 상수함수의 사인 급수와 라이프니츠 급수, 삼각 펄스의 코사인 적분, 사인 변환의 연산 성질, −4 의 네제곱근, |z|² 의 해석성, tan z = i 의 해가 없음 보이기, 세 단순극점의 코시 적분 공식, 로랑 급수, 1/(z² sin z) 의 유수, 우회 경로로 구하는 디리클레 적분을 다뤄요. 권장 시간 합은 시험 시간(75–90분)에 맞췄어요.",
   "mins": 81,
   "problems": [
    {
     "id": "q1",
     "no": "1",
     "type": "반구간 사인 급수 · 라이프니츠 급수",
     "ref": "12.3",
     "mins": 7,
     "topics": [
      [
       1,
       "직교함수·푸리에 급수 계수"
      ],
      [
       2,
       "반구간 전개(FCS·FSS)·급수의 합"
      ]
     ],
     "types": [
      [
       "12-fs",
       "푸리에 급수 전개 (대칭성 활용)",
       4
      ],
      [
       "12-half",
       "반구간 전개 (FCS·FSS)·무한급수 합",
       4
      ]
     ],
     "stem": "구간 <span class=\"nw\">$0 \\lt  x \\lt  L$에서</span> 상수함수 <span class=\"nw\">$f(x) = 1$에</span> 대하여",
     "parts": [
      [
       "a",
       "<span class=\"nw\">$f$를</span> 푸리에 사인 급수(FSS)로 전개하시오. [6점]"
      ],
      [
       "b",
       "<span class=\"nw\">$x = \\frac{L}{2}$를</span> 대입해 $\\displaystyle\\sum_{k=0}^{\\infty} \\frac{(-1)^k}{2k+1}$의 값을 구하시오. [4점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$1 = \\frac{4}{\\pi}\\sum_{k=0}^{\\infty} \\frac{1}{2k+1}\\sin\\frac{(2k+1)\\pi x}{L}$"
      ],
      [
       "b",
       "급수 합 $= \\frac{\\pi}{4}$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "$b_n = \\frac{2}{L}\\int_0^L \\sin\\frac{n\\pi x}{L}\\,dx = \\frac{2(1 - (-1)^n)}{n\\pi}$이므로 홀수항(<span class=\"nw\">$n=2k+1$)만</span> 남습니다.",
        "$1 = \\frac{4}{\\pi}\\sum_{k=0}^\\infty \\frac{1}{2k+1}\\sin\\frac{(2k+1)\\pi x}{L}\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "<span class=\"nw\">$x = L/2$를</span> 대입하면 $\\sin\\frac{(2k+1)\\pi}{2} = (-1)^k$이므로 $\\sum_{k=0}^\\infty \\frac{(-1)^k}{2k+1} = \\frac{\\pi}{4}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q2",
     "no": "2",
     "type": "푸리에 코사인 적분 · 특이적분",
     "ref": "15.3",
     "mins": 8,
     "topics": [
      [
       3,
       "푸리에 적분·특이적분 계산"
      ]
     ],
     "types": [
      [
       "15-fint",
       "푸리에 적분 표현·특이적분 계산",
       4
      ]
     ],
     "stem": "$f(x) = \\begin{cases} 1 - x, &amp; 0 \\lt  x \\lt  1 \\\\ 0, &amp; x > 1 \\end{cases}$에 대하여",
     "parts": [
      [
       "a",
       "푸리에 코사인 적분 표현을 구하시오. [6점]"
      ],
      [
       "b",
       "(a)를 이용하여 $\\displaystyle\\int_0^{\\infty} \\frac{1 - \\cos\\alpha}{\\alpha^2}\\,d\\alpha$의 값을 구하시오. [4점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$f(x) = \\frac{2}{\\pi}\\int_0^\\infty \\frac{1 - \\cos\\alpha}{\\alpha^2}\\cos(\\alpha x)\\,d\\alpha$"
      ],
      [
       "b",
       "적분값 $= \\frac{\\pi}{2}$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "$A_1(\\alpha) = \\int_0^1 (1-x)\\cos(\\alpha x)\\,dx = \\left[\\frac{(1-x)\\sin(\\alpha x)}{\\alpha}\\right]_0^1 + \\frac{1}{\\alpha}\\int_0^1 \\sin(\\alpha x)\\,dx = \\frac{1 - \\cos\\alpha}{\\alpha^2}\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "우함수 확장은 <span class=\"nw\">$x=0$에서</span> 연속(<span class=\"nw\">$f(0)=1$)이므로</span> $1 = \\frac{2}{\\pi}\\int_0^\\infty \\frac{1-\\cos\\alpha}{\\alpha^2}\\,d\\alpha \\implies \\frac{\\pi}{2}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q3",
     "no": "3",
     "type": "푸리에 사인 변환의 연산 성질",
     "ref": "15.4",
     "mins": 8,
     "topics": [
      [
       4,
       "푸리에(사인·코사인) 변환과 성질"
      ]
     ],
     "types": [
      [
       "15-ftrans",
       "푸리에 변환·사인/코사인 변환 역산",
       4
      ]
     ],
     "stem": "성질 $\\mathcal{F}_s\\{f''(x)\\} = -\\alpha^2 F(\\alpha) + \\alpha f(0)$ ($F(\\alpha) = \\mathcal{F}_s\\{f(x)\\} = \\int_0^\\infty f(x)\\sin\\alpha x\\,dx\\text{)}$를 이용하여 $f(x) = e^{-3x}$ (<span class=\"nw\">$x>0$)의</span> 푸리에 사인 변환을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$\\mathcal{F}_s\\{e^{-3x}\\} = \\frac{\\alpha}{\\alpha^2+9}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$f''(x) = 9e^{-3x} = 9f(x)$이고 <span class=\"nw\">$f(0) = 1$이므로,</span> 양변에 사인 변환을 취하면 $9F(\\alpha) = -\\alpha^2 F(\\alpha) + \\alpha\\text{.}$",
        "$(\\alpha^2+9)F(\\alpha) = \\alpha$이므로 $F(\\alpha) = \\frac{\\alpha}{\\alpha^2+9}\\text{.}$ (정의대로 적분해도 $\\int_0^\\infty e^{-3x}\\sin\\alpha x\\,dx = \\frac{\\alpha}{\\alpha^2+9}\\text{.)}$"
       ]
      ]
     ]
    },
    {
     "id": "q4",
     "no": "4",
     "type": "음의 실수의 n제곱근",
     "ref": "17.2",
     "mins": 7,
     "topics": [
      [
       5,
       "복소수 극형식·n제곱근"
      ]
     ],
     "types": [
      [
       "17-roots",
       "복소수 거듭제곱·n제곱근",
       4
      ]
     ],
     "stem": "복소수 <span class=\"nw\">$z = -4$의</span> 네제곱근을 모두 구하여 직교형식으로 나타내시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$1 + i,\\quad -1 + i,\\quad -1 - i,\\quad 1 - i$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "<span class=\"nw\">$-4 = 4e^{i\\pi}$이므로</span> $r^{1/4} = 4^{1/4} = \\sqrt{2}\\text{,}$ 편각은 $\\frac{\\pi + 2k\\pi}{4} = \\frac{\\pi}{4} + \\frac{k\\pi}{2}$ (<span class=\"nw\">$k=0,1,2,3$).</span>",
        "따라서 $\\sqrt{2}\\left(\\pm\\frac{1}{\\sqrt{2}} \\pm \\frac{i}{\\sqrt{2}}\\right) = \\pm 1 \\pm i$ (4개 모두)."
       ]
      ]
     ]
    },
    {
     "id": "q5",
     "no": "5",
     "type": "절댓값 제곱이 든 함수의 해석성 증명",
     "ref": "17.4",
     "mins": 8,
     "topics": [
      [
       6,
       "코시-리만 방정식·해석성 판별"
      ],
      [
       7,
       "조화함수·조화켤레함수 복원"
      ]
     ],
     "types": [
      [
       "17-cr",
       "코시-리만 방정식·해석성 판별",
       4
      ],
      [
       "17-harmonic",
       "조화함수·조화켤레함수",
       4
      ]
     ],
     "stem": "함수 $f(z) = |z|^2 - 2\\bar z$에 대하여",
     "parts": [
      [
       "a",
       "미분가능한 점을 모두 찾고, 그 점에서 <span class=\"nw\">$f'(z)$를</span> 구하시오. [5점]"
      ],
      [
       "b",
       "이 함수가 복소평면의 어느 영역에서도 해석적이지 않음을 코시-리만 방정식을 이용해 증명하시오. [5점]"
      ]
     ],
     "answer": [
      [
       "a",
       "<span class=\"nw\">$z = 2$에서만</span> 미분가능, $f'(2)=2$"
      ],
      [
       "b",
       "열린 근방을 포함하지 않으므로 nowhere analytic"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "$f(z) = x^2 + y^2 - 2(x - iy)$에서 $u = x^2 + y^2 - 2x, v = 2y\\text{.}$",
        "C-R 방정식: $u_x = 2x - 2 = v_y = 2 \\implies x=2\\text{,}$ $u_y = 2y = -v_x = 0 \\implies y=0\\text{.}$",
        "편도함수가 연속이므로 <span class=\"nw\">$z=2$에서</span> 미분가능하고 $f'(2) = u_x + iv_x = 2\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "따라서 $z=2$ 한 점에서만 미분가능하며, 어떤 열린 원판 위에서도 미분가능하지 않으므로 nowhere analytic입니다."
       ]
      ]
     ]
    },
    {
     "id": "q6",
     "no": "6",
     "type": "복소 삼각방정식의 해 존재성",
     "ref": "17.7",
     "mins": 8,
     "topics": [
      [
       8,
       "복소 로그·삼각·쌍곡선 방정식"
      ]
     ],
     "types": [
      [
       "17-trans",
       "복소 지수·삼각방정식",
       4
      ]
     ],
     "stem": "복소 방정식 <span class=\"nw\">$\\tan z = i$를</span> 만족하는 복소수 <span class=\"nw\">$z$가</span> 존재하지 않음을 대수적으로 증명하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "<span class=\"nw\">$e^{2iz} = -1$이</span> 모순으로 소거되어 $1 = -1$ (또는 <span class=\"nw\">$e^{iz}=0$)에</span> 도달하므로 해 없음"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$\\tan z = \\frac{\\sin z}{\\cos z} = \\frac{1}{i}\\frac{e^{iz} - e^{-iz}}{e^{iz} + e^{-iz}} = i$에서 양변에 $i(e^{iz} + e^{-iz})$를 곱하면:",
        "$e^{iz} - e^{-iz} = -(e^{iz} + e^{-iz}) \\implies 2e^{iz} = 0 \\implies e^{iz} = 0\\text{.}$",
        "그러나 모든 <span class=\"nw\">$w \\in \\mathbb{C}$에</span> 대해 $|e^w| = e^{\\text{Re}\\,w} > 0$이므로 해가 존재하지 않습니다."
       ]
      ]
     ]
    },
    {
     "id": "q7",
     "no": "7",
     "type": "다중 극점 코시 적분 공식",
     "ref": "18.4",
     "mins": 9,
     "topics": [
      [
       9,
       "복소 선적분·경로 무관성"
      ],
      [
       10,
       "코시 적분 공식(고계 도함수 포함)"
      ]
     ],
     "types": [
      [
       "18-path",
       "경로 무관성·역도함수 적분",
       4
      ],
      [
       "18-cif",
       "코시 적분 공식 적용",
       4
      ]
     ],
     "stem": "양의 방향 원 <span class=\"nw\">$C: |z| = 3$에</span> 대하여 $\\displaystyle\\oint_C \\frac{e^z}{(z^2 + 4)(z - 1)}\\,dz$의 값을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$\\frac{\\pi i}{5}(2e - 2\\cos 2 - \\sin 2)$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "극점 $z = 1, 2i, -2i$ 모두 $|z|=3$ 내부에 있습니다.",
        "• $\\text{Res}(f, 1) = \\frac{e}{5}$",
        "• $\\text{Res}(f, 2i) = \\frac{e^{2i}}{(4i)(2i-1)} = \\frac{e^{2i}(-2+i)}{20}$",
        "• $\\text{Res}(f, -2i) = \\frac{e^{-2i}}{(-4i)(-2i-1)} = \\frac{e^{-2i}(-2-i)}{20}$",
        "세 유수의 합 $= \\frac{e}{5} + \\frac{-2(e^{2i}+e^{-2i}) + i(e^{2i}-e^{-2i})}{20} = \\frac{e}{5} - \\frac{2\\cos 2 + \\sin 2}{10}\\text{.}$",
        "<span class=\"nw\">$2\\pi i$를</span> 곱하면 $\\frac{\\pi i}{5}(2e - 2\\cos 2 - \\sin 2)\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q8",
     "no": "8",
     "type": "환형 영역 로랑 급수 전개",
     "ref": "19.3",
     "mins": 8,
     "topics": [
      [
       11,
       "테일러·로랑 급수 (환형 영역 전개)"
      ]
     ],
     "types": [
      [
       "19-laurent",
       "환형 영역별 로랑 급수 전개",
       4
      ]
     ],
     "stem": "함수 $f(z) = \\frac{z}{(z+1)(z+2)}$를 환형 영역 <span class=\"nw\">$1 \\lt  |z| \\lt  2$에서</span> 로랑 급수로 전개하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$\\sum_{k=1}^{\\infty} \\frac{(-1)^k}{z^k} + \\sum_{k=0}^{\\infty} (-1)^k \\frac{z^k}{2^k}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "부분분수: $f(z) = \\frac{-1}{z+1} + \\frac{2}{z+2}\\text{.}$",
        "• <span class=\"nw\">$|z| > 1$:</span> $-\\frac{1}{z+1} = -\\frac{1}{z}\\cdot\\frac{1}{1+1/z} = \\sum_{k=0}^\\infty \\frac{(-1)^{k+1}}{z^{k+1}} = \\sum_{k=1}^\\infty \\frac{(-1)^k}{z^k}\\text{.}$",
        "• <span class=\"nw\">$|z| \\lt  2$:</span> $\\frac{2}{z+2} = \\frac{1}{1+z/2} = \\sum_{k=0}^\\infty (-1)^k \\frac{z^k}{2^k}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q9",
     "no": "9",
     "type": "고차 극점 급수 나눗셈 유수",
     "ref": "19.5",
     "mins": 9,
     "topics": [
      [
       12,
       "고립 특이점 분류·영점과 극점의 상쇄"
      ],
      [
       13,
       "유수 계산·유수 정리"
      ]
     ],
     "types": [
      [
       "19-res",
       "유수 계산·본질적 특이점 적분",
       4
      ]
     ],
     "stem": "양의 방향 원 <span class=\"nw\">$C: |z| = 2$에</span> 대하여 $\\displaystyle\\oint_C \\frac{1}{z^2 \\sin z}\\,dz$의 값을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$\\frac{\\pi i}{3}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$|z|=2$ 내부에서 분모가 <span class=\"nw\">$0$이</span> 되는 점은 <span class=\"nw\">$z=0$뿐입니다</span> (<span class=\"nw\">$|\\pm\\pi| > 2$).</span>",
        "$z^2\\sin z = z^3\\left(1 - \\frac{z^2}{6} + \\cdots\\right)$이므로 <span class=\"nw\">$z=0$은</span> 3차 극점입니다.",
        "기하급수로 역수를 취하면 $\\frac{1}{z^2\\sin z} = \\frac{1}{z^3}\\left(1 + \\frac{z^2}{6} + O(z^4)\\right) = \\frac{1}{z^3} + \\frac{1}{6z} + O(z)\\text{.}$",
        "유수 $a_{-1} = \\frac{1}{6}$이므로 적분값은 $2\\pi i \\cdot \\frac{1}{6} = \\frac{\\pi i}{3}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q10",
     "no": "10",
     "type": "Indented Contour 디리클레 적분 유도",
     "ref": "19.6",
     "mins": 9,
     "topics": [
      [
       14,
       "삼각함수 유리식 정적분 (단위원)"
      ],
      [
       15,
       "실수 이상적분·우회 경로(P.V.)"
      ]
     ],
     "types": [
      [
       "19-indent",
       "실수 이상적분·우회 경로(P.V.)",
       4
      ]
     ],
     "stem": "원점 <span class=\"nw\">$z=0$을</span> 작은 반원 <span class=\"nw\">$C_r$로</span> 우회하는 상반평면 경로(Indented contour)와 유수정리를 이용하여 $\\displaystyle\\text{P.V.}\\int_{-\\infty}^{\\infty} \\frac{\\sin x}{x}\\,dx = \\pi$임을 보이시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$\\text{P.V.}\\int_{-\\infty}^{\\infty} \\frac{\\sin x}{x}\\,dx = \\pi$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$g(z) = \\frac{e^{iz}}{z}$는 상반평면(<span class=\"nw\">$\\text{Im}\\,z > 0$)에</span> 특이점이 없고, 실축 위 <span class=\"nw\">$z = 0$에</span> 단순극점을 가집니다.",
        "$\\text{Res}(g, 0) = \\lim_{z\\to 0} z \\cdot \\frac{e^{iz}}{z} = 1\\text{.}$",
        "우회 경로 정리에 의해 $\\text{P.V.}\\int_{-\\infty}^\\infty \\frac{e^{ix}}{x}\\,dx = \\pi i\\,\\text{Res}(g, 0) = \\pi i\\text{.}$",
        "양변의 허수부를 취하면 $\\text{P.V.}\\int_{-\\infty}^\\infty \\frac{\\sin x}{x}\\,dx = \\pi\\text{.}$"
       ]
      ]
     ]
    }
   ]
  },
  {
   "id": "fe",
   "no": 5,
   "label": "E",
   "title": "모의고사 E세트",
   "focus": "15개 주제 · 10문항 · 각 10점",
   "lead": "다섯 번째 세트예요. 구간마다 식이 다른 함수의 푸리에 급수와 불연속점의 값, 한쪽 지수함수의 푸리에 변환, 단위 펄스의 사인 변환, (1−i)^(1+i) 의 모든 값, sinh x cos y 로 해석함수 복원, 직사각형 경로의 적분, 극점 차수가 줄어드는 유수, 세 인수 로랑 급수, 단위원 정적분, 실축 위 극점 두 개를 우회하는 주값을 다뤄요. 권장 시간 합은 시험 시간(75–90분)에 맞췄어요.",
   "mins": 81,
   "problems": [
    {
     "id": "q1",
     "no": "1",
     "type": "비대칭 구간함수 푸리에 급수 · 불연속점 수렴",
     "ref": "12.2",
     "mins": 8,
     "topics": [
      [
       1,
       "직교함수·푸리에 급수 계수"
      ],
      [
       2,
       "반구간 전개(FCS·FSS)·급수의 합"
      ]
     ],
     "types": [
      [
       "12-fs",
       "푸리에 급수 전개 (대칭성 활용)",
       4
      ],
      [
       "12-half",
       "반구간 전개 (FCS·FSS)·무한급수 합",
       4
      ]
     ],
     "stem": "구간 $-\\pi \\lt  x \\lt  \\pi$에서 $f(x) = \\begin{cases} 0, &amp; -\\pi \\lt  x \\lt  0 \\\\ x, &amp; 0 \\lt  x \\lt  \\pi \\end{cases}$에 대하여",
     "parts": [
      [
       "a",
       "<span class=\"nw\">$f$의</span> 푸리에 급수를 구하시오. [6점]"
      ],
      [
       "b",
       "이 급수가 <span class=\"nw\">$x = 0$과</span> <span class=\"nw\">$x = \\pi$에서</span> 수렴하는 값을 각각 구하시오. [4점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$f(x) \\sim \\frac{\\pi}{4} + \\sum_{n=1}^{\\infty}\\left[\\frac{(-1)^n - 1}{\\pi n^2}\\cos nx + \\frac{(-1)^{n+1}}{n}\\sin nx\\right]$"
      ],
      [
       "b",
       "<span class=\"nw\">$x=0$에서</span> <span class=\"nw\">$0$,</span> <span class=\"nw\">$x=\\pi$에서</span> $\\frac{\\pi}{2}$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "$a_0 = \\frac{1}{\\pi}\\int_0^\\pi x\\,dx = \\frac{\\pi}{2} \\implies \\frac{a_0}{2} = \\frac{\\pi}{4}\\text{.}$",
        "$a_n = \\frac{1}{\\pi}\\int_0^\\pi x\\cos(nx)\\,dx = \\frac{(-1)^n - 1}{\\pi n^2}\\text{,}$ $b_n = \\frac{1}{\\pi}\\int_0^\\pi x\\sin(nx)\\,dx = \\frac{(-1)^{n+1}}{n}\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "디리클레 수렴 정리에 의해: <span class=\"nw\">$x=0$에서는</span> 연속이므로 <span class=\"nw\">$0$,</span> <span class=\"nw\">$x=\\pi$에서는</span> 좌극한 <span class=\"nw\">$\\pi$와</span> 우극한 <span class=\"nw\">$0$의</span> 평균인 $\\frac{\\pi + 0}{2} = \\frac{\\pi}{2}$로 수렴합니다."
       ]
      ]
     ]
    },
    {
     "id": "q2",
     "no": "2",
     "type": "단측 지수함수 푸리에 변환",
     "ref": "15.4",
     "mins": 8,
     "topics": [
      [
       4,
       "푸리에(사인·코사인) 변환과 성질"
      ]
     ],
     "types": [
      [
       "15-ftrans",
       "푸리에 변환·사인/코사인 변환 역산",
       4
      ]
     ],
     "stem": "$f(x) = \\begin{cases} e^{-x}, &amp; x > 0 \\\\ 0, &amp; x \\lt  0 \\end{cases}$에 대하여",
     "parts": [
      [
       "a",
       "푸리에 변환 $\\mathcal{F}\\{f(x)\\}$를 구하시오. [5점]"
      ],
      [
       "b",
       "<span class=\"nw\">$x = 0$에서의</span> 푸리에 역변환 식을 이용해 $\\displaystyle\\int_{-\\infty}^{\\infty} \\frac{d\\alpha}{1 + \\alpha^2}$의 값을 구하시오. [5점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$F(\\alpha) = \\frac{1 + i\\alpha}{1 + \\alpha^2}$"
      ],
      [
       "b",
       "적분값 $= \\pi$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "$F(\\alpha) = \\int_0^\\infty e^{-(1 - i\\alpha)x}\\,dx = \\frac{1}{1 - i\\alpha} = \\frac{1 + i\\alpha}{1 + \\alpha^2}\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "<span class=\"nw\">$x=0$에서</span> 불연속 평균값은 $\\frac{f(0^+)+f(0^-)}{2} = \\frac{1}{2}$이므로 역변환 식에서:",
        "$\\frac{1}{2} = \\frac{1}{2\\pi}\\int_{-\\infty}^\\infty \\frac{1 + i\\alpha}{1 + \\alpha^2}\\,d\\alpha \\implies \\int_{-\\infty}^\\infty \\frac{d\\alpha}{1 + \\alpha^2} = \\pi\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q3",
     "no": "3",
     "type": "푸리에 사인 변환 · 역변환 표현",
     "ref": "15.4",
     "mins": 7,
     "topics": [
      [
       3,
       "푸리에 적분·특이적분 계산"
      ],
      [
       4,
       "푸리에(사인·코사인) 변환과 성질"
      ]
     ],
     "types": [
      [
       "15-fint",
       "푸리에 적분 표현·특이적분 계산",
       4
      ],
      [
       "15-ftrans",
       "푸리에 변환·사인/코사인 변환 역산",
       4
      ]
     ],
     "stem": "<span class=\"nw\">$x > 0$에서</span> 정의된 $f(x) = \\begin{cases} 1, &amp; 0 \\lt  x \\lt  1 \\\\ 0, &amp; x > 1 \\end{cases}$에 대하여",
     "parts": [
      [
       "a",
       "푸리에 사인 변환 $\\mathcal{F}_s\\{f(x)\\}$를 구하시오. [6점]"
      ],
      [
       "b",
       "역변환 적분식을 쓰시오. [4점]"
      ]
     ],
     "answer": [
      [
       "a",
       "$\\mathcal{F}_s\\{f(x)\\} = \\frac{1 - \\cos\\alpha}{\\alpha}$"
      ],
      [
       "b",
       "$f(x) \\sim \\frac{2}{\\pi}\\int_0^\\infty \\frac{1 - \\cos\\alpha}{\\alpha}\\sin(\\alpha x)\\,d\\alpha$"
      ]
     ],
     "solution": [
      [
       "a",
       [
        "$\\mathcal{F}_s\\{f(x)\\} = \\int_0^1 \\sin(\\alpha x)\\,dx = \\left[-\\frac{\\cos(\\alpha x)}{\\alpha}\\right]_0^1 = \\frac{1 - \\cos\\alpha}{\\alpha}\\text{.}$"
       ]
      ],
      [
       "b",
       [
        "역변환 공식에 대입하면 $\\frac{2}{\\pi}\\int_0^\\infty \\frac{1 - \\cos\\alpha}{\\alpha}\\sin(\\alpha x)\\,d\\alpha\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q4",
     "no": "4",
     "type": "복소수 밑·지수 거듭제곱",
     "ref": "17.6",
     "mins": 8,
     "topics": [
      [
       5,
       "복소수 극형식·n제곱근"
      ],
      [
       8,
       "복소 로그·삼각·쌍곡선 방정식"
      ]
     ],
     "types": [
      [
       "17-roots",
       "복소수 거듭제곱·n제곱근",
       4
      ],
      [
       "17-trans",
       "복소 지수·삼각방정식",
       4
      ]
     ],
     "stem": "복소 거듭제곱 <span class=\"nw\">$(1 - i)^{1 + i}$의</span> 모든 값을 구하고, 그중 주값(principal value)을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "모든 값: $\\sqrt{2}\\,e^{\\pi/4 - 2n\\pi}\\,e^{i(\\ln\\sqrt{2} - \\pi/4)}$ (<span class=\"nw\">$n\\in\\mathbb{Z}$),</span> $\\quad$ 주값(<span class=\"nw\">$n=0$):</span> $\\sqrt{2}\\,e^{\\pi/4}\\left[\\cos\\left(\\ln\\sqrt{2}-\\frac{\\pi}{4}\\right) + i\\sin\\left(\\ln\\sqrt{2}-\\frac{\\pi}{4}\\right)\\right]$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$1 - i = \\sqrt{2}e^{-i\\pi/4}$이므로 $\\ln(1-i) = \\ln\\sqrt{2} + i\\left(-\\frac{\\pi}{4} + 2n\\pi\\right)\\text{.}$",
        "$(1+i)\\ln(1-i) = \\left(\\ln\\sqrt{2} + \\frac{\\pi}{4} - 2n\\pi\\right) + i\\left(\\ln\\sqrt{2} - \\frac{\\pi}{4} + 2n\\pi\\right)\\text{.}$",
        "밑을 <span class=\"nw\">$e$로</span> 취하면 $\\sqrt{2}\\,e^{\\pi/4 - 2n\\pi}\\,e^{i(\\ln\\sqrt{2} - \\pi/4)}$ (<span class=\"nw\">$n=0$일</span> 때 주값)."
       ]
      ]
     ]
    },
    {
     "id": "q5",
     "no": "5",
     "type": "조화켤레 · 복소 쌍곡선함수 복원",
     "ref": "17.5",
     "mins": 8,
     "topics": [
      [
       6,
       "코시-리만 방정식·해석성 판별"
      ],
      [
       7,
       "조화함수·조화켤레함수 복원"
      ]
     ],
     "types": [
      [
       "17-cr",
       "코시-리만 방정식·해석성 판별",
       4
      ],
      [
       "17-harmonic",
       "조화함수·조화켤레함수",
       4
      ]
     ],
     "stem": "조화함수 $u(x,y) = \\sinh x \\cos y$와 조건 <span class=\"nw\">$f(0) = i$를</span> 만족하는 전해석함수 $f(z) = u(x,y) + iv(x,y)$를 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$f(z) = \\sinh z + i$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$v_y = u_x = \\cosh x \\cos y \\implies v = \\cosh x \\sin y + h(x)\\text{.}$",
        "$v_x = \\sinh x \\sin y + h'(x) = -u_y = \\sinh x \\sin y \\implies h'(x) = 0 \\implies h(x) = C\\text{.}$",
        "$f(0) = 0 + iC = i \\implies C = 1\\text{.}$",
        "$\\sinh z = \\sinh x\\cos y + i\\cosh x\\sin y$이므로 <span class=\"nw\">$f(z) = \\sinh z + i$.</span>"
       ]
      ]
     ]
    },
    {
     "id": "q6",
     "no": "6",
     "type": "직사각형 닫힌 경로 복소 적분",
     "ref": "18.4",
     "mins": 8,
     "topics": [
      [
       9,
       "복소 선적분·경로 무관성"
      ],
      [
       10,
       "코시 적분 공식(고계 도함수 포함)"
      ]
     ],
     "types": [
      [
       "18-path",
       "경로 무관성·역도함수 적분",
       4
      ],
      [
       "18-cif",
       "코시 적분 공식 적용",
       4
      ]
     ],
     "stem": "네 꼭짓점이 <span class=\"nw\">$-1-i$,</span> <span class=\"nw\">$3-i$,</span> <span class=\"nw\">$3+i$,</span> <span class=\"nw\">$-1+i$인</span> 양의 방향 직사각형 경로 <span class=\"nw\">$C$에</span> 대하여 $\\displaystyle\\oint_C \\frac{z^2 + 1}{z(z - 2)^2}\\,dz$의 값을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$2\\pi i$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "극점 <span class=\"nw\">$z = 0$과</span> $z = 2$ 모두 직사각형 $[-1, 3] \\times [-1, 1]$ 내부에 있습니다.",
        "• $\\text{Res}(f, 0) = \\lim_{z\\to 0}\\frac{z^2+1}{(z-2)^2} = \\frac{1}{4}\\text{.}$",
        "• $\\text{Res}(f, 2) = \\lim_{z\\to 2}\\frac{d}{dz}\\left(\\frac{z^2+1}{z}\\right) = \\left.\\frac{2z^2 - (z^2+1)}{z^2}\\right|_{z=2} = \\frac{3}{4}\\text{.}$",
        "따라서 적분값은 $2\\pi i\\left(\\frac{1}{4} + \\frac{3}{4}\\right) = 2\\pi i\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q7",
     "no": "7",
     "type": "극점 차수 상쇄 · 테일러 전개 유수",
     "ref": "19.3–4",
     "mins": 8,
     "topics": [
      [
       12,
       "고립 특이점 분류·영점과 극점의 상쇄"
      ],
      [
       13,
       "유수 계산·유수 정리"
      ]
     ],
     "types": [
      [
       "19-res",
       "유수 계산·본질적 특이점 적분",
       4
      ]
     ],
     "stem": "함수 $f(z) = \\frac{1 - \\cos z}{z^4}$의 <span class=\"nw\">$z = 0$에서의</span> 극점의 차수(order)와 유수 <span class=\"nw\">$\\text{Res}(f, 0)$을</span> 각각 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "극점의 차수: $2$ (2차 극점), $\\quad \\text{Res}(f, 0) = 0$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$1 - \\cos z = \\frac{z^2}{2!} - \\frac{z^4}{4!} + \\frac{z^6}{6!} - \\cdots$이므로 <span class=\"nw\">$z^4$으로</span> 나누면:",
        "$f(z) = \\frac{1}{2z^2} - \\frac{1}{24} + \\frac{z^2}{720} - \\cdots\\text{.}$",
        "분모의 <span class=\"nw\">$z^4$이</span> 분자의 <span class=\"nw\">$z^2$과</span> 약분되어 <b>차수가 2인 극점</b>이 되며, $\\frac{1}{z}$ 항의 계수(<span class=\"nw\">$a_{-1}$)가</span> 존재하지 않으므로 $\\text{Res}(f, 0) = 0$입니다."
       ]
      ]
     ]
    },
    {
     "id": "q8",
     "no": "8",
     "type": "3항 부분분수 로랑 급수",
     "ref": "19.3",
     "mins": 9,
     "topics": [
      [
       11,
       "테일러·로랑 급수 (환형 영역 전개)"
      ]
     ],
     "types": [
      [
       "19-laurent",
       "환형 영역별 로랑 급수 전개",
       4
      ]
     ],
     "stem": "함수 $f(z) = \\frac{z + 3}{z(z^2 - z - 2)}$을 환형 영역 <span class=\"nw\">$1 \\lt  |z| \\lt  2$에서</span> 로랑 급수로 전개하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$-\\frac{5}{6z} + \\frac{2}{3}\\sum_{k=2}^{\\infty} \\frac{(-1)^{k-1}}{z^k} - \\frac{5}{12}\\sum_{k=0}^{\\infty} \\frac{z^k}{2^k}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "부분분수 분해: $\\frac{z+3}{z(z+1)(z-2)} = -\\frac{3}{2z} + \\frac{2}{3(z+1)} + \\frac{5}{6(z-2)}\\text{.}$",
        "• <span class=\"nw\">$|z| > 1$:</span> $\\frac{2}{3(z+1)} = \\frac{2}{3z}\\cdot\\frac{1}{1+1/z} = \\frac{2}{3}\\sum_{k=1}^\\infty \\frac{(-1)^{k-1}}{z^k}\\text{.}$",
        "• <span class=\"nw\">$|z| \\lt  2$:</span> $\\frac{5}{6(z-2)} = -\\frac{5}{12}\\cdot\\frac{1}{1-z/2} = -\\frac{5}{12}\\sum_{k=0}^\\infty \\frac{z^k}{2^k}\\text{.}$",
        "$k=1$ 항($-\\frac{3}{2z} + \\frac{2}{3z} = -\\frac{5}{6z}\\text{)}$을 합치면 위 정답과 같습니다."
       ]
      ]
     ]
    },
    {
     "id": "q9",
     "no": "9",
     "type": "단위원 삼각함수 정적분",
     "ref": "19.6",
     "mins": 8,
     "topics": [
      [
       14,
       "삼각함수 유리식 정적분 (단위원)"
      ]
     ],
     "types": [
      [
       "19-indent",
       "실수 이상적분·우회 경로(P.V.)",
       4
      ]
     ],
     "stem": "복소 선적분을 이용하여 정적분 $\\displaystyle\\int_0^{2\\pi} \\frac{d\\theta}{13 + 5\\sin\\theta}$의 값을 구하시오.",
     "parts": [],
     "answer": [
      [
       "",
       "$\\frac{\\pi}{6}$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "$\\sin\\theta = \\frac{z-z^{-1}}{2i}\\text{,}$ $d\\theta = \\frac{dz}{iz}$를 대입하면 $\\oint_{|z|=1} \\frac{2}{5z^2 + 26iz - 5}\\,dz\\text{.}$",
        "$5z^2 + 26iz - 5 = 5\\left(z + \\frac{i}{5}\\right)(z + 5i) = 0$에서 단위원 내부 극점은 <span class=\"nw\">$z = -\\frac{i}{5}$뿐입니다.</span>",
        "$\\text{Res}\\left(f, -\\frac{i}{5}\\right) = \\frac{2}{5(-i/5 + 5i)} = \\frac{2}{24i} = \\frac{1}{12i}\\text{.}$",
        "적분값 $= 2\\pi i \\cdot \\frac{1}{12i} = \\frac{\\pi}{6}\\text{.}$"
       ]
      ]
     ]
    },
    {
     "id": "q10",
     "no": "10",
     "type": "다중 실축 극점 Indented Contour(P.V.)",
     "ref": "19.6",
     "mins": 9,
     "topics": [
      [
       15,
       "실수 이상적분·우회 경로(P.V.)"
      ]
     ],
     "types": [
      [
       "19-indent",
       "실수 이상적분·우회 경로(P.V.)",
       4
      ]
     ],
     "stem": "실축 위 두 단순극점 <span class=\"nw\">$z = 2$와</span> <span class=\"nw\">$z = -2$를</span> 각각 작은 반원으로 우회하는 경로(Indented contour)를 이용하여 다음 코시 주값(Cauchy Principal Value)을 구하시오.<br>$$\\text{P.V.} \\int_{-\\infty}^{\\infty} \\frac{x\\sin x}{x^2 - 4}\\,dx$$",
     "parts": [],
     "answer": [
      [
       "",
       "$\\pi \\cos 2$"
      ]
     ],
     "solution": [
      [
       "",
       [
        "복소함수 $g(z) = \\frac{z e^{iz}}{z^2 - 4} = \\frac{z e^{iz}}{(z-2)(z+2)}$로 둡니다.",
        "상반평면(<span class=\"nw\">$\\text{Im}\\,z > 0$)에는</span> 극점이 없고, 실축 위에 두 단순극점 <span class=\"nw\">$z = 2, -2$가</span> 존재합니다.",
        "• $\\text{Res}(g, 2) = \\frac{2e^{2i}}{4} = \\frac{e^{2i}}{2}\\text{,}$ $\\quad \\text{Res}(g, -2) = \\frac{-2e^{-2i}}{-4} = \\frac{e^{-2i}}{2}\\text{.}$",
        "우회 경로 정리에 의해 $\\text{P.V.}\\int_{-\\infty}^\\infty \\frac{x e^{ix}}{x^2-4}\\,dx = \\pi i\\left(\\frac{e^{2i} + e^{-2i}}{2}\\right) = \\pi i \\cos 2\\text{.}$",
        "양변의 허수부를 취하면 $\\text{P.V.}\\int_{-\\infty}^\\infty \\frac{x\\sin x}{x^2-4}\\,dx = \\pi \\cos 2\\text{.}$"
       ]
      ]
     ]
    }
   ]
  }
 ]
};
