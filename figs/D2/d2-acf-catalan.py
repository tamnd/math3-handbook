"""D2, Chapter 11, fig:acf-catalan. The ratios of the Catalan, Motzkin and Schröder numbers to their forms.

The method: the program computes the three sequences exactly up to n = 200 (the Catalan numbers by their product
formula, the Motzkin numbers by M_n = M_(n-1) + sum M_k M_(n-2-k), the Schröder numbers by r_n = r_(n-1) +
sum r_k r_(n-1-k)) and divides each by its form C rho^(-n) n^(-3/2): C = 1/sqrt(pi) and rho = 1/4;
C = 3 sqrt 3/(2 sqrt pi) and rho = 1/3; C = sqrt(1 - rho^2)/(4 rho sqrt pi) and rho = 3 - 2 sqrt 2. It plots the
ratios against log10 n and checks that each increases to a value within 2 per cent of 1 at n = 200, and that
(1 - ratio) n stays between 0.5 and 3 for n from 50 to 200, so that the errors are of the order 1/n.
"""

import math

from mhb.figlib import WIDE, figure, style

N = 200
CAT = [1]
for n in range(N):
    CAT.append(CAT[-1] * 2 * (2 * n + 1) // (n + 2))
MOT = [1]
for n in range(1, N + 1):
    MOT.append(MOT[n - 1] + sum(MOT[k] * MOT[n - 2 - k] for k in range(n - 1)))
SCH = [1]
for n in range(1, N + 1):
    SCH.append(SCH[n - 1] + sum(SCH[k] * SCH[n - 1 - k] for k in range(n)))
assert MOT[:6] == [1, 1, 2, 4, 9, 21] and SCH[:5] == [1, 2, 6, 22, 90]
R = 3 - 2 * math.sqrt(2)
FORMS = {
    "Catalan": (1 / math.sqrt(math.pi), 0.25, CAT, "series1"),
    "Motzkin": (3 * math.sqrt(3) / (2 * math.sqrt(math.pi)), 1 / 3, MOT, "series2"),
    "Schröder": (math.sqrt(1 - R * R) / (4 * R * math.sqrt(math.pi)), R, SCH, "series3"),
}
RATIO = {}
for name, (C, rho, a, col) in FORMS.items():
    RATIO[name] = [math.exp(math.log(a[n]) - (math.log(C) - n * math.log(rho) - 1.5 * math.log(n)))
                   for n in range(1, N + 1)]
    r = RATIO[name]
    assert all(x < y < 1 for x, y in zip(r[1:], r[2:])) and r[-1] > 0.98
    assert all(0.5 < (1 - r[n - 1]) * n < 3 for n in range(50, N + 1))

ALT = ("A chart with log base 10 of n from 0 to 2.3 across and the ratio of the count to its asymptotic form up the "
       "side, from 0 to 1.1. Three coloured curves, for the Catalan, Motzkin and Schröder numbers, start between 0.2 "
       "and 0.45 at n = 1 and rise toward the dashed line at 1, which they nearly reach at n = 200. The Catalan and Schröder curves "
       "almost coincide, and the Motzkin curve lies below them.")


@figure("d2-acf-catalan", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def catalan(c):
    c.axes(0, 2.4, 0, 1.1, xlabel=r"\log_{10} n", ylabel="", xticks=[0, 1, 2], yticks=[0.25, 0.5, 0.75, 1],
           over=0.1)
    c.segment((0, 1), (2.4, 1), color="ink", dash="dashed", width=style.CTRL)
    for name, (_, _, _, col) in FORMS.items():
        pts = [(math.log10(n), RATIO[name][n - 1]) for n in range(1, N + 1)]
        c.polyline(pts, color=col, width=style.CURVE)
    c.text((0.05, 0.93), "Catalan", pos="right", size="footnotesize", color="series1")
    c.text((0.05, 0.84), "Schröder", pos="right", size="footnotesize", color="series3")
    c.text((0.95, 0.62), "Motzkin", pos="right", size="footnotesize", color="series2")
