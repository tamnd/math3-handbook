"""F1, Chapter 3, fig:pf-descent. The descent proof that the square root of 2 is not a fraction.

An isosceles right triangle OAB with legs a and hypotenuse c. Mark D on AB with BD = a, and let the perpendicular to
AB at D meet OA at E. Then ADE is a smaller isosceles right triangle with legs c - a and hypotenuse 2a - c. If a
and c were whole numbers, so would be c - a and 2a - c, and the descent would never stop. The program computes the
points and checks the three lengths.
"""

import math

from mhb.figlib import WIDE, figure, tint

A_LEG = 2.4
C_HYP = A_LEG * math.sqrt(2)
O, A, B = (0.0, 0.0), (A_LEG, 0.0), (0.0, A_LEG)
u = ((A[0] - B[0]) / C_HYP, (A[1] - B[1]) / C_HYP)          # unit vector from B to A
D = (B[0] + A_LEG * u[0], B[1] + A_LEG * u[1])
E = (A_LEG - (2 * A_LEG - C_HYP), 0.0)                       # OE = c - a


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


assert abs(dist(A, D) - (C_HYP - A_LEG)) < 1e-9
assert abs(dist(D, E) - (C_HYP - A_LEG)) < 1e-9
assert abs(dist(A, E) - (2 * A_LEG - C_HYP)) < 1e-9
assert abs((D[0] - E[0]) * u[0] + (D[1] - E[1]) * u[1]) < 1e-9     # DE is perpendicular to AB

ALT = ("A large isosceles right triangle with the right angle at the bottom left, legs a and hypotenuse c. A smaller "
       "shaded isosceles right triangle sits in the bottom right corner, with the right angle on the hypotenuse; its "
       "legs are c minus a and its hypotenuse, on the bottom side, is 2a minus c. The rest of the long hypotenuse "
       "has length a, and a dashed segment joins the top corner to the left corner of the smaller triangle.")


@figure("f1-sqrt2-descent", size=(WIDE, 2.2), alt=ALT)
def descent(c):
    c.polygon([O, A, B], color="ink", width=0.8, fill=tint("muted", 0.9))
    c.polygon([A, D, E], color="accent", width=1.0, fill=tint("accent", 0.8))
    c.segment(E, B, color="muted", width=0.5, dash="dashed")
    s = 0.15
    c.polygon([(0, 0), (s, 0), (s, s), (0, s)], color="ink", width=0.5)
    c.label((0, A_LEG / 2), "a", pos="left", size="footnotesize")
    c.label(((B[0] + D[0]) / 2, (B[1] + D[1]) / 2), "a", pos="above right", size="footnotesize")
    c.label(((A[0] + D[0]) / 2, (A[1] + D[1]) / 2), "c - a", pos="above right", size="footnotesize", color="accent")
    c.label(((D[0] + E[0]) / 2, (D[1] + E[1]) / 2), "c - a", pos="left", size="scriptsize", color="accent")
    c.label(((A[0] + E[0]) / 2, 0), "2a - c", pos="below", size="footnotesize", color="accent")
    c.point(D, color="accent")
    c.point(E, color="accent")
    c.label(O, "O", pos="below left", size="footnotesize")
    c.label(A, "A", pos="below right", size="footnotesize")
    c.label(B, "B", pos="above left", size="footnotesize")
    c.label(D, "D", pos="right", size="footnotesize")
    c.label((E[0] - 0.05, 0.02), "E", pos="above left", size="footnotesize")
