"""G24, Chapter 5, fig:tcc-opening: the nine points of a triangle, their circle and the incircle.

An acute triangle with three different sides. The program computes the midpoints of the sides, the feet of the
altitudes and the midpoints of AH, BH, CH. It asserts that the nine points are at the distance R/2 from the midpoint N
of OH, and that the incircle touches the nine-point circle: |NI| = R/2 - r, the theorem of Feuerbach that Chapter 12
proves.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (centroid, circumcircle, dist, feet_of_altitudes, incircle, midpoint, orthocentre,  # noqa: E402
                    point_out, triangle_from_sides)

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(6.0, 5.2, 4.4)
O, R = circumcircle(A, B, C)
H = orthocentre(A, B, C)
N = midpoint(O, H)
I, r = incircle(A, B, C)
MIDS = [midpoint(B, C), midpoint(C, A), midpoint(A, B)]
FEET = list(feet_of_altitudes(A, B, C))
EULER = [midpoint(A, H), midpoint(B, H), midpoint(C, H)]
for X in MIDS + FEET + EULER:
    assert np.isclose(dist(N, X), R / 2)
assert np.isclose(dist(N, I), R / 2 - r)
assert min(dist(X, Y) for X in MIDS + FEET + EULER for Y in MIDS + FEET + EULER if X is not Y) > 0.3

ALT = ("An acute triangle ABC with its orthocentre H. Nine points are marked: the midpoints of the three sides as "
       "black dots, the feet of the three altitudes as coloured dots, and the midpoints of AH, BH and CH as rings. A "
       "circle passes through all nine points. The dashed incircle lies inside it and seems to touch it at one point.")


@figure("g24-tcc-opening", size=(3.0, 3.0), alt=ALT)
def opening(cv):
    G = centroid(A, B, C)
    cv.circle(N, R / 2, color="accent", width=0.9)
    cv.circle(I, r, color="ink", width=0.7, dash="dashed")
    cv.polygon([A, B, C], color="ink", width=1.0)
    for V, F in zip((A, B, C), FEET):
        cv.segment(V, F, color="muted", width=0.6)
    for X in MIDS:
        cv.point(X)
    for X in FEET:
        cv.point(X, color="accent")
    for X in EULER:
        cv.point(X, hollow=True)
    point_out(cv, A, "A", G)
    point_out(cv, B, "B", G)
    point_out(cv, C, "C", G)
    cv.point(H, "H", pos=200)
