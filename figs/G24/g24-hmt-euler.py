"""G24, Chapter 6, fig:hmt-euler: the homothety with the centre G and the factor -1/2.

An acute triangle with three different sides. The program asserts that the homothety with the centre G and the factor
-1/2 takes A, B, C to the midpoints of BC, CA, AB and H to O, that the homothety with the centre H and the factor 1/2
takes O to N, and that the nine-point circle has the centre N and the radius R/2.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (centroid, circumcircle, dist, midpoint, orthocentre, triangle_from_sides)  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(6.0, 5.3, 4.5)
O, R = circumcircle(A, B, C)
G, H = centroid(A, B, C), orthocentre(A, B, C)
N = midpoint(O, H)
Ma, Mb, Mc = midpoint(B, C), midpoint(C, A), midpoint(A, B)
for X, Y in ((A, Ma), (B, Mb), (C, Mc), (H, O), (O, N)):
    assert np.allclose(G - 0.5 * (X - G), Y)
assert np.allclose(H + 0.5 * (O - H), N)
for X in (Ma, Mb, Mc):
    assert np.isclose(dist(N, X), R / 2)
assert all(np.dot(P - Q, S - Q) > 0 for Q, P, S in ((A, B, C), (B, C, A), (C, A, B)))
u = (H - O) / dist(O, H)

ALT = ("A triangle ABC with all angles acute, its circumcircle Gamma with the centre O, and the smaller nine-point "
       "circle with the centre N through the midpoints M_a, M_b, M_c of the sides. The medial triangle is drawn in "
       "the accent colour. A dashed line passes through O, G, N and H in this order.")


@figure("g24-hmt-euler", size=(3.0, 3.0), alt=ALT)
def euler(cv):
    cv.circle(O, R, color="ink", width=0.8)
    cv.circle(N, R / 2, color="accent", width=0.8)
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.polygon([Ma, Mb, Mc], color="accent", width=0.7)
    cv.segment(O - 0.6 * u, H + 0.6 * u, color="muted", width=0.6, dash="dashed")
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=210)
    cv.point(C, "C", pos=-30)
    cv.point(Ma, "M_a", pos=-90)
    cv.point(Mb, "M_b", pos=30)
    cv.point(Mc, "M_c", pos=150)
    for X, n in ((O, "O"), (G, "G"), (N, "N"), (H, "H")):
        cv.point(X, n, pos=0 if u[0] < 0 else 180)
    cv.label(O + R * np.array([0.71, 0.71]), r"\Gamma", pos=45)
