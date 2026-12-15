"""S15, Chapter 2, fig:surd-spiral.

The spiral of Theodorus: 16 right triangles, each with an outer side of length 1 at a right angle to the long side
of the triangle before. The long sides from the centre have the lengths sqrt(2), ..., sqrt(17).
"""
import math

from mhb.figlib import WIDE, figure, style

P = [(1.0, 0.0)]
for k in range(1, 17):
    x, y = P[-1]
    r = math.hypot(x, y)
    P.append((x - y / r, y + x / r))           # one unit at a right angle, turning to the left
for k, (x, y) in enumerate(P, start=1):
    assert abs(math.hypot(x, y) - math.sqrt(k)) < 1e-9
turn = sum(math.atan(1 / math.sqrt(k)) for k in range(1, 17))
assert turn < 2 * math.pi < turn + math.atan(1 / math.sqrt(17))  # the 17th triangle would overlap the first
SHOW = {2, 3, 4, 5, 9, 10, 16, 17}


@figure("s15-surd-spiral", size=(WIDE * 0.75, 2.9), alt="A spiral made of 16 thin right triangles around a centre point. Each triangle has an outer side of length 1. The sides from the centre grow from the root of 2 to the root of 17.")
def spiral(c):
    O = (0.0, 0.0)
    for k in range(16):
        c.region([O, P[k], P[k + 1]], color="accent", k=0.9 if k % 2 else 0.78)
        c.segment(P[k], P[k + 1], color="accent", width=style.CURVE)
        c.segment(O, P[k + 1], color="ink", width=style.CONSTR)
    c.segment(O, P[0], color="ink", width=style.CONSTR)
    c.point(O, color="ink", r=1.5)
    for k in SHOW:
        x, y = P[k - 1]
        ang = math.degrees(math.atan2(y, x))
        txt = "2" if k == 4 else rf"\sqrt{{{k}}}"
        c.label((x, y), txt, pos=ang, size="scriptsize", gap=2)
