"""A7, Chapter 4, fig:pdec-cone. The real cone xy = z^2 and the line x = z = 0 on it.

With x = u + v and y = u - v the equation becomes u^2 = v^2 + z^2, a round double cone around the line x = y, z = 0.
The program draws it by rulings and rim circles in these coordinates, and checks that every drawn point satisfies
xy = z^2 and that the line (0, t, 0) lies on the cone. In A = R[x, y, z]/(xy - z^2) with p = (x, z), the product
xy = z^2 lies in p^2 while x is not in p^2 and y is not in p, so p^2 is not primary; the trouble sits at the vertex,
the one point where the gradient (y, x, -2z) vanishes.
"""

import math

from mhb.figlib import WIDE, figure, tint

H = 0.9
RULINGS = 10


def cone_point(u, t):
    """The point of the cone at height u along the axis and angle t around it."""
    v, z = abs(u) * math.cos(t), abs(u) * math.sin(t)
    return (u + v, u - v, z)


def on_cone(p):
    x, y, z = p
    return abs(x * y - z * z) < 1e-9


RIMS = [[cone_point(s * H, 2 * math.pi * k / 72) for k in range(73)] for s in (-1, 1)]
LINES = [[cone_point(H, t), cone_point(-H, t + math.pi)] for t in (2 * math.pi * k / RULINGS for k in range(RULINGS))]
assert all(on_cone(p) for rim in RIMS for p in rim) and all(on_cone(p) for ln in LINES for p in ln)
# each ruling runs through the vertex: its midpoint is the origin
assert all(max(abs(a + b) for a, b in zip(*ln)) < 1e-9 for ln in LINES)
assert all(on_cone((0, t / 10, 0)) for t in range(-20, 21))
# the line x = z = 0 is the ruling at angle pi on the upper nappe and angle 0 on the lower one
assert all(abs(a - b) < 1e-9 for a, b in zip(cone_point(H, math.pi), (0, 2 * H, 0)))
assert all(abs(a - b) < 1e-9 for a, b in zip(cone_point(-H, 0), (0, -2 * H, 0)))
grad = lambda p: (p[1], p[0], -2 * p[2])
assert grad((0, 0, 0)) == (0, 0, 0) and grad((0, 1, 0)) != (0, 0, 0)

ALT = ("A double cone in space drawn by thin rulings and two rim circles, with the vertex at the origin. One ruling, "
       "the line x = z = 0, is drawn thick and doubled. A ring marks the vertex, the embedded point of p^2.")

COL = "accent"


@figure("a7-pdec-cone", size=(WIDE * 0.6, 2.6), view=(-60, 20), alt=ALT)
def cone(c):
    for rim in RIMS:
        c.path(rim, color="muted", width=0.5)
    for ln in LINES:
        c.path(ln, color=tint("muted", 0.6), width=0.4)
    for off in (-0.045, 0.045):
        c.path([(0, -2 * H, off), (0, 2 * H, off)], color=COL, width=0.8)
    # the label sits above the line, between the vertex and the rim circle
    c.label((0, 1.0 * H, 0), "x = z = 0", pos="above", size="footnotesize", gap=16)
    c.circle(c.P((0, 0, 0)), 0.12, color="ink", width=0.7)
    c.point((0, 0, 0), color="ink")
    c.label((0, 0, 0), "\\text{vertex}", pos="left", size="scriptsize", gap=8)
