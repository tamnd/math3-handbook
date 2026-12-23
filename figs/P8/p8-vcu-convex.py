"""P8, Chapter 9, fig:vcu-convex. Twelve points of a circle and the polygon with corners at five of them.

The program checks that the polygon holds none of the other seven points: each of them is outside of one side.
"""

import math

from mhb.figlib import FULL, figure

P = [(math.cos(2 * math.pi * k / 12 + 0.2), math.sin(2 * math.pi * k / 12 + 0.2)) for k in range(12)]
B = [0, 2, 3, 7, 9]
SIDES = list(zip(B, B[1:] + B[:1]))


def side(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


for k in range(12):
    out = min(side(P[i], P[j], P[k]) for i, j in SIDES) < -1e-9
    assert out == (k not in B)

ALT = "Twelve points on a circle. Five of them are the corners of a grey polygon, and the other seven are outside of it."


@figure("p8-vcu-convex", size=(0.4 * FULL, 1.6), alt=ALT)
def convex(c):
    c.circle((0, 0), 1, color="muted", width=0.5)
    c.region([P[k] for k in B], color="accent", k=0.8, edge="accent", width=1.0)
    for k in range(12):
        c.point(P[k], color="accent" if k in B else "ink", r=2.0, hollow=k not in B)
