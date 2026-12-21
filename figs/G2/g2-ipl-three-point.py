"""G2, Chapter 2, fig:ipl-three-point. Three points fix the image of a fourth.

The images are A' = (0, 0), B' = (3, 0), C' = (0.9, 2.3), and X' = (2.1, 1.5). The circles about A' and B' through
X' meet again at X'' = (2.1, -1.5), the mirror image of X' in the line A'B'. The circle about C' through X' does not
pass through X''. The program checks both facts.
"""

import math

import numpy as np

from mhb.figlib import figure

A, B, C = np.array([0.0, 0.0]), np.array([3.0, 0.0]), np.array([0.9, 2.3])
X = np.array([2.1, 1.5])
X2 = np.array([X[0], -X[1]])
rA, rB, rC = (float(np.linalg.norm(X - p)) for p in (A, B, C))
assert abs(np.linalg.norm(X2 - A) - rA) < 1e-12 and abs(np.linalg.norm(X2 - B) - rB) < 1e-12
assert abs(np.linalg.norm(X2 - C) - rC) > 1.0
# the two circles about A' and B' meet in exactly two points: |rA - rB| < |AB| < rA + rB
assert abs(rA - rB) < 3 < rA + rB
assert math.isclose(float(np.linalg.norm(X - C)), rC)

ALT = ("Three points A', B' and C', with a circle about each. The circles about A' and B' are grey and cross at two "
       "points: X' above the line A'B' and X'' below it, its mirror image. The circle about C' is coloured and "
       "passes through X' and not through X''.")


@figure("g2-ipl-three-point", size=(3.0, 2.6), alt=ALT)
def three_point(c):
    c.circle(A, rA, color="muted")
    c.circle(B, rB, color="muted")
    c.circle(C, rC, color="accent")
    c.segment(A - np.array([0.8, 0]), B + np.array([0.8, 0]), color="muted", dash="dashed")
    c.point(A, "A'", pos="below left")
    c.point(B, "B'", pos="below right")
    c.point(C, "C'", pos="left")
    c.point(X, "X'", pos="right", color="accent", halo=True)
    c.point(X2, hollow=True)
    c.label(X2, "X''", pos="right", halo=True)  # the circle about B' runs out under the label
