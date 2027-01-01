"""G25, Chapter 4, fig:fprj-polarity. Two polarities.

Left: the polarity of the form x1 y1 + x2 y2 - x3 y3, which sends the point (p, q) of the affine plane to the line
p x + q y = 1. The program checks that the two points of contact of the tangents from P are on the polar line of P, and
that the polar line of Q misses the circle. Right: a picture of P^3 with two planes P^perp and Q^perp for a point Q of
P^perp. For the alternating form x1 y2 - x2 y1 + x3 y4 - x4 y3 on Q^4 the program checks with P = e1 and Q = e3 that
P is on P^perp, that P is on Q^perp, and that the two planes meet in the line PQ.
"""

import math
from fractions import Fraction as F
from itertools import product

from mhb.figlib import FULL, figure

P, Q = (2.0, 0.9), (-0.45, -0.35)


def contacts(p):
    """The points of the unit circle on the line p.x = 1."""
    n2 = p[0] ** 2 + p[1] ** 2
    foot = (p[0] / n2, p[1] / n2)
    h = math.sqrt(1 - 1 / n2)
    u = (-p[1] / math.sqrt(n2), p[0] / math.sqrt(n2))
    return [(foot[0] + s * h * u[0], foot[1] + s * h * u[1]) for s in (1, -1)]


T = contacts(P)
for t in T:
    assert abs(t[0] ** 2 + t[1] ** 2 - 1) < 1e-12 and abs(P[0] * t[0] + P[1] * t[1] - 1) < 1e-12
    assert abs((P[0] - t[0]) * t[0] + (P[1] - t[1]) * t[1]) < 1e-12  # PT is a tangent
assert 1 / math.hypot(*Q) > 1


def form(x, y):
    return x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]


E1, E3 = (1, 0, 0, 0), (0, 0, 1, 0)
VECS = list(product(range(-1, 2), repeat=4))
assert form(E1, E1) == 0 and form(E1, E3) == 0 and form(E3, E3) == 0
both = [v for v in VECS if form(E1, v) == 0 and form(E3, v) == 0]
assert all(v[1] == 0 and v[3] == 0 for v in both) and len(both) == 9  # the span of e1 and e3


def polar_segment(p, k):
    n2 = p[0] ** 2 + p[1] ** 2
    foot = (p[0] / n2, p[1] / n2)
    u = (-p[1] / math.sqrt(n2), p[0] / math.sqrt(n2))
    return (foot[0] - k * u[0], foot[1] - k * u[1]), (foot[0] + k * u[0], foot[1] + k * u[1])


ALT = ("Two panels. Left: a unit circle, a point P outside it with the two tangents, and the coloured line through the "
       "two points of contact; a point Q inside the circle and a coloured line that misses the circle. Right: two "
       "planes like the pages of an open book, P perp on the left and Q perp on the right, which meet in a line with "
       "the points P and Q.")


@figure("g25-fprj-polarity", size=(FULL * 0.95, 3.0), panels=2, alt=ALT)
def plot(a, b):
    a.circle((0.0, 0.0), 1.0, color="ink", width=1.0)
    for t in T:
        a.segment(P, t, color="muted", width=0.7)
        a.point(t, r=1.8)
    p0, p1 = polar_segment(P, 1.35)
    a.segment(p0, p1, color="accent", width=1.3)
    a.label(p1, r"P^{\perp}", pos="above", color="accent")
    q0, q1 = polar_segment(Q, 1.3)
    a.segment(q0, q1, color="accent", width=1.3)
    a.label(q0, r"Q^{\perp}", pos="above", color="accent")
    a.point(P, "P", pos="right", r=2.3)
    a.point(Q, "Q", pos="above", r=2.3)

    left = [(0.0, -0.3), (0.0, 2.3), (-1.9, 2.9), (-1.9, 0.3)]
    right = [(0.0, -0.3), (0.0, 2.3), (1.9, 2.9), (1.9, 0.3)]
    b.region(left, color="muted", edge="ink", width=0.8)
    b.region(right, color="accent", edge="ink", width=0.8)
    b.segment((0.0, -0.3), (0.0, 2.3), color="accent", width=1.5)
    b.point((0.0, 0.6), "P", pos="right", r=2.4)
    b.point((0.0, 1.6), "Q", pos="right", r=2.4)
    b.label((-1.2, 2.2), r"P^{\perp}", pos="center")
    b.label((1.2, 2.2), r"Q^{\perp}", pos="center")
