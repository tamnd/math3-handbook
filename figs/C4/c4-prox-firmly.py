"""C4, Chapter 10, fig:prox-firmly. The projection onto a convex polygon is firmly nonexpansive.

C is the polygon of fig:cvxs-projection with the corners (0, 0), (3, 0), (4, 2), (2, 3), (0, 2). The points are
y = (18/5, 37/10), with P(y) = (3, 5/2) on an edge, and y' = (-4/5, -9/10), with P(y') = (0, 0) at a corner. The program
finds each projection in exact arithmetic as the nearest point over the edges, checks the criterion of
thm:cvxs-projection at every corner, and checks the inequality of def:prox-firmly-nonexpansive,
||P(y) - P(y')||^2 = 61/4 <= <P(y) - P(y'), y - y'> = 247/10, together with the form
||P(y) - P(y')||^2 + ||(y - P(y)) - (y' - P(y'))||^2 <= ||y - y'||^2, here 61/4 + 637/100 = 1081/50 <= 1013/25."""

from fractions import Fraction as Fr

from _c4 import cross
from mhb.figlib import WIDE, figure

C = [(0, 0), (3, 0), (4, 2), (2, 3), (0, 2)]
assert all(cross(C[i], C[(i + 1) % 5], C[(i + 2) % 5]) > 0 for i in range(5))
Y, Y2 = (Fr(18, 5), Fr(37, 10)), (Fr(-4, 5), Fr(-9, 10))


def nearest_on(p, q, y):
    d = (q[0] - p[0], q[1] - p[1])
    t = ((y[0] - p[0]) * d[0] + (y[1] - p[1]) * d[1]) / Fr(d[0] ** 2 + d[1] ** 2)
    t = min(max(t, Fr(0)), Fr(1))
    return (p[0] + t * d[0], p[1] + t * d[1])


def sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def proj(y):
    p = min((nearest_on(C[i], C[(i + 1) % 5], y) for i in range(5)), key=lambda q: dot(sub(q, y), sub(q, y)))
    assert all(dot(sub(y, p), sub(z, p)) <= 0 for z in C)
    return p


P, P2 = proj(Y), proj(Y2)
assert P == (3, Fr(5, 2)) and P2 == (0, 0)
DP, DY = sub(P, P2), sub(Y, Y2)
DR = sub(sub(Y, P), sub(Y2, P2))
assert dot(DP, DP) == Fr(61, 4) and dot(DP, DY) == Fr(247, 10) and dot(DP, DP) <= dot(DP, DY)
assert dot(DR, DR) == Fr(637, 100) and dot(DY, DY) == Fr(1013, 25)
assert dot(DP, DP) + dot(DR, DR) <= dot(DY, DY)


def f(p):
    return (float(p[0]), float(p[1]))


ALT = ("A tinted convex pentagon C. A point y outside it, above its upper right edge, is joined by a dashed segment to "
       "its projection P(y) on that edge. A point y' outside it, below and left of the corner at the origin, is "
       "joined by a dashed segment to its projection P(y'), the corner. A thin line joins y and y', and a thick "
       "accent line joins P(y) and P(y'). The thick line is shorter than the thin one.")


@figure("c4-prox-firmly", size=(WIDE, 2.6), alt=ALT)
def firmly(c):
    c.region([f(p) for p in C], color="muted", edge="ink")
    c.segment(f(Y), f(Y2), color="muted", width=0.6)
    c.segment(f(P), f(Y), color="ink", width=0.6, dash="dashed")
    c.segment(f(P2), f(Y2), color="ink", width=0.6, dash="dashed")
    c.segment(f(P), f(P2), color="accent", width=1.2)
    c.point(f(Y), label="y", pos="right")
    c.point(f(Y2), label="y'", pos="left")
    c.point(f(P), label="P(y)", pos=15, color="accent", lcolor="ink")
    c.point(f(P2), label="P(y')", pos="below right", color="accent", lcolor="ink")
    c.label((2.9, 0.9), "C", size="")
