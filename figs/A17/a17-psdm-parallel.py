"""A17, Chapter 7, fig:psdm-parallel. Two resistors in parallel, and the power as a function of the split.

A current x splits into y through the resistance a and z = x - y through the resistance b. The power is
P(y) = a y^2 + b (x - y)^2. The method: for a = 1, b = 2, x = 1 the program samples P, checks that its least sampled
value is at y0 = b x / (a + b) = 2/3, that P(y0) = x^2 a b / (a + b) = 2/3, and that P(y) - P(y0) = (a + b)(y - y0)^2
at every sample. It also checks a : b = (1/a + 1/b)^(-1) = a b / (a + b).
"""

import numpy as np

from mhb.figlib import FULL, figure, style

a, b, x = 1.0, 2.0, 1.0
y0 = b * x / (a + b)
par = 1 / (1 / a + 1 / b)
assert np.isclose(par, a * b / (a + b)) and np.isclose(par, 2 / 3)


def power(y):
    return a * y * y + b * (x - y) ** 2


Y = np.linspace(-0.1, 1.1, 241)
PY = power(Y)
assert abs(Y[np.argmin(PY)] - y0) < 0.006
assert np.isclose(power(y0), x * x * par)
assert np.allclose(PY - power(y0), (a + b) * (Y - y0) ** 2)

ALT = ("Two panels. Left: a circuit. A wire with a current x enters a node, splits into an upper branch with a "
       "resistor a and the current y, and a lower branch with a resistor b and the current z = x - y; the branches "
       "join again. Right: the graph of the power a y squared plus b z squared against y, for a = 1, b = 2 and "
       "x = 1, an upward parabola with its lowest point marked at y = 2/3, where the power is 2/3.")


def resistor(cv, x0, x1, yy, n=6, h=0.09):
    pts = [(x0, yy)]
    for k in range(n):
        pts.append((x0 + (k + 0.5) * (x1 - x0) / n, yy + (h if k % 2 == 0 else -h)))
    pts.append((x1, yy))
    cv.path(pts, color="accent", width=style.CURVE)


@figure("a17-psdm-parallel", size=(FULL, 2.0), panels=2, share=False, ratios=(3, 2), alt=ALT)
def parallel(c, g):
    c.view(-0.2, 3.2, -0.9, 0.9)
    L, R, U, D = 0.8, 2.4, 0.5, -0.5
    c.arrow((-0.1, 0), (L, 0), label=r"x", pos="above", at=0.5)
    c.segment((R, 0), (3.1, 0))
    c.segment((L, U), (L, D))
    c.segment((R, U), (R, D))
    for yy, res, cur in ((U, r"a", r"y"), (D, r"b", r"z = x - y")):
        c.segment((L, yy), (1.25, yy))
        resistor(c, 1.25, 1.95, yy)
        c.segment((1.95, yy), (R, yy))
        c.label((1.6, yy + 0.12), res, pos="above", size="footnotesize", color="accent")
        c.arrow((L + 0.05, yy - 0.12), (1.15, yy - 0.12), width=style.CTRL)
        c.label((0.98, yy - 0.14), cur, pos="below", size="footnotesize")
    c.point((L, 0), r=1.6)
    c.point((R, 0), r=1.6)
    c.caption = r"two resistors in parallel"
    g.view(-0.15, 1.2, -0.25, 2.3)
    g.axes(-0.15, 1.2, -0.25, 2.3, xlabel=r"y", ylabel=r"P", xticks=(0, 1), yticks=(1, 2), zero="")
    g.curve(list(zip(Y, PY)), color="accent")
    g.helper((y0, 0), (y0, power(y0)))
    g.point((y0, power(y0)), r"(\tfrac23, \tfrac23)", pos="below right", size="footnotesize")
    g.caption = r"$P(y) = y^2 + 2(1 - y)^2$"
