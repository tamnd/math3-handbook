"""T8, Chapter 1, fig:dgeo-minima. The lattice Z(2, -1) + Z(3, 1), the ellipse x^2/4 + y^2 <= 1 and its two minima.

The program lists the norms of all lattice points in a large box and checks that the smallest square is 2, at
+-(2, -1), and the next one 13/4, at +-(3, 1).
"""

import math
from fractions import Fraction as F

from mhb.figlib import WIDE, figure

V1, V2 = (2, -1), (3, 1)
PTS = [(a * V1[0] + b * V2[0], a * V1[1] + b * V2[1]) for a in range(-12, 13) for b in range(-12, 13)]


def sq(p):
    return F(p[0] ** 2, 4) + p[1] ** 2


ORD = sorted((sq(p), p) for p in PTS if p != (0, 0))
assert [s for s, _ in ORD[:5]] == [2, 2, F(13, 4), F(13, 4), ORD[4][0]] and ORD[4][0] > F(13, 4)
assert {ORD[0][1], ORD[1][1]} == {(2, -1), (-2, 1)} and {ORD[2][1], ORD[3][1]} == {(3, 1), (-3, -1)}
L1, L2 = math.sqrt(2), math.sqrt(3.25)


def ell(t):
    return [(2 * t * math.cos(s * math.pi / 90), t * math.sin(s * math.pi / 90)) for s in range(181)]


ALT = ("Three ellipses with the center 0 and the same shape, and the points of a lattice. The smallest ellipse K is "
       "shaded and contains only the point 0. The second one goes through the points v1 = (2, -1) and -v1. The "
       "largest one goes through v2 = (3, 1) and -v2.")


@figure("t8-dgeo-minima", size=(WIDE, 2.65), alt=ALT)
def plot(c):
    c.view(-4.2, 4.2, -2.5, 2.5)
    c.region(ell(1), color="accent", edge="accent", width=0.8)
    c.curve(ell(L1), color="accent", width=1.0)
    c.curve(ell(L2), color="accent", width=1.0, dash="dashed")
    for p in PTS:
        if abs(p[0]) <= 4.2 and abs(p[1]) <= 2.5:
            c.point(p, color="ink", r=1.6)
    c.arrow((0, 0), V1, color="ink", width=0.9)
    c.arrow((0, 0), V2, color="ink", width=0.9)
    c.label(V1, "v_1", pos="below right", gap=3)
    c.label(V2, "v_2", pos="above right", gap=3)
    c.label((-0.9, 0.35), "K", pos="center")
    c.label((L1 + L2, 0), r"\lambda_1K", pos="center", size="footnotesize")
    c.label((0, L2), r"\lambda_2K", pos="above", size="footnotesize", gap=3)
