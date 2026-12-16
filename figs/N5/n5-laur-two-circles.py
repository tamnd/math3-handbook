"""N5, Chapter 5, fig:laur-two-circles.

The annulus A(a; 1, 3), the circles C(a, 1.5) and C(a, 2.5) and a point z with |z - a| = 2 between them. On the
outer circle |z - a|/|zeta - a| = 0.8 and on the inner circle |zeta - a|/|z - a| = 0.75.

The method: the program checks the two ratios and that the point lies between the circles.
"""

import math

from mhb.figlib import HALF, figure

R_IN, R_OUT, RHO1, RHO2, ZR = 1.0, 3.0, 1.5, 2.5, 2.0
assert R_IN < RHO1 < ZR < RHO2 < R_OUT
assert abs(ZR / RHO2 - 0.8) < 1e-12 and abs(RHO1 / ZR - 0.75) < 1e-12
Z = (ZR * math.cos(0.6), ZR * math.sin(0.6))
ALT = ("A shaded ring between two thin dashed circles of radii 1 and 3 about a centre a. Inside the ring, two "
       "solid circles of radii 1.5 and 2.5, and a point z between them.")


def ring(r1, r2, m=200):
    o = [(r2 * math.cos(2 * math.pi * k / m), r2 * math.sin(2 * math.pi * k / m)) for k in range(m + 1)]
    i = [(r1 * math.cos(-2 * math.pi * k / m), r1 * math.sin(-2 * math.pi * k / m)) for k in range(m + 1)]
    return o + i


@figure("n5-laur-two-circles", size=(HALF, 2.1), aspect="equal", alt=ALT)
def two_circles(c):
    c.view(-3.2, 3.2, -3.2, 3.2)
    c.region(ring(R_IN, R_OUT), color="accent", k=0.82)
    c.circle((0, 0), R_IN, color="muted", width=0.5, dash="dashed")
    c.circle((0, 0), R_OUT, color="muted", width=0.5, dash="dashed")
    c.circle((0, 0), RHO1, color="accent", width=1.0)
    c.circle((0, 0), RHO2, color="accent", width=1.0)
    c.point((0, 0), label="a", pos="below")
    c.point(Z, label="z", pos="right")
    c.label((RHO1 * math.cos(-2.2), RHO1 * math.sin(-2.2)), "C_1", pos="above right", size="scriptsize")
    c.label((RHO2 * math.cos(-0.9), RHO2 * math.sin(-0.9)), "C_2", pos="below right", size="scriptsize")
