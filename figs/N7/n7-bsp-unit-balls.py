"""N7, Chapter 1, fig:bsp-unit-balls. The unit balls of l^p in the plane for p = 1, 1.5, 2, 4 and infinity.

The points (x_1, x_2) with |x_1|^p + |x_2|^p = 1, and the square max(|x_1|, |x_2|) = 1 for p = infinity. Each curve
meets the diagonal at the point (t, t) with t = 2^(-1/p), and a dot with the value of p marks it. The program checks
that the points of each curve have norm 1 and that the diagonal points move out as p grows.
"""

import math

from mhb.figlib import figure

PS = [1, 1.5, 2, 4, math.inf]
COLOURS = ["series1", "series2", "series3", "series4", "series5"]
DASH = ["solid", "dashed", "dotted", "dash dot", "solid"]
NAMES = ["1", "1.5", "2", "4", r"\infty"]
SIDE = [225, 225, 45, 45, 45]                 # each label sits in a free gap on the diagonal


def norm(x, y, p):
    if p == math.inf:
        return max(abs(x), abs(y))
    return (abs(x) ** p + abs(y) ** p) ** (1 / p)


def sphere(p, n=480):
    if p == math.inf:
        return [(1, -1), (1, 1), (-1, 1), (-1, -1)]
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        a, b = math.cos(t), math.sin(t)
        pts.append((math.copysign(abs(a) ** (2 / p), a), math.copysign(abs(b) ** (2 / p), b)))
    return pts


DIAG = [2 ** (-1 / p) if p != math.inf else 1.0 for p in PS]
for p, t in zip(PS, DIAG):
    assert all(abs(norm(x, y, p) - 1) < 1e-9 for x, y in sphere(p))
    assert abs(norm(t, t, p) - 1) < 1e-12
assert all(DIAG[i] < DIAG[i + 1] for i in range(4))
assert abs(DIAG[0] - 0.5) < 1e-15 and abs(DIAG[2] - math.sqrt(0.5)) < 1e-15

ALT = ("Five closed curves around the origin, all through the points (1, 0), (0, 1), (-1, 0) and (0, -1). From the "
       "inside out: a square on its corner for p = 1, a rounded diamond for p = 1.5, the circle for p = 2, a rounded "
       "square for p = 4, and the square with the corners (1, 1) and (-1, -1) for p = infinity. A dot marks where each "
       "curve crosses the diagonal in the first quarter, with the value of p beside it.")


@figure("n7-bsp-unit-balls", size=(2.8, 2.8), aspect="equal", alt=ALT)
def unit_balls(c):
    c.axes(-1.2, 1.2, -1.2, 1.2, xlabel="x_1", ylabel="x_2", xticks=[], yticks=[], zero="", over=0.12)
    c.label((1, 0), "1", pos="below right", size="scriptsize", gap=1.5)
    c.label((0, 1), "1", pos="above left", size="scriptsize", gap=1.5)
    for i, p in enumerate(PS):
        c.path(sphere(p), color=COLOURS[i], width=1.0, dash=DASH[i], closed=True)
    for i, t in enumerate(DIAG):
        c.point((t, t), r=1.4, color=COLOURS[i])
        c.label((t, t), NAMES[i], pos=SIDE[i], size="scriptsize", color=COLOURS[i], gap=1.5)
