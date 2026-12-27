"""P7, Chapter 3, fig:unbi-score-projection. The two scores of the gamma law with a = 2 and b = 1 as vectors, with the
part of s_a that is orthogonal to s_b. The program computes the trigamma function by its series and checks the lengths
and the angle of the caption.
"""

import math

from mhb.figlib import FULL, figure

V2 = math.pi**2 / 6 - 1
assert abs(sum(1 / (2 + j) ** 2 for j in range(200000)) + 1 / 200002 - V2) < 1e-9
LA, LB, COV = math.sqrt(V2), math.sqrt(2), 1.0
ANGLE = math.acos(COV / (LA * LB))
A, B, F = (LA * math.cos(ANGLE), LA * math.sin(ANGLE)), (LB, 0.0), (LA * math.cos(ANGLE), 0.0)
assert abs(LA - 0.803) < 5e-4 and abs(math.degrees(ANGLE) - 28.3) < 0.05
assert abs(A[1] - math.sqrt(V2 - 0.5)) < 1e-12 and abs(A[1] - 0.381) < 5e-4 and abs(F[0] - LB / 2) < 1e-12

ALT = ("A horizontal arrow s_b of the length 1.414 and an arrow s_a of the length 0.803 from the same point, with the "
       "angle 28.3 degrees between them. A thick vertical arrow from the middle of s_b to the tip of s_a is the "
       "efficient score. It is a little less than half as long as s_a.")


@figure("p7-unbi-score-projection", size=(0.7 * FULL, 1.45), alt=ALT)
def projection(c):
    c.arrow((0, 0), B, color="ink", width=1.0)
    c.arrow((0, 0), A, color="ink", width=1.0)
    c.arrow(F, A, color="accent", width=1.6)
    c.right_angle(F, (0, 0), A)
    c.angle((0, 0), B, A, "28.3^\\circ", r=26)
    c.point((0, 0), color="ink")
    c.label(B, "s_b", pos="right")
    c.label(A, "s_a", pos="above")
    c.label((F[0], A[1] / 2), "\\tilde s_a", pos="right", color="accent")
    c.label(F, "\\frac12 s_b", pos="below", size="footnotesize")
