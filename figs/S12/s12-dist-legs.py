"""S12, Chapter 10, fig:dist-legs. Two points A(x_1, y_1) and B(x_2, y_2). The corner C(x_2, y_1) makes a right
triangle with the horizontal leg x_2 - x_1, the vertical leg y_2 - y_1 and the hypotenuse AB.

Method: A = (1.2, 1), B = (5, 3.6) in the first quadrant, so that both legs are positive and the labels fit. The
asserts check that the corner C has the first coordinate of B and the second coordinate of A.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import dist2  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B = np.array([1.2, 1.0]), np.array([5.0, 3.6])
C = np.array([B[0], A[1]])
assert C[0] == B[0] and C[1] == A[1]
assert abs(dist2(A, B) - (dist2(A, C) + dist2(C, B))) < 1e-9


@figure("s12-dist-legs", size=(2.9, 2.2), alt="Axes x and y. The point A has the coordinates x 1 and y 1, the point B the coordinates x 2 and y 2. A dashed horizontal leg goes from A to the corner C, below B, and a dashed vertical leg goes from C up to B. The legs are marked x 2 minus x 1 and y 2 minus y 1, with a right angle at C. The segment AB is the hypotenuse.")
def legs(c):
    c.path([(-0.3, 0), (6.0, 0)], color="ink", width=0.7, arrow="->")
    c.path([(0, -0.3), (0, 4.4)], color="ink", width=0.7, arrow="->")
    c.label((6.0, 0), "x", pos="below")
    c.label((0, 4.4), "y", pos="left")
    for p, q in ((A, (A[0], 0)), (B, (B[0], 0)), (A, (0, A[1])), (B, (0, B[1]))):
        c.segment(p, q, color="light", width=0.5)
    c.label((A[0], 0), "x_1", pos="below")
    c.label((B[0], 0), "x_2", pos="below")
    c.label((0, A[1]), "y_1", pos="left")
    c.label((0, B[1]), "y_2", pos="left")
    c.segment(A, C, color="muted", width=0.9, dash="dashed")
    c.segment(C, B, color="muted", width=0.9, dash="dashed")
    c.right_angle(C, A, B)
    c.segment(A, B, color="accent", width=1.4)
    c.point(A, "A(x_1, y_1)", pos="above left", color="accent", r=2.2)
    c.point(B, "B(x_2, y_2)", pos="above", color="accent", r=2.2)
    c.point(C, "C", pos="below right", r=1.6)
    c.label((A + C) / 2, "x_2 - x_1", pos="below", size="small")
    c.label((C + B) / 2, "y_2 - y_1", pos="right", size="small")
