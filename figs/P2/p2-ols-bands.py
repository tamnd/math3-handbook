"""P2, Chapter 10, fig:ols-bands (05-ols-inference.md). The 95% bands of the mean response and of a new response.

The data are set 1 of Anscombe's quartet (olskit), n = 11, with the line 3.0001 + 0.5001 x and s = 1.2366. At each x
the inner band is y-hat -+ t s sqrt(q(x)) and the outer band is y-hat -+ t s sqrt(1 + q(x)), with
q(x) = 1/11 + (x - 9)^2 / 110 (prop:ols-mean-response and prop:ols-prediction-interval) and t = t_{9, 0.025} =
2.2622. The program checks t by integrating the t density with 9 degrees of freedom, checks the half widths 0.884
and 2.934 at x = 10, and checks that the outer band holds all 11 points.
"""

import math

import numpy as np
from olskit import ANSCOMBE, fit, line_design

from mhb.figlib import FULL, figure, style

X, Y = (np.asarray(v, float) for v in ANSCOMBE[1])
B, E, H, S2, _ = fit(line_design(X), Y)
S = math.sqrt(S2)
T = 2.262157


def tdens(u, k=9):
    return math.gamma((k + 1) / 2) / (math.sqrt(k * math.pi) * math.gamma(k / 2)) * (1 + u * u / k) ** (-(k + 1) / 2)


GRID = np.linspace(T, 200, 400001)
assert abs(np.trapezoid([tdens(u) for u in GRID], GRID) - 0.025) < 2e-5


def q(x):
    return 1 / 11 + (x - 9) ** 2 / 110


assert abs(T * S * math.sqrt(q(10)) - 0.884) < 1e-3 and abs(T * S * math.sqrt(1 + q(10)) - 2.934) < 1e-3
FIT = B[0] + B[1] * X
assert sum(abs(Y - FIT) <= T * S * np.sqrt(1 + q(X))) == 11

ALT = ("Eleven points with a rising line. A narrow band round the line is waist-shaped, narrowest at x equal to 9 and "
       "wider at the ends. A wide band round it holds all eleven points.")


def band(f, w, x0, x1):
    xs = np.linspace(x0, x1, 120)
    return [(x, f(x) + w(x)) for x in xs], [(x, f(x) - w(x)) for x in xs[::-1]]


@figure("p2-ols-bands", size=(FULL, 2.2), aspect="auto", alt=ALT)
def bands(a):
    a.axes(2, 16, 0, 14, xlabel="x", ylabel="y", xticks=[4, 6, 8, 10, 12, 14], yticks=[2, 4, 6, 8, 10, 12],
           origin=(2, 0), zero="", over=0.5)

    def line(x):
        return B[0] + B[1] * x

    up, down = band(line, lambda x: T * S * math.sqrt(1 + q(x)), 3, 15)
    a.region(up + down, color="series2", edge="series2", width=style.CONSTR)
    up, down = band(line, lambda x: T * S * math.sqrt(q(x)), 3, 15)
    a.region(up + down, color="series1", edge="series1", width=style.CONSTR)
    a.segment((3, line(3)), (15, line(15)), color="ink", width=style.VECTOR)
    for x, y in zip(X, Y):
        a.point((x, y), color="ink", r=1.5)
    a.label((15, line(15) + T * S * math.sqrt(1 + q(15))), r"\text{new response}", pos="right", size="scriptsize")
    a.label((15, line(15) + T * S * math.sqrt(q(15))), r"\text{mean response}", pos="right", size="scriptsize")
