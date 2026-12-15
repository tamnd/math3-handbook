"""S12, Chapter 10, fig:dist-midpoint. The points A, B and M, whose coordinates are the means of the coordinates of
A and B. The two small right triangles AKM and MLB have equal legs, so AM = MB.

Method: A = (1, 1), B = (7, 5), so M = (4, 3), K = (4, 1) and L = (7, 3). The asserts check the equal legs and
AM + MB = AB.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import dist2, mid  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B = np.array([1.0, 1.0]), np.array([7.0, 5.0])
M = mid(A, B)
K, L = np.array([M[0], A[1]]), np.array([B[0], M[1]])
assert dist2(A, K) == dist2(M, L) and dist2(K, M) == dist2(L, B)
assert abs(2 * dist2(A, M) ** 0.5 - dist2(A, B) ** 0.5) < 1e-9


@figure("s12-dist-midpoint", size=(2.9, 2.0), alt="The segment from A to B with the point M in the middle. Below the half AM is a small right triangle A K M with a horizontal leg A K and a vertical leg K M. Below the half M B is a second small right triangle M L B of the same size. The equal legs have the same marks.")
def midpoint(c):
    for p, q, r in ((A, K, M), (M, L, B)):
        c.polygon([p, q, r], fill=None, color="muted", width=0.8, dash="dashed")
        c.right_angle(q, p, r, s=5)
    c.equal_marks(A, K, 1)
    c.equal_marks(M, L, 1)
    c.equal_marks(K, M, 2)
    c.equal_marks(L, B, 2)
    c.segment(A, B, color="accent", width=1.4)
    c.point(A, "A(x_1, y_1)", pos="left", color="accent", r=2.2)
    c.point(B, "B(x_2, y_2)", pos="right", color="accent", r=2.2)
    c.point(M, "M", pos="above left", color="accent", r=2.2)
    c.point(K, "K", pos="below", r=1.5)
    c.point(L, "L", pos="below right", r=1.5)
