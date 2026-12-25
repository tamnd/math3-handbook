"""C1, Chapter 2, fig:nle-aitken. Errors of x = cos x by fixed point iteration, Aitken's process and Steffensen.

The x-axis counts evaluations of g = cos: x_n costs n, the Aitken value from x_n, x_(n+1), x_(n+2) costs n + 2,
and a step of Steffensen's method costs 2. The program computes the three sequences as the Go functions
FixedPoint, Aitken and Steffensen of examples/C1/roots do, and checks the numbers that the text quotes: the error
9.93e-5 of x_20 and -1.47e-9 of its Aitken value, the ratio of the Aitken error to the error of x_n going below
2e-5 at n = 20, and Steffensen's errors -1.1e-2, -1.8e-5, -4.9e-11 after 2, 4 and 6 evaluations. Errors of 0 are
drawn at 10^-17.
"""

import math

from _c1 import logaxes
from mhb.figlib import FULL, figure, style

P = 0.7390851332151607
X = [1.0]
for _ in range(60):
    X.append(math.cos(X[-1]))
A = []
for n in range(len(X) - 2):
    d1, d2 = X[n + 1] - X[n], X[n + 2] - 2 * X[n + 1] + X[n]
    A.append(X[n] - d1 * d1 / d2)
S = [1.0]
for _ in range(4):
    x = S[-1]
    y = math.cos(x)
    z = math.cos(y)
    S.append(x - (y - x) * (y - x) / (z - 2 * y + x))
assert f"{X[20] - P:.2e}" == "9.93e-05" and f"{A[20] - P:.2e}" == "-1.47e-09"
assert abs((A[20] - P) / (X[20] - P)) < 2e-5
assert [f"{s - P:.1e}" for s in S[1:4]] == ["-1.1e-02", "-1.8e-05", "-4.9e-11"]


def lg(e):
    return math.log10(max(abs(e), 1e-17))


ALT = ("A plot of the error against the number of evaluations of cos, from 0 to 40, on a scale of powers of ten from "
       "10^-17 to 1. Fixed point iteration (solid) falls along a straight line to about 10^-7 at 40. The Aitken "
       "values (dashed) fall faster, to about 10^-15 at 40. Steffensen's method (dotted, with dots) drops to 10^-16 "
       "within 8 evaluations.")


@figure("c1-nle-aitken", size=(FULL, 2.3), aspect="auto", alt=ALT)
def aitken(c):
    logaxes(c, 0, 40.5, -17, 0.5, xlabel=r"\text{evaluations}", ylabel=r"\lvert x - p \rvert",
            xticks=[0, 10, 20, 30, 40], xlog=False, yticks=[-16, -12, -8, -4, 0], over=0.6)
    c.polyline([(n, lg(X[n] - P)) for n in range(41)], color="series1", width=style.CURVE)
    c.polyline([(n + 2, lg(A[n] - P)) for n in range(39)], color="series2", width=style.CURVE, dash="dashed")
    c.polyline([(2 * k, lg(s - P)) for k, s in enumerate(S)], color="series3", width=style.CURVE, dash="dotted")
    for k, s in enumerate(S):
        c.point((2 * k, lg(s - P)), r=1.2, color="series3")
    c.label((30, lg(X[30] - P)), r"x_n", pos="above right", size="footnotesize", color="series1")
    c.label((30, lg(A[28] - P)), r"\text{Aitken}", pos="below left", size="footnotesize", color="series2")
    c.label((8, -16), r"\text{Steffensen}", pos="right", size="footnotesize", color="series3")
