"""G24, Chapter 5, fig:tcc-nine-point: the nine-point circle of an obtuse triangle and the line O, G, N, H.

The triangle has an obtuse angle at B, so H is outside and the foot D of the altitude from A is outside the side BC.
The program asserts that h = a + b + c with the origin at O, that N is the midpoint of OH and of M_a A_1, that the
nine points are at the distance R/2 from N, that G is on OH with OG = OH/3, and that the angle M_a D A_1 is right.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, centroid, circumcircle, dist, feet_of_altitudes, midpoint, orient,  # noqa: E402
                    orthocentre, triangle_from_sides)

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(4.6, 6.18, 3.1)
assert angle(A, B, C) > 90
O, R = circumcircle(A, B, C)
H = orthocentre(A, B, C)
assert np.allclose(H - O, (A - O) + (B - O) + (C - O))
N = midpoint(O, H)
G = centroid(A, B, C)
assert np.allclose(G - O, (H - O) / 3)
Ma = midpoint(B, C)
A1 = midpoint(A, H)
assert np.allclose(midpoint(Ma, A1), N)
D, E, F = feet_of_altitudes(A, B, C)
assert D[0] < 0
for X in (Ma, midpoint(C, A), midpoint(A, B), D, E, F, A1, midpoint(B, H), midpoint(C, H)):
    assert np.isclose(dist(N, X), R / 2)
assert np.isclose(angle(Ma, D, A1), 90.0)
assert abs(orient(O, G, H)) < 1e-9

ALT = ("A triangle ABC with an obtuse angle at B and its circumcircle with the centre O. The orthocentre H is outside "
       "the triangle, below B. The points O, G, N and H lie on one line, with N the midpoint of OH. The nine-point "
       "circle has the centre N. A dashed diameter joins the midpoint M_a of BC to the midpoint A_1 of AH, and the "
       "foot D of the altitude from A, on the line BC beyond B, carries a right angle mark.")


@figure("g24-tcc-nine-point", size=(3.0, 3.6), alt=ALT)
def nine(cv):
    cv.circle(O, R, color="muted", width=0.6)
    cv.circle(N, R / 2, color="accent", width=0.9)
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.segment(D, C, color="ink", width=0.6)
    cv.segment(A, H, color="muted", width=0.6)
    cv.segment(H, D, color="muted", width=0.6)
    cv.segment(O, H, color="ink", width=0.8)
    cv.segment(Ma, A1, color="accent", width=0.8, dash="dashed")
    cv.right_angle(D, Ma, A1)
    cv.point(A, "A", pos=150)
    cv.point(B, "B", pos=-115)
    cv.point(C, "C", pos=-45)
    cv.point(O, "O", pos=0)
    cv.point(G, "G", pos=-35)
    cv.point(N, "N", pos=145)
    cv.point(H, "H", pos=-90)
    cv.point(Ma, "M_a", pos=-40)
    cv.point(A1, "A_1", pos=180)
    cv.point(D, "D", pos=-135)
