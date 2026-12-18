"""C4, Chapter 1, fig:cvxs-separation. A point outside a closed convex set, its projection, and the line that
separates them through the midpoint of the gap.

C is the closed unit disc and y = (2.4, 1.8), with |y| = 3. The projection is P(y) = y/3 = (0.8, 0.6), the normal is
a = y - P(y) = (1.6, 1.2), and the line <a, x> = 4 passes through the midpoint (1.6, 1.2) of the segment from P(y)
to y. The program checks, in exact arithmetic, that <a, x> <= |a| = 2 < 4 on C and <a, y> = 6 > 4."""

import math
from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure

Y = (Fr(12, 5), Fr(9, 5))
assert Y[0] ** 2 + Y[1] ** 2 == 9
P = (Y[0] / 3, Y[1] / 3)
assert P == (Fr(4, 5), Fr(3, 5))
A = (Y[0] - P[0], Y[1] - P[1])
M = ((P[0] + Y[0]) / 2, (P[1] + Y[1]) / 2)
assert A == M == (Fr(8, 5), Fr(6, 5))
BETA = A[0] * M[0] + A[1] * M[1]
assert BETA == 4
assert A[0] ** 2 + A[1] ** 2 == 4                      # |a| = 2, the largest value of <a, x> on the disc
assert A[0] * Y[0] + A[1] * Y[1] == 6
D = (-0.6, 0.8)                                        # the direction of the line
L0 = (1.6 - 2 * D[0], 1.2 - 2 * D[1])
L1 = (1.6 + 2 * D[0], 1.2 + 2 * D[1])


def f(p):
    return (float(p[0]), float(p[1]))


ALT = ("A tinted unit disc C and an accent point y = (2.4, 1.8) outside it. A segment joins y to its nearest point "
       "P(y) = (0.8, 0.6) on the circle. A line through the midpoint (1.6, 1.2) of the segment meets it at a right "
       "angle and is labelled <a, x> = 4; the disc lies on one side of the line and y on the other.")


@figure("c4-cvxs-separation", size=(WIDE, 2.5), alt=ALT)
def separation(c):
    c.region([(math.cos(2 * math.pi * k / 120), math.sin(2 * math.pi * k / 120)) for k in range(120)], color="muted",
             edge="ink")
    c.segment(f(P), f(Y), color="ink", width=0.7)
    c.segment(L0, L1, color="accent", width=1.1)
    c.right_angle(f(M), f(Y), L1, s=5)
    c.point(f(Y), label="y", pos="right", color="accent")
    c.point(f(P), label="P(y)", pos="below right")
    c.point(f(M), r=1.2)
    c.label(L0, r"\langle a, x \rangle = 4", pos="left", color="accent", size="footnotesize")
    c.label((-0.3, -0.2), "C")
    c.arrow(f(M), (2.0, 1.5), color="ink", width=0.6, label="a", pos="below right")
