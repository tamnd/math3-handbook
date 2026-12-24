"""T8, Chapter 1, fig:dgeo-flag. The stretched ball in the proof of Minkowski's second theorem, in the plane.

The lattice is Z(1, 0) + Z(0.3, 2). The program checks that its minima for the unit disc are 1 and sqrt(4.09), and that
no lattice point except 0 is inside the ellipse with the half axis 1 along v1 and sqrt(4.09) at a right angle to it.
"""

import math

from mhb.figlib import WIDE, figure

V1, V2 = (1.0, 0.0), (0.3, 2.0)
PTS = [(a + 0.3 * b, 2.0 * b) for a in range(-9, 10) for b in range(-5, 6)]
NZ = [p for p in PTS if math.hypot(*p) > 1e-9]
L1 = min(math.hypot(*p) for p in NZ)
L2 = min(math.hypot(*p) for p in NZ if abs(p[1]) > 1e-9)
assert abs(L1 - 1) < 1e-12 and abs(L2 - math.sqrt(4.09)) < 1e-12 and 2.02 < L2 < 2.03
assert all((x / L1) ** 2 + (y / L2) ** 2 >= 1 - 1e-12 for x, y in NZ)


def ell(a, b):
    return [(a * math.cos(s * math.pi / 90), b * math.sin(s * math.pi / 90)) for s in range(181)]


ALT = ("A lattice with rows of points at the heights -2, 0 and 2. The unit disc is shaded and touches the points v1 "
       "and -v1. A tall ellipse around the disc also has the width 2, and its top is a little above the row at the "
       "height 2, between two lattice points. A large dashed circle goes through v2.")


@figure("t8-dgeo-flag", size=(WIDE, 3.1), alt=ALT)
def plot(c):
    c.view(-3.6, 3.6, -2.55, 2.55)
    c.region(ell(L1, L2), color="accent", k=0.9)
    c.region(ell(1, 1), color="accent", k=0.72)
    c.curve(ell(L1, L2), color="accent", width=1.2)
    c.curve(ell(1, 1), color="accent", width=0.6)
    c.curve(ell(L2, L2), color="muted", width=0.6, dash="dashed")
    for p in PTS:
        if abs(p[0]) <= 3.5 and abs(p[1]) <= 2.5:
            c.point(p, color="ink", r=1.7)
    c.arrow((0, 0), V1, color="ink", width=0.9)
    c.arrow((0, 0), V2, color="ink", width=0.9)
    c.label(V1, "v_1", pos="above right", gap=3)
    c.label(V2, "v_2", pos="above right", gap=3)
    c.segment((0, 0), (0, -L2), color="ink", width=0.5, dash="dashed")
    c.label((0, -1.45), r"\lambda_2", pos="right", gap=3)
    c.segment((0, 0), (-1, 0), color="ink", width=0.5, dash="dashed")
    c.label((-0.5, 0), r"\lambda_1", pos="above", gap=3)
