"""G24, Chapter 6, fig:hmt-two-circles: the four common tangents of two circles and the two centres of similitude.

Two circles with d > r1 + r2. The program computes E and I by the formulas of prop:hmt-two-circles, the tangents from E
and from I to omega_1, and their second points of contact on omega_2. It asserts that each of the four lines touches
both circles, that the centres are on the same side of the lines through E and on opposite sides of the lines
through I, and that E and I divide O1O2 in the ratios -r1/r2 and r1/r2.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, foot, orient, pt, tangent_points  # noqa: E402

from mhb.figlib import figure  # noqa: E402

O1, r1 = pt(0.0, 0.0), 1.0
O2, r2 = pt(2.6, 0.0), 0.5
E = (r1 * O2 - r2 * O1) / (r1 - r2)
I = (r2 * O1 + r1 * O2) / (r1 + r2)
assert np.isclose((E - O1)[0] / (O2 - E)[0], -r1 / r2) and np.isclose((I - O1)[0] / (O2 - I)[0], r1 / r2)

LINES = []
for X, same in ((E, True), (I, False)):
    for P in tangent_points(X, (O1, r1)):
        Q = foot(O2, X, P)
        assert np.isclose(dist(Q, O2), r2) and np.isclose(dist(foot(O1, X, P), O1), r1)
        assert (orient(X, P, O1) * orient(X, P, O2) > 0) == same
        LINES.append((X, P, Q))
assert len(LINES) == 4

ALT = ("Two circles side by side, the larger on the left with the centre O_1, the smaller on the right with the "
       "centre O_2, and the line of the centres. Two outer common tangents, touching both circles on the same side, "
       "meet at the point E on the line of the centres, beyond the smaller circle. Two inner common tangents cross "
       "between the circles at the point I on the segment O_1O_2.")


@figure("g24-hmt-two-circles", size=(4.6, 1.9), alt=ALT)
def two_circles(cv):
    cv.segment(O1 - np.array([0.3, 0.0]), E, color="muted", width=0.5)
    cv.circle(O1, r1, color="ink", width=0.9)
    cv.circle(O2, r2, color="ink", width=0.9)
    for X, P, Q in LINES[:2]:
        cv.segment(P - 0.15 * (X - P), X, color="accent", width=0.7)
    for X, P, Q in LINES[2:]:
        cv.segment(P - 0.15 * (Q - P), Q + 0.25 * (Q - P), color="accent", width=0.7)
    for X, P, Q in LINES:
        cv.point(P)
        cv.point(Q)
    cv.point(O1, "O_1", pos=-90)
    cv.point(O2, "O_2", pos=-60)
    cv.point(E, "E", pos=-90)
    cv.point(I, "I", pos=-90)
    cv.label(O1 + r1 * np.array([-0.72, 0.72]), r"\omega_1", pos=135)
    cv.label(O2 + r2 * np.array([0.91, 0.42]), r"\omega_2", pos=25)
