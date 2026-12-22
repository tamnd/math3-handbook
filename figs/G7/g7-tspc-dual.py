"""G7, Chapter 5, fig:tspc-dual. The conic x^2 + 4y^2 = 1 and its dual conic u^2 + v^2/4 = 1.

The point (u, v) is the line ux + vy = 1. The program checks that the three lines are tangent, that their points lie on the
dual conic, and that the lines through q give the points of the line of q.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

DEG = (25, 95, 215)
touch = [(math.cos(math.radians(t)), math.sin(math.radians(t)) / 2) for t in DEG]
dual = [(x, 4 * y) for x, y in touch]                            # the tangent line at (x, y) is x X + 4y Y = 1
for (x, y), (u, v) in zip(touch, dual):
    assert abs(x * x + 4 * y * y - 1) < 1e-12 and abs(u * x + v * y - 1) < 1e-12
    assert abs(u * u + v * v / 4 - 1) < 1e-12
    # the line meets the conic only at (x, y): on (x, y) + t(-v, u) the equation is t^2 (v^2 + 4u^2) = 0
    assert abs(2 * (-v * x + 4 * u * y)) < 1e-12
(u1, v1), (u2, v2) = dual[:2]
det = u1 * v2 - u2 * v1
Q = ((v2 - v1) / det, (u1 - u2) / det)
assert all(abs(u * Q[0] + v * Q[1] - 1) < 1e-12 for u, v in dual[:2])

a = np.linspace(0, 2 * np.pi, 145)
ALT = ("Left: a wide ellipse with three tangent lines 1, 2 and 3. Lines 1 and 2 meet at a point q outside the ellipse. Right: a "
       "tall ellipse with three points 1, 2 and 3 on it, and a line labelled q through the points 1 and 2.")


@figure("g7-tspc-dual", size=(WIDE * 0.95, 2.6), panels=2, alt=ALT)
def dual_conic(left, right):
    left.view(-1.7, 1.7, -1.55, 1.55)
    right.view(-2.45, 2.45, -2.25, 2.25)
    left.path(np.column_stack([np.cos(a), np.sin(a) / 2]), color="accent", width=style.CURVE, closed=True)
    right.path(np.column_stack([np.cos(a), 2 * np.sin(a)]), color="accent", width=style.CURVE, closed=True)
    for (x, y), (u, v) in zip(touch, dual):
        left.line((x, y), (x - v, y + u), color="ink", width=0.8)
        left.point((x, y), color="accent", r=1.6)
    left.point(Q, "q", pos=60, color="ink")
    right.line(dual[0], dual[1], color="ink", width=0.8)
    for i, ((u, v), pos) in enumerate(zip(dual, (10, 100, 215)), 1):
        right.point((u, v), str(i), pos=pos, color="ink", gap=5)
    # the numbers of the lines, near the border of the picture
    end = lambda k, X=None, Y=None: (X, (1 - dual[k][0] * X) / dual[k][1]) if Y is None else ((1 - dual[k][1] * Y) / dual[k][0], Y)
    left.label(end(0, X=1.5), "1", pos=45, gap=3)
    left.label(end(1, X=1.5), "2", pos="above", gap=3)
    left.label(end(2, Y=-1.4), "3", pos=45, gap=3)
    X = 1.95
    right.label((X, (1 - Q[0] * X) / Q[1]), "q", pos=40, gap=3)
    left.caption, right.caption = "$x^2 + 4y^2 = 1$", r"$u^2 + v^2\!/4 = 1$"
