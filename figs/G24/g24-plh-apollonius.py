"""G24, Chapter 11, fig:plh-apollonius: the two bisectors at P and the circle of Apollonius.

A = (0, 0), B = (3, 0) and the ratio k = 2. The circle of Apollonius has the centre N = (4, 0) and the radius 2, by
prop:plh-apollonius (b), and P is its point at 105 degrees about N. The program computes the points C and D where
the bisectors at P meet AB, and asserts that |PA| = 2|PB|, that (A, B; C, D) = -1, that the angle CPD is right,
and that C and D are the ends of the diameter of the circle on AB.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, line_meet, on_circle, pt, right_mark  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B = pt(0.0, 0.0), pt(3.0, 0.0)
N, RHO = pt(4.0, 0.0), 2.0
P = on_circle((N, RHO), 105.0)
ua, ub = (A - P) / dist(A, P), (B - P) / dist(B, P)
C = line_meet(P, P + ua + ub, A, B)
D = line_meet(P, P + ua - ub, A, B)
assert np.isclose(dist(P, A), 2 * dist(P, B))
a, b, c, d = A[0], B[0], C[0], D[0]
assert np.isclose((c - a) * (d - b) / ((c - b) * (d - a)), -1.0)
assert np.isclose(float((C - P) @ (D - P)), 0.0)
assert np.allclose(C, pt(2.0, 0.0)) and np.allclose(D, pt(6.0, 0.0))

ALT = ("A horizontal line with the points A, B, C, N, D from left to right. A point P lies above it. Segments join P "
       "to A and B, and the bisectors of the angle APB and of its supplement meet the line at C and D, with a "
       "right-angle mark at P. A coloured circle with the diameter CD and the centre N passes through P.")


@figure("g24-plh-apollonius", size=(3.6, 2.2), alt=ALT)
def apollonius(cv):
    cv.segment(pt(-0.4, 0.0), pt(6.5, 0.0), color="muted", width=0.7)
    cv.circle(N, RHO, color="accent", width=1.0)
    cv.segment(P, A, color="ink", width=0.8)
    cv.segment(P, B, color="ink", width=0.8)
    cv.segment(P, C, color="ink", width=0.7, dash="dashed")
    cv.segment(P, D, color="ink", width=0.7, dash="dashed")
    right_mark(cv, P, C, D)
    cv.point(P, "P", pos=110)
    cv.point(A, "A", pos=-90)
    cv.point(B, "B", pos=-90)
    cv.point(C, "C", pos=-120)
    cv.point(N, "N", pos=-90)
    cv.point(D, "D", pos=-60)
