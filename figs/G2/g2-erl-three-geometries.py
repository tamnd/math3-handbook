"""G2, Chapter 12, fig:erl-three-geometries. A triangle with the sides 1, 1 and 1.2 in three geometries.

The corner A is the base point e3, and B and C are at the distance 1 from it, in the directions 270 degrees -+ alpha/2.
The program finds alpha by bisection so that d(B, C) = 1.2, finds each angle from the tangent vectors in the form of
the plane, and checks the sums of the caption: 3.70 on S^2, pi in E^2 and 2.72 in H^2. It also checks them against
the area: the sum is pi + area on S^2 and pi - area in H^2, with the area from the formula of L'Huilier.
"""

import math

import numpy as np

from erlkit import E3, J, chart, dist, point
from mhb.figlib import FULL, figure
from sphkit import View, slerp

SIDE, BASE = 1.0, 1.2


def corners(eps):
    lo, hi = 1e-6, math.pi - 1e-6
    for _ in range(200):
        a = (lo + hi) / 2
        b, c = point(eps, SIDE, 1.5 * math.pi - a / 2), point(eps, SIDE, 1.5 * math.pi + a / 2)
        lo, hi = (a, hi) if dist(eps, b, c) < BASE else (lo, a)
    return [E3, b, c]


def angle(eps, v, p, q):
    """The angle at v between the lines toward p and toward q."""
    if eps == 0:
        s, t = chart(p) - chart(v), chart(q) - chart(v)
        return math.acos(s @ t / np.linalg.norm(s) / np.linalg.norm(t))
    B = J(eps)
    s, t = p - (p @ B @ v) / (v @ B @ v) * v, q - (q @ B @ v) / (v @ B @ v) * v
    return math.acos((s @ B @ t) / math.sqrt((s @ B @ s) * (t @ B @ t)))


TRI = {e: corners(e) for e in (1, 0, -1)}
SUM = {}
for e, tri in TRI.items():
    sides = [dist(e, tri[i], tri[(i + 1) % 3]) for i in range(3)]
    assert np.allclose(sorted(sides), [SIDE, SIDE, BASE], atol=1e-10)
    SUM[e] = sum(angle(e, tri[i], tri[(i + 1) % 3], tri[(i + 2) % 3]) for i in range(3))
assert round(SUM[1], 2) == 3.70 and abs(SUM[0] - math.pi) < 1e-12 and round(SUM[-1], 2) == 2.72

s = (SIDE + SIDE + BASE) / 2
E = 4 * math.atan(math.sqrt(math.tan(s / 2) * math.tan((s - SIDE) / 2) ** 2 * math.tan((s - BASE) / 2)))
assert abs(SUM[1] - math.pi - E) < 1e-9
D = 4 * math.atan(math.sqrt(math.tanh(s / 2) * math.tanh((s - SIDE) / 2) ** 2 * math.tanh((s - BASE) / 2)))
assert abs(math.pi - SUM[-1] - D) < 1e-9

V = View(62, -90)
assert all(V.front(p) for p in TRI[1])

ALT = ("Three panels, each with a shaded triangle hanging below a corner A, with the sides 1, 1 and 1.2. Left: on a "
       "sphere the sides bulge outward. Middle: a flat triangle with straight sides. Right: in a disc, with straight "
       "sides, the triangle of the hyperbolic plane looks smaller and its base corners are nearer to each other.")

NAMES = ("A", "B", "C")
POS = ("above", "below left", "below right")


SIDES = ((0, 1, "1", "left"), (0, 2, "1", "right"), (1, 2, "1.2", "below"))


@figure("g2-erl-three-geometries", size=(FULL, 1.9), panels=3, alt=ALT)
def three(a, b, c):
    V.outline(a)
    p = TRI[1]
    side = slerp(p[0], p[1], 30) + slerp(p[1], p[2], 30)[1:] + slerp(p[2], p[0], 30)[1:]
    V.region(a, side)
    V.curve(a, side, color="accent", width=1.0, back=False)
    for q, n, pos in zip(p, NAMES, POS):
        V.point(a, q, n, pos=pos)
    for i, j, t, pos in SIDES:
        a.label(V.P(slerp(p[i], p[j], 3)[1]), t, pos=pos, size="footnotesize")

    for cv, e in ((b, 0), (c, -1)):
        pts = [chart(q) for q in TRI[e]]
        if e == -1:
            cv.circle((0, 0), 1.0, color="ink", width=0.8)
        cv.region(pts)
        cv.polygon(pts, color="accent", width=1.0)
        # In the disc, B and C go to the side so that their labels stay inside the circle.
        for q, n, pos in zip(pts, NAMES, POS if e == 0 else ("above", "left", "right")):
            cv.point(q, n, pos=pos)
        for i, j, t, pos in SIDES:
            cv.label((pts[i] + pts[j]) / 2, t, pos=pos, size="footnotesize")
