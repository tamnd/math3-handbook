"""G24, Chapter 2, fig:cyq-opening: six circles in one triangle.

An acute triangle ABC with the feet D, E, F of its altitudes and the orthocentre H. The circles with the diameters BC,
CA, AB (solid) and AH, BH, CH (dashed) pass through two feet each. The two circles through E and F have one colour,
and so on. The program computes every point with g24kit and asserts that each of the six circles passes through the
two feet that the picture shows.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import centroid, dist, feet_of_altitudes, midpoint, orthocentre, triangle_from_sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def point_out(cv, P, name, centre, **kw):
    """A dot at P with its label on the side away from the centre."""
    cv.point(P, name, pos=math.degrees(math.atan2(P[1] - centre[1], P[0] - centre[0])), **kw)


A, B, C = triangle_from_sides(6.2, 5.4, 4.6)
H = orthocentre(A, B, C)
D, E, F = feet_of_altitudes(A, B, C)
CIRCLES = [((B, C), (E, F), "series1", None), ((A, H), (E, F), "series1", "dashed"),
           ((C, A), (D, F), "series2", None), ((B, H), (D, F), "series2", "dashed"),
           ((A, B), (D, E), "series3", None), ((C, H), (D, E), "series3", "dashed")]
for (P, Q), (X, Y), _, _ in CIRCLES:
    M, r = midpoint(P, Q), dist(P, Q) / 2
    assert np.isclose(dist(M, X), r) and np.isclose(dist(M, Y), r)
for P in (D, E, F):  # an acute triangle: the feet are inside the sides
    assert min(dist(P, X) for X in (A, B, C)) > 0.3

ALT = ("An acute triangle ABC with its three altitudes AD, BE and CF, which meet at the orthocentre H inside the "
       "triangle. Six circles are drawn: solid circles with the diameters BC, CA and AB, and dashed circles with the "
       "diameters AH, BH and CH. The solid and the dashed circle of one colour both pass through the same two feet: "
       "the pair through E and F, the pair through D and F, and the pair through D and E.")


@figure("g24-cyq-opening", size=(4.2, 3.5), alt=ALT)
def opening(c):
    G = centroid(A, B, C)
    for (P, Q), _, col, dash in CIRCLES:
        c.circle(midpoint(P, Q), dist(P, Q) / 2, color=col, width=0.7, dash=dash)
    c.polygon([A, B, C], color="ink", width=1.1)
    for V, P in ((A, D), (B, E), (C, F)):
        c.segment(V, P, color="ink", width=0.7)
    c.point(H, "H", pos=240)
    point_out(c, A, "A", G)
    point_out(c, B, "B", G)
    point_out(c, C, "C", G)
    c.point(D, "D", pos=-90)
    c.point(E, "E", pos=20)
    c.point(F, "F", pos=160)
