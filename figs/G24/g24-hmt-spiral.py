"""G24, Chapter 6, fig:hmt-spiral: the spiral similarity that takes A to C and B to D, and its centre.

The centre O is the origin, and the map is z -> wz with w = 1.3(cos 90 + i sin 90). The program sets C = wA and
D = wB, computes X as the meeting point of AB and CD and the circles XAC and XBD. It asserts that both circles pass
through O, that O is the second common point of the circles, that X lies outside both segments, and that the
formula o = (c - wa)/(1 - w) of thm:hmt-spiral-centre gives O.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circle_through, circles_meet, dist, line_meet, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

w = 1.3j
O = pt(0.0, 0.0)
A, B = pt(1.2, -1.0), pt(2.0, 0.0)


def f(P):
    z = w * complex(P[0], P[1])
    return pt(z.real, z.imag)


C, D = f(A), f(B)
X = line_meet(A, B, C, D)
GA = circle_through(X, A, C)
GB = circle_through(X, B, D)
for circ in (GA, GB):
    assert np.isclose(dist(circ[0], O), circ[1])
meet = circles_meet(GA, GB)
assert len(meet) == 2 and min(dist(P, O) for P in meet) < 1e-9 and max(dist(P, X) for P in meet) > 1
a, b, c, d = (complex(P[0], P[1]) for P in (A, B, C, D))
ww = (d - c) / (b - a)
assert abs(ww - w) < 1e-12 and abs((c - ww * a) / (1 - ww)) < 1e-12
assert np.dot(X - A, X - B) > 0 and np.dot(X - C, X - D) > 0

ALT = ("Two segments AB and CD, with AB at the lower right and CD at the upper left. The lines AB and CD are "
       "extended and meet at X on the right. Two circles pass through X: one through A and C, one through B and D. "
       "They meet again at the point O on the left. Thin lines join O to A, B, C and D, and the triangles OAB and "
       "OCD have the same shape.")


@figure("g24-hmt-spiral", size=(3.4, 3.0), alt=ALT)
def spiral(cv):
    cv.circle(GA[0], GA[1], color="accent", width=0.7)
    cv.circle(GB[0], GB[1], color="accent", width=0.7)
    cv.segment(A, X, color="muted", width=0.5)
    cv.segment(C, X, color="muted", width=0.5)
    for P in (A, B, C, D):
        cv.segment(O, P, color="muted", width=0.5, dash="dashed")
    cv.segment(A, B, color="ink", width=1.1)
    cv.segment(C, D, color="ink", width=1.1)
    cv.point(O, "O", pos=180)
    cv.point(A, "A", pos=-90)
    cv.point(B, "B", pos=-60)
    cv.point(C, "C", pos=60)
    cv.point(D, "D", pos=150)
    cv.point(X, "X", pos=0)
