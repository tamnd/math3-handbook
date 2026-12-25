"""C4, Chapter 1, fig:cvxs-projection. The projection of a point onto a convex polygon, and the obtuse angle at the
projection.

C is the convex polygon with the corners (0, 0), (3, 0), (4, 2), (2, 3), (0, 2), and y = (18/5, 37/10). The program
finds the nearest point of each edge in exact arithmetic; the nearest of all is P(y) = (3, 5/2), the midpoint of the
edge on the line x + 2y = 8, and y - P(y) = (3/5, 6/5) is normal to that edge. It checks the criterion
<y - P(y), z - P(y)> <= 0 at every corner z, which gives it for every z of C, and draws the angle at P(y) toward the
corner z = (0, 0), where the inner product is -24/5."""

from fractions import Fraction as Fr

from _c4 import cross
from mhb.figlib import WIDE, figure

C = [(0, 0), (3, 0), (4, 2), (2, 3), (0, 2)]
assert all(cross(C[i], C[(i + 1) % 5], C[(i + 2) % 5]) > 0 for i in range(5))
Y = (Fr(18, 5), Fr(37, 10))


def nearest_on(p, q, y):
    d = (q[0] - p[0], q[1] - p[1])
    t = ((y[0] - p[0]) * d[0] + (y[1] - p[1]) * d[1]) / Fr(d[0] ** 2 + d[1] ** 2)
    t = min(max(t, Fr(0)), Fr(1))
    return (p[0] + t * d[0], p[1] + t * d[1])


def d2(u, v):
    return (u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2


assert all(cross(C[i], C[(i + 1) % 5], Y) < 0 for i in (2,))    # y is outside, beyond the edge (4, 2)-(2, 3)
CAND = [nearest_on(C[i], C[(i + 1) % 5], Y) for i in range(5)]
P = min(CAND, key=lambda q: d2(q, Y))
assert P == (3, Fr(5, 2)) and P[0] + 2 * P[1] == 8
R = (Y[0] - P[0], Y[1] - P[1])
assert R == (Fr(3, 5), Fr(6, 5))
IP = [R[0] * (z[0] - P[0]) + R[1] * (z[1] - P[1]) for z in C]
assert all(v <= 0 for v in IP) and IP[0] == Fr(-24, 5), IP


def f(p):
    return (float(p[0]), float(p[1]))


ALT = ("A tinted convex pentagon C and an accent point y outside it, above its upper right edge. A segment joins y "
       "to the nearest point P(y), the midpoint of that edge, and meets the edge at a right angle. A dashed segment "
       "joins P(y) to the corner z = (0, 0), and an arc marks the angle at P(y) between the two segments, which is "
       "more than a right angle.")


@figure("c4-cvxs-projection", size=(WIDE, 2.6), alt=ALT)
def projection(c):
    c.region([f(p) for p in C], color="muted", edge="ink")
    c.segment(f(P), f(Y), color="accent", width=1.1)
    c.segment(f(P), (0, 0), color="ink", width=0.5, dash="dashed")
    c.angle(f(P), f(Y), (0, 0), r=12)
    c.right_angle(f(P), f(Y), (2, 3), s=5)
    c.point(f(Y), label="y", pos="right", color="accent")
    c.point(f(P), label="P(y)", pos=20, gap=8)
    c.point((0, 0), label="z", pos="below left")
    c.label((1.3, 1.2), "C", size="")
