"""G5, Chapter 7, fig:exc-jordan. A simple closed curve in the plane, its inside W_1 and its outside W_2.

The curve C is the polar curve r(t) = 1 + 0.22 cos 3t + 0.12 sin 2t for 0 <= t < 2 pi. Since r(t) > 0, each ray
from the origin meets C once, so C has no self crossings. The inside W_1 is tinted. A point x = C(t_x) carries a small
dashed circle, a neighbourhood N of x, which meets both W_1 and W_2. The program checks that r stays positive, that
the winding number of C about the origin is 1 and about a far point is 0, and that the circle N contains a point of
W_1 and a point of W_2.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, tint

TS = np.linspace(0, 2 * math.pi, 400, endpoint=False)


def rad(t):
    return 1 + 0.22 * math.cos(3 * t) + 0.12 * math.sin(2 * t)


def C(t):
    return np.array([rad(t) * math.cos(t), rad(t) * math.sin(t)])


PTS = [C(t) for t in TS]
assert min(rad(t) for t in TS) > 0.5


def winding(q):
    total = 0.0
    for i in range(len(PTS)):
        a, b = PTS[i] - q, PTS[(i + 1) % len(PTS)] - q
        total += math.atan2(a[0] * b[1] - a[1] * b[0], a @ b)
    return round(total / (2 * math.pi))


def inside(q):
    return winding(q) == 1


assert winding(np.zeros(2)) == 1 and winding(np.array([3.0, 0.0])) == 0
TX = math.radians(20)
X = C(TX)
NR = 0.2
ring = [X + NR * np.array([math.cos(s), math.sin(s)]) for s in np.linspace(0, 2 * math.pi, 36, endpoint=False)]
assert any(inside(q) for q in ring) and any(not inside(q) for q in ring)
W1 = np.array([-0.3, -0.1])
W2 = np.array([-1.35, 0.95])
assert inside(W1) and not inside(W2)

ALT = ("A wavy closed curve C in the plane that does not cross itself. The region inside it, W_1, is shaded, and the "
       "region outside it is W_2. A point x on the curve carries a small dashed circle that reaches into both regions.")


@figure("g5-exc-jordan", size=(WIDE, 2.0), alt=ALT)
def plot(c):
    c.view(-1.7, 1.7, -1.35, 1.3)
    pts = [tuple(p) for p in PTS]
    c.path(pts, closed=True, fill=tint("accent", 0.85), color="accent", width=1.3)
    c.circle(tuple(X), NR, color="muted", width=0.6, dash="dashed")
    c.point(tuple(X), "x", pos="right", halo=True)
    c.label(tuple(C(math.radians(130)) * 1.12), "C", pos="center", color="accent")
    c.label(tuple(W1), "W_1", pos="center")
    c.label(tuple(W2), "W_2", pos="center")
