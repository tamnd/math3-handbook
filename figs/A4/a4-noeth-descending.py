"""A4, Chapter 11, fig:noeth-descending. A descending chain of varieties in R^2 that stops after four steps.

The varieties are V(y (x^2 + y^2 - 1)), the x-axis together with the circle; V(x^2 + y^2 - 1), the circle;
V(x^2 + y^2 - 1, y) = {(1, 0), (-1, 0)}; and V(x^2 + y^2 - 1, y, x - 1) = {(1, 0)}. The program checks the two
finite sets by solving the equations, and that each variety lies in the one before it on sample points.
"""

import math

from mhb.figlib import FULL, figure

R = 1.5


def on_circle(p):
    return abs(p[0] ** 2 + p[1] ** 2 - 1) < 1e-12


TWO = [(-1.0, 0.0), (1.0, 0.0)]                      # y = 0 forces x^2 = 1
ONE = [(1.0, 0.0)]                                    # and x - 1 = 0 keeps x = 1
assert all(on_circle(p) and p[1] == 0 for p in TWO) and ONE == [p for p in TWO if p[0] - 1 == 0]
SAMPLE = [(math.cos(t), math.sin(t)) for t in (0.3, 1.0, 2.5, 4.0)]
assert all(abs(y * (x * x + y * y - 1)) < 1e-12 for x, y in SAMPLE)    # the circle lies in the first variety

ALT = ("Four panels with x and y axes. First: the x-axis drawn as a line, together with the unit circle. Second: the "
       "unit circle. Third: the two points (-1, 0) and (1, 0). Fourth: the point (1, 0).")


@figure("a4-noeth-descending", size=(FULL, 1.45), panels=4, alt=ALT)
def descending(a, b, c, d):
    for k in (a, b, c, d):
        k.axes(-R, R, -R, R, xlabel="x", ylabel="y", xticks=[], yticks=[], zero="")
    a.segment((-R, 0), (R, 0), color="accent", width=1.1)
    for k in (a, b):
        k.circle((0, 0), 1.0, color="accent", width=1.1)
    for p in TWO:
        c.point(p, color="accent", r=2.6)
    for p in ONE:
        d.point(p, color="accent", r=2.6)
