"""G26, Chapter 3, fig:pltp-fan. The triangle T = conv{(1, 0), (0, 1), (-1, -1)} and its normal fan.

The program finds the outer normals of the edges of T, checks that they are (1, 1), (-2, 1) and (1, -2), and checks
for many directions u that the vertex of T where <x, u> is largest is the vertex whose cone holds u. The left panel
draws each normal cone at its vertex, and the right panel draws the three cones at 0.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

T = [(1, 0), (0, 1), (-1, -1)]


def normal(p, q):
    # outer normal of the edge from p to q of a polygon listed counterclockwise
    return (q[1] - p[1], p[0] - q[0])


NORMALS = [normal(T[i], T[(i + 1) % 3]) for i in range(3)]
assert NORMALS == [(1, 1), (-2, 1), (1, -2)]
# the cone of vertex i is spanned by the normals of the two edges at i
CONES = {i: (NORMALS[i - 1], NORMALS[i]) for i in range(3)}


def in_cone(u, a, b):
    det = a[0] * b[1] - a[1] * b[0]
    s = Fr(u[0] * b[1] - u[1] * b[0], det)
    t = Fr(a[0] * u[1] - a[1] * u[0], det)
    return s >= 0 and t >= 0


for k in range(72):
    u = (round(1000 * math.cos(2 * math.pi * (k + 0.5) / 72)), round(1000 * math.sin(2 * math.pi * (k + 0.5) / 72)))
    best = max(range(3), key=lambda i: T[i][0] * u[0] + T[i][1] * u[1])
    assert in_cone(u, *CONES[best]) and sum(in_cone(u, *CONES[i]) for i in range(3)) == 1


def unit(v, r=1.0):
    n = math.hypot(*v)
    return (r * v[0] / n, r * v[1] / n)


def wedge(c, a, b, r):
    # points of the sector at c from direction a to direction b (counterclockwise), radius r
    a0, a1 = math.atan2(a[1], a[0]), math.atan2(b[1], b[0])
    if a1 < a0:
        a1 += 2 * math.pi
    pts = [c]
    for j in range(25):
        t = a0 + (a1 - a0) * j / 24
        pts.append((c[0] + r * math.cos(t), c[1] + r * math.sin(t)))
    return pts


ALT = ("Two panels. Left: a shaded triangle with the corners (1, 0), (0, 1) and (-1, -1); at each corner a lightly "
       "shaded sector shows the directions bounded by the outer normals of the two edges at that corner. Right: three "
       "rays from the origin in the directions (1, 1), (-2, 1) and (1, -2), which cut the plane into three sectors, "
       "each marked with its corner of the triangle.")


@figure("g26-pltp-fan", size=(FULL, 2.6), panels=2, cols=2, alt=ALT)
def fan(left, right):
    left.view(-2.0, 2.2, -2.0, 2.0)
    for i in range(3):
        left.region(wedge(T[i], CONES[i][0], CONES[i][1], 0.8), color="muted", edge=None)
    left.region(T, color="accent", edge="accent")
    for i in range(3):
        left.point(T[i], r=1.4)
    left.label((1, 0), "(1,0)", pos="below right")
    left.label((0, 1), "(0,1)", pos="above left")
    left.label((-1, -1), "(-1,-1)", pos="above left")
    left.label((0.0, 0.0), "T", pos="center")
    right.view(-2.0, 2.2, -2.0, 2.0)
    for v in NORMALS:
        right.segment((0, 0), unit(v, 1.8), color="ink", width=0.8)
    right.point((0, 0), r=1.2)
    right.label(unit((1, 1), 1.8), "(1,1)", pos="right")
    right.label(unit((-2, 1), 1.8), "(-2,1)", pos="above")
    right.label(unit((1, -2), 1.8), "(1,-2)", pos="right")
    right.label(unit((1, -0.4), 1.1), "N(T,(1,0))", pos="center")
    right.label(unit((-0.3, 1), 1.15), "N(T,(0,1))", pos="center")
    right.label(unit((-1, -1), 1.1), "N(T,(-1,-1))", pos="center")
