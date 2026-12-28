"""G24, Chapter 2, fig:cyq-ao-altitude: AO and the altitude AD are mirror images in the bisector at A.

An acute triangle ABC in general position with its circumcentre O, the altitude AD, the bisector of the angle at A,
and the feet E and F. The program asserts that the angles BAO and DAC are equal, and so BAD and OAC, that the bisector halves the angle
OAD, and that EF is perpendicular to AO.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, angle_mark, centroid, circumcircle, feet_of_altitudes, incircle, line_meet,  # noqa: E402
                    right_mark, triangle_from_sides)

from mhb.figlib import figure  # noqa: E402


def point_out(cv, P, name, centre, **kw):
    """A dot at P with its label on the side away from the centre."""
    cv.point(P, name, pos=math.degrees(math.atan2(P[1] - centre[1], P[0] - centre[0])), **kw)


A, B, C = triangle_from_sides(6.0, 5.4, 4.2)
O, R = circumcircle(A, B, C)
D, E, F = feet_of_altitudes(A, B, C)
I, _ = incircle(A, B, C)
X = line_meet(A, O, E, F)
Lb = line_meet(A, I, B, C)
assert np.isclose(angle(B, A, O), angle(D, A, C)) and np.isclose(angle(B, A, D), angle(O, A, C))
assert np.isclose(angle(O, A, I), angle(I, A, D))
assert abs(float((O - A) @ (F - E))) < 1e-9
W = line_meet(A, O, B, C)

ALT = ("An acute triangle ABC with its circumcircle and centre O. From A three lines go down to BC: the line through O, "
       "the dashed bisector of the angle at A, and the altitude AD. Equal arcs mark the angle between AB and AD and "
       "the angle between AO and AC. The segment EF joins the feet on CA and AB, and a right-angle mark shows that it "
       "is perpendicular to AO.")


@figure("g24-cyq-ao-altitude", size=(3.6, 3.4), alt=ALT)
def ao(c):
    G = centroid(A, B, C)
    c.circle(O, R, color="muted", width=0.7)
    c.polygon([A, B, C], color="ink", width=1.1)
    c.segment(A, D, color="ink", width=0.8)
    c.segment(A, W, color="accent", width=0.9)
    c.segment(A, Lb, color="ink", width=0.7, dash="dashed")
    c.segment(E, F, color="accent", width=1.1)
    right_mark(c, X, A, E)
    right_mark(c, D, C, A)
    angle_mark(c, A, B, D, n=1, r=22)
    angle_mark(c, A, O, C, n=1, r=22)
    c.point(O, "O", pos=0)
    point_out(c, A, "A", G)
    point_out(c, B, "B", G)
    point_out(c, C, "C", G)
    c.point(D, "D", pos=-90)
    c.point(E, "E", pos=20)
    c.point(F, "F", pos=160)
