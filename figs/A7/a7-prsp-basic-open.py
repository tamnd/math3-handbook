"""A7, Chapter 1, fig:prsp-basic-open. The basic open sets D(f) and D(xf) of Spec R[x, y], by their real points.

With f = x^2 + y^2 - 1, D(f) is the plane without the circle, and D(xf) = D(x) cap D(f) also loses the line x = 0.
The program checks that xf vanishes on the circle and on the line x = 0, and that it does not vanish at sample
points off them.
"""

import math

from mhb.figlib import FULL, figure, tint


def f(x, y):
    return x * x + y * y - 1


CIRCLE = [(math.cos(2 * math.pi * k / 120), math.sin(2 * math.pi * k / 120)) for k in range(121)]
assert all(abs(f(*p)) < 1e-12 for p in CIRCLE)
assert all(abs(x * f(x, y)) < 1e-12 for x, y in [(0, -1.2), (0, 0.3), (0, 1.4)] + CIRCLE[::10])
GRID = [(-1.3 + 0.37 * i, -1.25 + 0.41 * j) for i in range(8) for j in range(7)]
assert all(abs(x * f(x, y)) > 1e-3 for x, y in GRID)   # none of the sample points lies on the circle or on x = 0

ALT = ("Two panels, each a shaded square. Left: the square with the unit circle cut out, drawn as a white dashed gap, "
       "labeled D(f). Right: the same square with the unit circle and the vertical line x = 0 cut out, labeled D(xf).")

COL = "accent"
R = 1.5
SQUARE = [(-R, -R), (R, -R), (R, R), (-R, R)]


def gap(c, pts):
    c.path(pts, color="white", width=3.0)
    c.path(pts, color="muted", width=0.5, dash="dashed")


@figure("a7-prsp-basic-open", size=(FULL * 0.75, 2.0), panels=2, alt=ALT)
def basic_open(left, right):
    for c, name in ((left, "D(f)"), (right, "D(xf)")):
        c.region(SQUARE, color=COL, k=0.7)
        gap(c, CIRCLE)
        c.label((0, -R - 0.1), name, pos="below", size="footnotesize")
    gap(right, [(0, -R), (0, R)])
