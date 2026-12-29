"""G24, Chapter 7, fig:lgt-equilateral: a point P on the arc BC of the circumcircle of an equilateral triangle.

A, B, C are at 90, 210 and 330 degrees on the unit circle, and P at 255 degrees, on the arc BC without A. The program
asserts that the triangle is equilateral and that |PA| = |PB| + |PC|.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, on_circle, orient, point_out, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

G = (pt(0.0, 0.0), 1.0)
A, B, C, P = (on_circle(G, t) for t in (90.0, 210.0, 330.0, 255.0))
assert np.isclose(dist(A, B), dist(B, C)) and np.isclose(dist(B, C), dist(C, A))
assert orient(B, C, P) * orient(B, C, A) < 0
assert np.isclose(dist(P, A), dist(P, B) + dist(P, C))

ALT = ("An equilateral triangle ABC with A at the top, in its circumcircle. A point P is on the lower arc between B "
       "and C. The segment PA is drawn in colour, and the segments PB and PC in black.")


@figure("g24-lgt-equilateral", size=(1.9, 1.9), alt=ALT)
def equilateral(cv):
    cv.circle(*G, color="muted", width=0.6)
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.segment(P, A, color="accent", width=0.9)
    cv.segment(P, B, color="ink", width=0.7)
    cv.segment(P, C, color="ink", width=0.7)
    for X, name in ((A, "A"), (B, "B"), (C, "C"), (P, "P")):
        point_out(cv, X, name, G[0])
