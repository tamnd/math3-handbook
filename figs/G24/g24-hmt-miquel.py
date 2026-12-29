"""G24, Chapter 6, fig:hmt-miquel: the Miquel point of a complete quadrilateral as the centre of two spiral similarities.

Four points A, B, C, D, no three collinear. The program computes X = AB meet CD and Y = AC meet BD, the centre M of
the spiral similarity that takes A to C and B to D, and the centre of the one that takes A to B and C to D. It asserts
that both centres are the same point M, that M lies on the four circles XAC, XBD, YAB and YCD, and that M is none of
the six vertices.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circle_through, dist, line_meet, orient, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C, D = pt(0.0, 0.0), pt(3.0, 0.0), pt(0.45, 2.876), pt(2.16, 1.805)
for P, Q, R in ((A, B, C), (A, B, D), (A, C, D), (B, C, D)):
    assert abs(orient(P, Q, R)) > 0.5
X = line_meet(A, B, C, D)
Y = line_meet(A, C, B, D)


def centre(P, Q, R, S):
    """Centre of the spiral similarity that takes P to R and Q to S."""
    p, q, r, s = (complex(Z[0], Z[1]) for Z in (P, Q, R, S))
    w = (s - r) / (q - p)
    o = (r - w * p) / (1 - w)
    return pt(o.real, o.imag)


M = centre(A, B, C, D)
assert dist(M, centre(A, C, B, D)) < 1e-9
CIRCLES = [circle_through(*T) for T in ((X, A, C), (X, B, D), (Y, A, B), (Y, C, D))]
for c, r in CIRCLES:
    assert np.isclose(dist(M, c), r)
assert min(dist(M, P) for P in (A, B, C, D, X, Y)) > 0.3

ALT = ("Four points A, B, C, D. The lines AB and CD meet at X on the right, and the lines AC and BD meet at Y at "
       "the top. Four circles are drawn, through X, A, C, through X, B, D, through Y, A, B and through Y, C, D. All "
       "four pass through one point M at the upper right, the Miquel point.")


@figure("g24-hmt-miquel", size=(3.3, 3.3), alt=ALT)
def miquel(cv):
    for c, r in CIRCLES:
        cv.circle(c, r, color="accent", width=0.6)
    cv.segment(A - 0.1 * (X - A), X + 0.1 * (X - A), color="ink", width=0.8)
    cv.segment(C - 0.15 * (X - C), X + 0.03 * (X - C), color="ink", width=0.8)
    cv.segment(A - 0.1 * (Y - A), Y + 0.1 * (Y - A), color="ink", width=0.8)
    cv.segment(B - 0.02 * (Y - B), Y + 0.1 * (Y - B), color="ink", width=0.8)
    cv.point(A, "A", pos=-135)
    cv.point(B, "B", pos=-90)
    cv.point(C, "C", pos=187)
    cv.point(D, "D", pos=-150)
    cv.point(X, "X", pos=-75)
    cv.point(Y, "Y", pos=165)
    cv.point(M, "M", pos=45)
