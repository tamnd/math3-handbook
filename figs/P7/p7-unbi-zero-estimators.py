"""P7, Chapter 3, fig:unbi-zero-estimators. The unbiased estimators of p for the model on the integers from -1 at
p = 1/2, as vectors of L^2 with the constant p as the origin. The program computes the variances and the covariance by
sums and checks the lengths 0.5 and 0.354 and the best factor 1/4.
"""

import math

from mhb.figlib import FULL, figure

LAW = {-1: 0.5, **{j: 0.25 * 0.5**j for j in range(200)}}
assert abs(sum(LAW.values()) - 1) < 1e-12 and abs(sum(x * q for x, q in LAW.items())) < 1e-12
VAR_X = sum(x * x * q for x, q in LAW.items())
VAR_D = sum(((x == -1) - 0.5) ** 2 * q for x, q in LAW.items())
COV = sum(((x == -1) - 0.5) * x * q for x, q in LAW.items())
A = -COV / VAR_X
FOOT = math.sqrt(VAR_D - COV**2 / VAR_X)
SIDE = -COV / math.sqrt(VAR_X)
assert abs(A - 0.25) < 1e-12 and abs(math.sqrt(VAR_D) - 0.5) < 1e-12 and abs(FOOT - 0.354) < 5e-4

D, F = (-SIDE, FOOT), (0.0, FOOT)

ALT = ("A horizontal line above the origin. An arrow of the length 0.5 goes from the origin up and to the left to the "
       "point delta on the line. A thick arrow of the length 0.354 goes straight up to the foot of the perpendicular, "
       "with a right angle at the line. An arrow along the line from delta to the foot has the label X/4.")


@figure("p7-unbi-zero-estimators", size=(0.7 * FULL, 1.75), alt=ALT)
def zero(c):
    c.segment((-0.62, FOOT), (0.42, FOOT), color="muted", width=0.8)
    c.arrow((0, 0), D, color="ink", width=1.0)
    c.arrow(D, F, color="ink", width=0.8)
    c.arrow((0, 0), F, color="accent", width=1.6)
    c.right_angle(F, (0, 0), (0.4, FOOT), s=9)
    c.point((0, 0), color="ink")
    c.label((0, 0), "p", pos="below")
    c.label(D, "\\delta", pos="above")
    c.label(F, "\\delta + \\frac14 X", pos="above", color="accent")
    c.label((-SIDE / 2, FOOT), "\\frac14 X", pos="above", size="footnotesize")
    c.label((0.42, FOOT), "\\delta + aX", pos="above left", color="muted", size="footnotesize")
    c.label((-SIDE / 2, FOOT / 2), "0.5", pos="below left", size="footnotesize")
    c.label((0, FOOT / 2), "0.354", pos="right", color="accent", size="footnotesize")
