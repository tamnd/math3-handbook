"""G24, Chapter 3, fig:rax-imo1995: IMO 1995, Problem 1.

A, B, C, D are on a line in this order. The circles on the diameters AC and BD meet at X and Y, and XY meets BC at Z.
P is a point of XY other than Z; CP meets the first circle again at M, and BP meets the second circle again at N. The
program asserts that B, C, M, N are concyclic, that A, M, N, D are concyclic, and that AM, DN and XY meet at one point
S, the radical centre of the three circles.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (circle_through, circles_meet, dist, line_meet, midpoint, orient, pt,  # noqa: E402
                    second_point)
from g24rax import power, radical_centre  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C, D = pt(-2.4, 0), pt(-0.3, 0), pt(0.9, 0), pt(2.6, 0)
W1 = (midpoint(A, C), dist(A, C) / 2)
W2 = (midpoint(B, D), dist(B, D) / 2)
X, Y = sorted(circles_meet(W1, W2), key=lambda Q: -Q[1])
Z = line_meet(X, Y, A, D)
assert B[0] < Z[0] < C[0]
P = Z + 0.7 / dist(X, Z) * (X - Z)
assert 0 < dist(Z, P) < dist(Z, X)
M = second_point(C, P, W1)
N = second_point(B, P, W2)
assert np.isclose(power(M, W1), 0.0) and np.isclose(power(N, W2), 0.0)
assert np.isclose(power(P, W1), power(P, W2))
O3, r3 = circle_through(B, C, M)
assert np.isclose(dist(O3, N), r3)
W3 = circle_through(A, M, N)
assert np.isclose(dist(W3[0], D), W3[1])
S = radical_centre(W1, W2, W3)
for U, V in ((A, M), (D, N), (X, Y)):
    assert abs(orient(U, V, S)) < 1e-9

ALT = ("Four points A, B, C, D on a horizontal line, with the circles on the diameters AC and BD, which meet at X above "
       "and Y below the line. The common chord XY is dashed and meets the line at Z. A point P on XY between Z and X is "
       "joined to C and to B; these lines go on to meet the circles again at M and N. A dashed circle passes "
       "through A, M, N and D, and the lines AM, DN and XY meet at one point S.")


@figure("g24-rax-imo1995", size=(3.0, 3.4), alt=ALT)
def imo1995_fig(cv):
    cv.segment(A - pt(0.3, 0), D + pt(0.3, 0), color="ink", width=0.7)
    cv.circle(W1[0], W1[1], color="ink", width=0.8)
    cv.circle(W2[0], W2[1], color="ink", width=0.8)
    cv.circle(W3[0], W3[1], color="muted", width=0.7, dash="dashed")
    cv.segment(Y - 0.2 * (X - Y) / dist(X, Y), S + 0.2 * (X - Y) / dist(X, Y), color="accent", width=0.8, dash="dashed")
    cv.segment(C, M, color="muted", width=0.6)
    cv.segment(B, N, color="muted", width=0.6)
    cv.segment(A, S, color="accent", width=0.8)
    cv.segment(D, S, color="accent", width=0.8)
    for Q, lab, pos in ((A, "A", -40), (B, "B", -120), (C, "C", -60), (D, "D", -140), (X, "X", -10), (Y, "Y", 12),
                        (Z, "Z", -45), (P, "P", 180), (M, "M", 150), (N, "N", 30), (S, "S", 0)):
        cv.point(Q, lab, pos=pos)
