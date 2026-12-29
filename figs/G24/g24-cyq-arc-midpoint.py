"""G24, Chapter 2, fig:cyq-arc-midpoint: the circle with the centre L through B, I and C.

A triangle ABC in general position, its circumcircle, the incentre I and the second point L of the bisector at A on the
circumcircle. The program asserts |LB| = |LC| = |LI|, that L is on the perpendicular bisector of BC, and that a point P
of the circle with the centre L inside the triangle sees BC at the angle BIC and satisfies the condition of IMO 2006,
Problem 1, with |AP| > |AI|.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, centroid, circumcircle, dist, incircle, on_circle, orient, second_point,  # noqa: E402
                    triangle_from_sides)

from mhb.figlib import figure  # noqa: E402


def point_out(cv, P, name, centre, **kw):
    """A dot at P with its label on the side away from the centre."""
    cv.point(P, name, pos=math.degrees(math.atan2(P[1] - centre[1], P[0] - centre[0])), **kw)


A, B, C = triangle_from_sides(6.0, 5.2, 4.1)
O, R = circumcircle(A, B, C)
I, r = incircle(A, B, C)
L = second_point(A, I, (O, R))
rL = dist(L, I)
assert np.isclose(dist(L, B), rL) and np.isclose(dist(L, C), rL)
assert orient(B, C, A) * orient(B, C, L) < 0
P = on_circle((L, rL), 112.0)
inside = all(orient(X, Y, P) * orient(X, Y, Z) > 0 for X, Y, Z in ((A, B, C), (B, C, A), (C, A, B)))
assert inside
assert np.isclose(angle(B, P, C), angle(B, I, C))
assert np.isclose(angle(P, B, A) + angle(P, C, A), angle(P, B, C) + angle(P, C, B))
assert dist(A, P) > dist(A, I)

ALT = ("A triangle ABC with its circumcircle. The bisector of the angle at A passes through the incentre I and meets "
       "the circumcircle again at L below BC. A dashed circle with the centre L passes through B, I and C. A point P "
       "of the dashed circle inside the triangle is joined to A and to L; the segment AP is longer than AI.")


@figure("g24-cyq-arc-midpoint", size=(3.6, 3.6), alt=ALT)
def arc(c):
    G = centroid(A, B, C)
    c.circle(O, R, color="muted", width=0.7)
    c.circle(L, rL, color="ink", width=0.8, dash="dashed")
    c.polygon([A, B, C], color="ink", width=1.1)
    c.segment(A, L, color="accent", width=0.9)
    c.segment(L, B, color="muted", width=0.6)
    c.segment(L, C, color="muted", width=0.6)
    c.segment(A, P, color="ink", width=0.7)
    c.segment(L, P, color="muted", width=0.6)
    c.point(I, "I", pos=45)
    c.point(P, "P", pos=135)
    point_out(c, A, "A", O)
    c.point(B, "B", pos=170)
    point_out(c, C, "C", G)
    point_out(c, L, "L", O)
