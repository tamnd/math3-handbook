"""G24, Chapter 7, fig:lgt-imo2007: IMO 2007, Problem 4.

The program computes the second point R of the bisector from C on the circumcircle, the midpoints K of BC and L of AC,
and the points P and Q where CR meets the perpendicular bisectors of BC and AC. It asserts the right angles at K and L
and that the triangles RPK and RQL have the same area.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, circumcircle, dist, line_meet, midpoint, orient, perp, pt, right_mark,  # noqa: E402
                    second_point)

from mhb.figlib import figure  # noqa: E402

A, B, C = pt(0.0, 0.0), pt(5.0, 0.0), pt(1.4, 3.4)
O, Rad = circumcircle(A, B, C)


def unit(v):
    return v / np.linalg.norm(v)


W = C + unit(A - C) + unit(B - C)
assert np.isclose(angle(A, C, W), angle(W, C, B))
R = second_point(C, W, (O, Rad))
K, L = midpoint(B, C), midpoint(A, C)
P = line_meet(C, R, K, K + perp(C - B))
Q = line_meet(C, R, L, L + perp(C - A))
assert np.isclose(dist(O, R), Rad)
assert np.isclose(abs(orient(R, P, K)), abs(orient(R, Q, L)))
assert not np.isclose(dist(B, C), dist(A, C))

ALT = ("A triangle ABC in its circumcircle, with C at the top. The bisector of the angle at C runs down to the point "
       "R of the circle below AB. The perpendicular bisector of BC, from its midpoint K, meets the bisector at P, and "
       "the perpendicular bisector of AC, from its midpoint L, meets it at Q. The triangles RPK and RQL are shaded.")


@figure("g24-lgt-imo2007", size=(2.6, 2.8), alt=ALT)
def imo2007(cv):
    cv.region([R, P, K], color="accent")
    cv.region([R, Q, L], color="accent")
    cv.circle(O, Rad, color="muted", width=0.6)
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.segment(C, R, color="accent", width=0.9)
    cv.polygon([R, P, K], color="ink", width=0.6)
    cv.polygon([R, Q, L], color="ink", width=0.6)
    right_mark(cv, K, C, P)
    right_mark(cv, L, C, Q)
    cv.point(A, "A", pos=200)
    cv.point(B, "B", pos=-20)
    cv.point(C, "C", pos=90)
    cv.point(R, "R", pos=-90)
    cv.point(K, "K", pos=30)
    cv.point(L, "L", pos=150)
    cv.point(P, "P", pos=0)
    cv.point(Q, "Q", pos=20)
