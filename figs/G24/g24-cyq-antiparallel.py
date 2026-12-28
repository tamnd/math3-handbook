"""G24, Chapter 2, fig:cyq-antiparallel: an antiparallel to BC.

A triangle ABC in general position, its circumcircle and the tangent t at A. A circle through B and C meets the lines
AB and AC again at P and Q. The program asserts that PQ is parallel to t and that the directed angle from AB to PQ is
the directed angle from BC to CA, and it marks the equal ordinary angles APQ and ACB.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, angle_mark, centroid, circle_through, circumcircle, dline, same_mod180,  # noqa: E402
                    second_point, tangent_dir, triangle_from_sides)

from mhb.figlib import figure  # noqa: E402


def point_out(cv, P, name, centre, **kw):
    """A dot at P with its label on the side away from the centre."""
    cv.point(P, name, pos=math.degrees(math.atan2(P[1] - centre[1], P[0] - centre[0])), **kw)


A, B, C = triangle_from_sides(5.0, 4.4, 3.6)
O, R = circumcircle(A, B, C)
P = A + 0.58 * (B - A)  # a point of the side AB; the circle BCP meets AC again at Q
w = circle_through(B, C, P)
K = w[0]
Q = second_point(C, A, w)
T = tangent_dir((O, R), A)
assert same_mod180(dline(P, Q, A, A + T), 0.0)
assert same_mod180(dline(A, B, P, Q), dline(B, C, C, A))
assert np.isclose(angle(A, P, Q), angle(A, C, B))
assert float((P - A) @ (B - A)) > 0 and float((P - A) @ (B - A)) < float((B - A) @ (B - A))  # P inside the side AB
assert float((Q - A) @ (C - A)) > 0 and float((Q - A) @ (C - A)) < float((C - A) @ (C - A))
assert np.allclose(circle_through(B, C, P)[0], K)

ALT = ("A triangle ABC with its circumcircle. A second circle passes through B and C and crosses the side AB at P and "
       "the side AC at Q. The segment PQ is drawn thick. The tangent t to the circumcircle at A is parallel to PQ. "
       "Equal single arcs mark the angle APQ and the angle ACB.")


@figure("g24-cyq-antiparallel", size=(3.6, 3.2), alt=ALT)
def antiparallel(c):
    G = centroid(A, B, C)
    c.circle(O, R, color="muted", width=0.7)
    c.circle(*w, color="ink", width=0.7, dash="dashed")
    c.polygon([A, B, C], color="ink", width=1.1)
    c.segment(A - 1.9 * T, A + 1.9 * T, color="accent", width=0.9)
    c.segment(P, Q, color="accent", width=1.3)
    angle_mark(c, P, A, Q, n=1, r=10)
    angle_mark(c, C, A, B, n=1, r=10)
    c.label(A + 1.7 * T, "t", pos=90)
    point_out(c, A, "A", G)
    point_out(c, B, "B", G)
    point_out(c, C, "C", G)
    c.point(P, "P", pos=170)
    c.point(Q, "Q", pos=10)
