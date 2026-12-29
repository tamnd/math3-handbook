"""G24, Chapter 9, fig:bry-imo2013: IMO 2013, Problem 4.

The program takes W on BC, the feet M and N of the altitudes from B and C, the circles BWN and CWM, and the points X
and Y opposite W on them. It asserts that X, H, Y are collinear with |XH| : |HY| = S_B : S_C, that BX is
perpendicular to BC, and that the second common point Z of the circles is on AW.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (circle_through, circles_meet, dist, foot, orient, orthocentre, pt, sides,  # noqa: E402
                    triangle_from_sides)

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(3.0, 2.7, 2.4)
a, b, c = sides(A, B, C)
SB, SC = (c * c + a * a - b * b) / 2, (a * a + b * b - c * c) / 2
t = 0.38
W = (1 - t) * B + t * C
M, N = foot(B, C, A), foot(C, A, B)
H = orthocentre(A, B, C)
O1, r1 = circle_through(B, W, N)
O2, r2 = circle_through(C, W, M)
X, Y = 2 * O1 - W, 2 * O2 - W
assert abs(orient(X, H, Y)) < 1e-9
assert np.isclose(dist(X, H) / dist(H, Y), SB / SC)
assert abs(float((X - B) @ (C - B))) < 1e-9
Z = [p for p in circles_meet((O1, r1), (O2, r2)) if dist(p, W) > 1e-6][0]
assert abs(orient(A, W, Z)) < 1e-9
assert min(SB, SC, (b * b + c * c - a * a) / 2) > 0

ALT = ("An acute triangle ABC with BC horizontal and A above it, its orthocentre H, and the feet M and N of the "
       "altitudes from B and C, drawn thin. A point W lies on BC, nearer to B. One circle passes through B, W and N, "
       "and another through C, W and M. The diameters WX and WY of the two circles are drawn, and the coloured line "
       "XY passes through H.")


@figure("g24-bry-imo2013", size=(3.2, 2.9), alt=ALT)
def imo2013(cv):
    cv.circle(O1, r1, color="muted", width=0.8)
    cv.circle(O2, r2, color="muted", width=0.8)
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.segment(B, M, color="muted", width=0.5)
    cv.segment(C, N, color="muted", width=0.5)
    cv.segment(W, X, color="ink", width=0.6)
    cv.segment(W, Y, color="ink", width=0.6)
    cv.segment(X, Y, color="accent", width=1.0)
    cv.label(O1 + r1 * np.array([-0.92, -0.39]), r"\omega_1", pos=200, color="ink")
    cv.label(O2 + r2 * np.array([0.92, -0.39]), r"\omega_2", pos=-20, color="ink")
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=230)
    cv.point(C, "C", pos=-50)
    cv.point(W, "W", pos=-104, gap=10)
    cv.point(M, "M", pos=60)
    cv.point(N, "N", pos=110)
    cv.point(H, "H", pos=103, gap=10)
    cv.point(X, "X", pos=90)
    cv.point(Y, "Y", pos=90)
