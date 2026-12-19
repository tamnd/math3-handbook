"""N7, Chapter 1, fig:bsp-convexity. Two points of the unit sphere and their midpoint, in l^1 and in l^2 of the plane.

The points are x = (1, 0) and y = (0, 1). Their midpoint (1/2, 1/2) has the norm 1 for ||.||_1, so it lies on the
sphere, on the flat side between x and y. For ||.||_2 it has the norm 1/sqrt(2) and lies inside the ball. The program
checks the two norms.
"""

import math

from mhb.figlib import FULL, figure

X, Y, MID = (1, 0), (0, 1), (0.5, 0.5)
assert abs(MID[0]) + abs(MID[1]) == 1
assert abs(math.hypot(*MID) - 1 / math.sqrt(2)) < 1e-15

ALT = ("Two panels. Left: the square on its corner with the corners (1, 0), (0, 1), (-1, 0) and (0, -1), the unit "
       "sphere of the norm |a| + |b|. The points x = (1, 0) and y = (0, 1) are marked, and their midpoint m lies on the "
       "side of the square between them. Right: the unit circle with the same two points; their midpoint lies inside "
       "the circle.")


def panel(c, pts, closed=True):
    c.view(-1.3, 1.3, -1.3, 1.3)
    c.line((-1.3, 0), (1.3, 0), color="light", width=0.4)
    c.line((0, -1.3), (0, 1.3), color="light", width=0.4)
    c.path(pts, color="ink", width=0.9, closed=closed)
    c.segment(X, Y, color="accent", width=0.6, dash="dashed")
    c.point(X, r=1.7, color="accent")
    c.point(Y, r=1.7, color="accent")
    c.label(X, "x", pos="below right", size="footnotesize", gap=2)
    c.label(Y, "y", pos="above left", size="footnotesize", gap=2)
    c.point(MID, r=1.7, color="accent", hollow=True)
    c.label(MID, "m", pos="below left", size="footnotesize", gap=2)


@figure("n7-bsp-convexity", size=(FULL * 0.7, 1.9), panels=2, alt=ALT)
def convexity(left, right):
    panel(left, [(1, 0), (0, 1), (-1, 0), (0, -1)])
    left.caption = r"$\ell^1$"
    circle = [(math.cos(2 * math.pi * i / 240), math.sin(2 * math.pi * i / 240)) for i in range(240)]
    panel(right, circle)
    right.caption = r"$\ell^2$"
