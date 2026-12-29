"""G24, Chapter 9, fig:bry-imo2014: IMO 2014, Problem 4.

The program puts P and Q on BC with |BP| = c^2/a and |CQ| = b^2/a, and asserts the two equal angles of the problem. It
reflects A in P and in Q, meets the lines BM and CN at S, and asserts that S is on the circumcircle and on the line
from A to the point (0 : b^2 : c^2) of BC, the symmedian, and that S = (-a^2 : 2b^2 : 2c^2).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, circumcircle, dist, line_meet, orient, pt, sides, triangle_from_sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(3.0, 2.6, 2.25)
a, b, c = sides(A, B, C)
u = (C - B) / a
P = B + (c * c / a) * u
Q = C - (b * b / a) * u
assert np.isclose(angle(P, A, B), angle(B, C, A)) and np.isclose(angle(C, A, Q), angle(A, B, C))
M, N = 2 * P - A, 2 * Q - A
S = line_meet(B, M, C, N)
O, R = circumcircle(A, B, C)
assert np.isclose(dist(O, S), R)
K = (b * b * B + c * c * C) / (b * b + c * c)
assert abs(orient(A, K, S)) < 1e-9
w = np.array([-a * a, 2 * b * b, 2 * c * c])
assert np.allclose(S, (w[0] * A + w[1] * B + w[2] * C) / w.sum())
assert max(angle(B, A, C), angle(A, B, C), angle(B, C, A)) < 90
assert (Q - B) @ u < (P - B) @ u


def far(X, Y, Z):
    """Of Y and Z on a ray from X, the one farther from X."""
    return Y if dist(X, Y) > dist(X, Z) else Z


ALT = ("An acute triangle ABC in its circumcircle, with BC horizontal and A above it. The points Q and P lie on BC, "
       "Q nearer to B. The segment from A through P goes on to M below BC, with |AP| = |PM|, and the segment from A "
       "through Q goes on to N in the same way. The coloured lines BM and CN meet at S on the arc BC below the "
       "base. A dashed line from A through S is the symmedian.")


@figure("g24-bry-imo2014", size=(2.8, 3.0), alt=ALT)
def imo2014(cv):
    cv.circle(O, R, color="muted", width=0.7)
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.segment(A, M, color="ink", width=0.6)
    cv.segment(A, N, color="ink", width=0.6)
    cv.segment(B, far(B, M, S), color="accent", width=0.9)
    cv.segment(C, far(C, N, S), color="accent", width=0.9)
    cv.segment(A, S, color="muted", width=0.6, dash="dashed")
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=180)
    cv.point(C, "C", pos=0)
    cv.point(P, "P", pos=60)
    cv.point(Q, "Q", pos=120)
    cv.point(M, "M", pos=-20)
    cv.point(N, "N", pos=200)
    cv.point(S, "S", pos=-90)
