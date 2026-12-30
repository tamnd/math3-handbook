"""G24, Chapter 12, fig:pbf-brianchon: six tangents of a circle and the three diagonals of their hexagon.

The touch points A to F lie on the unit circle at the angles 0, 45, 120, 195, 245 and 300 degrees. P_i is the meeting
point of the tangents at two neighbours. The program asserts that P_1P_4, P_2P_5, P_3P_6 pass through one point Q, and
that Q is the pole of the Pascal line of ABCDEF: Q . X = 1 for the three Pascal points X.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, line_meet, orient, pt  # noqa: E402
from g24pbf import Lines  # noqa: E402

from mhb.figlib import figure  # noqa: E402

ANG = [0, 45, 120, 195, 245, 300]
T = [pt(np.cos(np.radians(t)), np.sin(np.radians(t))) for t in ANG]


def tangent_meet(i, j):
    u, v = ANG[i], ANG[j]
    m = np.radians(u + (v - u) % 360 / 2)
    return pt(np.cos(m), np.sin(m)) / np.cos(np.radians((v - u) % 360 / 2))


P = [tangent_meet(i, (i + 1) % 6) for i in range(6)]
for i in range(6):
    assert abs(np.dot(P[i] - T[i], T[i])) < 1e-9 and abs(np.dot(P[i] - T[(i + 1) % 6], T[(i + 1) % 6])) < 1e-9
Q = line_meet(P[0], P[3], P[1], P[4])
assert abs(orient(P[2], P[5], Q)) < 1e-9
A, B, C, D, E, F = T
for X in (line_meet(A, B, D, E), line_meet(B, C, E, F), line_meet(C, D, F, A)):
    assert abs(np.dot(Q, X) - 1) < 1e-9
assert dist(Q, pt(0, 0)) > 0.1

ALT = ("A circle omega with six touch points A to F. The tangents at these points form a hexagon P_1 to P_6 around the "
       "circle. The three diagonals P_1P_4, P_2P_5 and P_3P_6 are drawn and pass through one point Q inside the circle.")


@figure("g24-pbf-brianchon", size=(3.0, 3.0), alt=ALT)
def brianchon(cv):
    L = Lines(cv)
    O1 = (pt(0, 0), 1.0)
    cv.circle(pt(0, 0), 1.0, color="ink", width=0.8)
    for i in range(6):
        L.seg(P[i - 1], P[i], color="ink", width=0.9)
    for i in range(3):
        L.seg(P[i], P[i + 3], color="accent", width=0.8)
    for X, n in zip(T, "ABCDEF"):
        cv.point(X, n, pos=float(np.degrees(np.arctan2(X[1], X[0]))) + 180)
    for i in range(6):
        cv.point(P[i], f"P_{i + 1}", pos=float(np.degrees(np.arctan2(P[i][1], P[i][0]))))
    cv.point(Q, "Q", color="accent", pos=L.free(Q))
    cv.label(pt(np.cos(np.radians(100)), np.sin(np.radians(100))) * 0.82, "\\omega")
