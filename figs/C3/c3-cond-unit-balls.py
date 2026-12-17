"""C3, Chapter 1, fig:cond-unit-balls. The unit balls of the p-norms in the plane for p = 1, 1.5, 2, 4 and inf.

The program draws the curve |x1|^p + |x2|^p = 1 for each p and checks two facts of Section 1.2: the balls are
nested (a larger p gives a larger ball), and on the diagonal the boundary point is 2^(-1/p) (1, 1)."""

import math

from mhb.figlib import WIDE, figure

PS = [1, 1.5, 2, 4, math.inf]
NAMES = ["1", "1.5", "2", "4", r"\infty"]


def boundary(p, n=400):
    pts = []
    for k in range(n + 1):
        t = 2 * math.pi * k / n
        c, s = math.cos(t), math.sin(t)
        if p == math.inf:
            r = 1 / max(abs(c), abs(s))
        else:
            r = (abs(c) ** p + abs(s) ** p) ** (-1 / p)
        pts.append((r * c, r * s))
    return pts


def diag(p):
    return 1.0 if p == math.inf else 2 ** (-1 / p)


for a, b in zip(PS, PS[1:]):
    assert diag(a) < diag(b)
    for t in range(0, 360, 5):
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
        ra = (abs(c) ** a + abs(s) ** a) ** (-1 / a)
        rb = 1 / max(abs(c), abs(s)) if b == math.inf else (abs(c) ** b + abs(s) ** b) ** (-1 / b)
        assert ra <= rb + 1e-12

ALT = ("Five closed curves around the origin, nested inside each other. The innermost is a diamond with corners at "
       "(1, 0), (0, 1), (-1, 0) and (0, -1), the unit ball of the 1-norm. Then come rounder curves for p = 1.5, "
       "the circle for p = 2, a rounded square for p = 4, and the outermost square with corners at (1, 1) and so on "
       "for the max norm. All five touch at the four points on the axes.")


@figure("c3-cond-unit-balls", size=(WIDE * 0.75, 2.4), alt=ALT)
def unit_balls(c):
    c.axes(-1.25, 1.25, -1.25, 1.25, xlabel="x_1", ylabel="x_2", xticks=[], yticks=[], zero="")
    for k, (p, name) in enumerate(zip(PS, NAMES)):
        col = f"series{k + 1}"
        c.curve(boundary(p), color=col, width=0.9, closed=True)
        y = 1.0 - 0.45 * k
        c.segment((1.6, y), (1.9, y), color=col, width=0.9)
        c.label((1.9, y), f"p = {name}", pos="right", size="footnotesize", color=col, gap=2)
