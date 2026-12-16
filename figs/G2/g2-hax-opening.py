"""G2, Chapter 1, fig:hax-opening. Euclid I.1 and its gap.

The circles with centres A = (0, 0) and B = (1, 0) and radius |AB| = 1 meet at C = (1/2, sqrt(3)/2), and ABC is
equilateral. No postulate of Euclid says that the circles meet. In the plane of rational points they do not, since
sqrt(3)/2 is irrational. The program checks |CA| = |CB| = |AB| and that 3/4 = y^2 has no rational root y.
"""

import math
from fractions import Fraction

from mhb.figlib import figure

A, B = (0.0, 0.0), (1.0, 0.0)
C = (0.5, math.sqrt(3) / 2)
assert abs(math.dist(A, C) - 1) < 1e-12 and abs(math.dist(B, C) - 1) < 1e-12
# y^2 = 3/4 has no rational root: 3 is not the square of a rational number.
assert all(Fraction(p, q) ** 2 != Fraction(3) for q in range(1, 60) for p in range(0, 4 * q))

ALT = ("Two circles of the same radius, one with centre A and one with centre B, where AB is a horizontal segment "
       "of the same length as the radius. The circles cross above and below the segment. The upper crossing point "
       "C is drawn hollow, and the triangle ABC is shaded: it is equilateral.")


@figure("g2-hax-opening", size=(3.2, 2.3), alt=ALT)
def opening(c):
    c.circle(A, 1, color="muted")
    c.circle(B, 1, color="muted")
    c.region([A, B, C], color="accent")
    c.segment(A, B, width=1.1)
    c.segment(A, C, color="accent")
    c.segment(B, C, color="accent")
    c.point(A, "A", pos="below left")
    c.point(B, "B", pos="below right")
    c.point(C, "C", pos="above", hollow=True, color="accent")
