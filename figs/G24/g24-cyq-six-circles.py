"""G24, Chapter 2, fig:cyq-six-circles: the six circles when the angle at A is obtuse.

The triangle has the sides 5.6, 4.0, 3.3, so the angle at A is about 100 degrees. The feet E and F lie on the side lines
beyond A, and H lies outside the triangle. The program asserts these positions and that each of the six circles with
the diameters BC, CA, AB, AH, BH, CH passes through its two feet.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, centroid, dist, feet_of_altitudes, midpoint, orthocentre, triangle_from_sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def point_out(cv, P, name, centre, **kw):
    """A dot at P with its label on the side away from the centre."""
    cv.point(P, name, pos=math.degrees(math.atan2(P[1] - centre[1], P[0] - centre[0])), **kw)


def between(P, X, Y):
    """P is between X and Y on one line."""
    return float((X - P) @ (Y - P)) < 0


A, B, C = triangle_from_sides(5.6, 4.0, 3.3)
H = orthocentre(A, B, C)
D, E, F = feet_of_altitudes(A, B, C)
assert angle(B, A, C) > 95
assert between(D, B, C) and between(A, C, E) and between(A, B, F) and between(A, D, H)
CIRCLES = [((B, C), (E, F), "series1", None), ((A, H), (E, F), "series1", "dashed"),
           ((C, A), (D, F), "series2", None), ((B, H), (D, F), "series2", "dashed"),
           ((A, B), (D, E), "series3", None), ((C, H), (D, E), "series3", "dashed")]
for (P, Q), (X, Y), _, _ in CIRCLES:
    M, r = midpoint(P, Q), dist(P, Q) / 2
    assert np.isclose(dist(M, X), r) and np.isclose(dist(M, Y), r)

ALT = ("A triangle ABC with an obtuse angle at A. The altitude AD meets the side BC inside it, but the feet E and F "
       "of the altitudes from B and C lie on the side lines beyond A, and the orthocentre H lies above A, outside "
       "the triangle. The same six circles as in the opening figure are drawn, solid on the diameters BC, CA, AB "
       "and dashed on AH, BH, CH, and the circles of one colour again pass through the same two feet.")


@figure("g24-cyq-six-circles", size=(3.6, 3.4), alt=ALT)
def six(c):
    G = centroid(A, B, C)
    for (P, Q), _, col, dash in CIRCLES:
        c.circle(midpoint(P, Q), dist(P, Q) / 2, color=col, width=0.7, dash=dash)
    c.polygon([A, B, C], color="ink", width=1.1)
    c.segment(H, D, color="ink", width=0.7)
    c.segment(B, H, color="ink", width=0.7)
    c.segment(C, H, color="ink", width=0.7)
    c.segment(A, E, color="ink", width=0.7, dash="dotted")
    c.segment(A, F, color="ink", width=0.7, dash="dotted")
    c.point(H, "H", pos=90)
    c.point(A, "A", pos=-60)
    point_out(c, B, "B", G)
    point_out(c, C, "C", G)
    c.point(D, "D", pos=-90)
    c.point(E, "E", pos=150)
    c.point(F, "F", pos=30)
