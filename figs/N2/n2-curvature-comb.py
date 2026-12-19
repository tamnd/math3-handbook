"""N2, Chapter 3, fig:cur-curvature-comb.

The curvature comb of y = x^3 - x for -1.3 <= x <= 1.3, run from left to right. At 61 points a tooth goes from the
curve along -0.1 k J T, where J T is the unit normal to the left of the motion and k = f''/(1 + f'^2)^(3/2) is the
signed curvature, so each tooth points away from the side to which the curve bends. The tips are joined by a thin
line.

The method: the program checks k against the formula (x'y'' - y'x'')/(x'^2 + y'^2)^(3/2) computed with difference
quotients, checks that k changes sign at x = 0 only, and finds the largest |k| near x = +-1/sqrt(3).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return x ** 3 - x


def k(x):
    d1, d2 = 3 * x * x - 1, 6 * x
    return d2 / (1 + d1 * d1) ** 1.5


def normal(x):
    d1 = 3 * x * x - 1
    return np.array([-d1, 1.0]) / math.hypot(1, d1)


XS = np.linspace(-1.3, 1.3, 61)
CURVE = [(x, f(x)) for x in np.linspace(-1.3, 1.3, 261)]
TIPS = [np.array([x, f(x)]) - 0.1 * k(x) * normal(x) for x in XS]
h = 1e-4
for x in (-1.1, -0.4, 0.3, 0.9):
    xp, yp = 1.0, (f(x + h) - f(x - h)) / (2 * h)
    ypp = (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2
    assert abs((xp * ypp) / (xp * xp + yp * yp) ** 1.5 - k(x)) < 1e-5
fine = np.linspace(-1.3, 1.3, 2601)
signs = np.sign([k(x) for x in fine if abs(x) > 1e-9])
assert sum(signs[1:] != signs[:-1]) == 1
xmax = fine[np.argmax([abs(k(x)) for x in fine])]
assert abs(abs(xmax) - 1 / math.sqrt(3)) < 0.05
ALT = ("The graph of y = x cubed minus x, rising, turning down near x = -0.58, turning up near x = 0.58 and rising "
       "again. Short line segments, the teeth of a comb, stand on the curve along its normal. On the left half they "
       "point above the curve, on the right half below it, they shrink to zero at the origin, and they are longest "
       "near the two turns. A thin line joins the ends of the teeth.")


@figure("n2-curvature-comb", size=(FULL * 0.8, 2.9), alt=ALT)
def comb(c):
    c.axes(-1.45, 1.45, -1.0, 1.0, xticks=(-1, 1), yticks=(-1, 1), xticklabels=("", ""))
    c.label((-1, 0), "-1", pos="below right", size="footnotesize", gap=2.6)
    c.label((1, 0), "1", pos="above left", size="footnotesize", gap=2.6)
    for x, tip in zip(XS, TIPS):
        c.segment((x, f(x)), tip, color="muted", width=0.5)
    c.path(TIPS, color="muted", width=0.6)
    c.curve(CURVE)
    c.point((0, 0), r=1.4)
    c.label((0.06, 0.06), "inflection", pos="above right", size="small", math=False)
