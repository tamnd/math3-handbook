"""N3, Chapter 8, fig:cmap-hausdorff-distance.

The unit disc A and the segment B from (-0.8, 0) to (2.8, 0), with the closed neighbourhoods A_eps and B_eps for
eps = 1.1. Each point of A lies within 1 of B, so A lies in B_eps. The right end (2.8, 0) of B has the distance 1.8
from A, so B does not lie in A_eps, and d_H(A, B) = 1.8.

The method: the program checks on a grid of points of A that d(a, B) <= 1 and on a grid of points of B that
d(b, A) <= 1.8, with the value 1.8 at the right end.
"""

import math

from mhb.figlib import FULL, figure, style

EPS = 1.1
B0, B1 = (-0.8, 0.0), (2.8, 0.0)


def d_seg(p):
    x = min(max(p[0], B0[0]), B1[0])
    return math.dist(p, (x, 0.0))


def d_disc(p):
    return max(0.0, math.hypot(*p) - 1)


AP = [(r * math.cos(t), r * math.sin(t)) for r in (0.25, 0.5, 0.75, 1.0)
      for t in [2 * math.pi * i / 90 for i in range(90)]]
assert max(d_seg(p) for p in AP) <= 1 + 1e-12
BP = [(B0[0] + (B1[0] - B0[0]) * i / 200, 0.0) for i in range(201)]
assert max(d_disc(p) for p in BP) == d_disc(B1) and abs(d_disc(B1) - 1.8) < 1e-12
assert d_disc(B1) > EPS
CIRC = [2 * math.pi * i / 144 for i in range(144)]


def stadium(r):
    right = [(B1[0] + r * math.cos(t), r * math.sin(t)) for t in [math.pi * (i / 48 - 0.5) for i in range(49)]]
    left = [(B0[0] + r * math.cos(t), r * math.sin(t)) for t in [math.pi * (i / 48 + 0.5) for i in range(49)]]
    return right + left


ALT = ("A shaded unit disc A centred at the origin, and a thick horizontal segment B from x = -0.8 to x = 2.8. "
       "A large pale disc A_eps of radius 2.1 surrounds A, and a pale stadium B_eps surrounds B. The stadium "
       "covers the whole disc A. The right end of B sticks out of the large disc, and a dashed segment of "
       "length 1.8 joins it to the nearest point of A.")


@figure("n3-cmap-hausdorff-distance", size=(FULL * 0.7, 2.4), aspect="equal", alt=ALT)
def hausdorff(c):
    c.view(-2.3, 4.2, -2.3, 2.3)
    c.region([((1 + EPS) * math.cos(t), (1 + EPS) * math.sin(t)) for t in CIRC], color="series1", k=0.88,
             edge="series1")
    c.region(stadium(EPS), color="series2", k=0.85, edge="series2")
    c.region([(math.cos(t), math.sin(t)) for t in CIRC], color="series1", k=0.55, edge="series1")
    c.segment(B0, B1, color="series2", width=1.8)
    c.segment((1, 0), B1, color="ink", width=style.CTRL, dash="dashed")
    c.point(B1, r=1.4)
    c.label((-0.45, 0.45), "A", size="footnotesize", color="series1", pos="center")
    c.label((2.1, 0), "B", pos="below", size="footnotesize", color="series2")
    c.label((-1.48, 1.48), r"A_\varepsilon", pos="above left", size="footnotesize", color="series1")
    c.label((3.6, 0.75), r"B_\varepsilon", pos="above right", size="footnotesize", color="series2")
    c.label((1.9, 0), "1.8", pos="above", size="scriptsize")
