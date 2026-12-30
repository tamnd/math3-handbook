"""G24, Chapter 8, fig:cxg-opening: Napoleon's triangle from the equilateral triangles outside ABC.

The triangle ABC runs counterclockwise. On each side the program puts the third vertex of the equilateral triangle
outside ABC, with x = -w^2 b - w c for the side BC as in thm:cxg-napoleon, and the same with the letters moved round.
It asserts that X, Y, Z are on the far side of each side from the third vertex, that the centres P, Q, R form an
equilateral triangle, that its centre is the centroid G of ABC, and that p + w q + w^2 r = 0.
"""

import cmath
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import centroid, dist, orient, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

W = cmath.exp(2j * cmath.pi / 3)


def z(P):
    return complex(P[0], P[1])


def p_(c):
    return pt(c.real, c.imag)


A, B, C = pt(0.55, 2.0), pt(-1.4, 0.0), pt(2.1, 0.0)
assert orient(A, B, C) > 0
a, b, c = z(A), z(B), z(C)
x, y, w = -W * W * b - W * c, -W * W * c - W * a, -W * W * a - W * b
X, Y, Zp = p_(x), p_(y), p_(w)
for U, V, T, S in ((B, C, X, A), (C, A, Y, B), (A, B, Zp, C)):
    assert orient(U, V, T) * orient(U, V, S) < 0
    assert np.isclose(dist(U, V), dist(V, T)) and np.isclose(dist(U, V), dist(U, T))
P, Q, R = centroid(B, X, C), centroid(C, Y, A), centroid(A, Zp, B)
assert np.isclose(dist(P, Q), dist(Q, R)) and np.isclose(dist(Q, R), dist(R, P))
G = centroid(A, B, C)
assert np.allclose(centroid(P, Q, R), G)
assert abs(z(P) + W * z(Q) + W * W * z(R)) < 1e-12

ALT = ("A triangle ABC with A at the top, B at the lower left and C at the lower right. On each side an equilateral "
       "triangle stands outside ABC: below BC, to the upper right of CA and to the upper left of AB. A dot marks "
       "the centre of each of them: P below BC, Q to the right, R to the left. A dashed triangle joins P, Q and "
       "R, and it looks equilateral.")


@figure("g24-cxg-opening", size=(3.4, 3.2), alt=ALT)
def opening(cv):
    for U, T, V in ((B, X, C), (C, Y, A), (A, Zp, B)):
        cv.region([U, T, V], color="accent", k=0.88)
        cv.polygon([U, T, V], color="muted", width=0.6)
    cv.polygon([A, B, C], color="ink", width=1.1)
    cv.polygon([P, Q, R], color="accent", width=1.0, dash="dashed")
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=180)
    cv.point(C, "C", pos=0)
    for T, name in ((P, "P"), (Q, "Q"), (R, "R")):
        cv.point(T, name, pos=float(np.degrees(np.arctan2(*(T - G)[::-1]))), color="accent")
