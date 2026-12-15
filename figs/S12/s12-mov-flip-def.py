"""S12, Chapter 4, fig:mov-flip-def. The flip in a line m. The point P goes to P' on the other side of m: the
segment PP' crosses m at a right angle at M, and PM = MP'. The point Q on m does not move.

Method: P' is computed with the formula of a flip (the foot of the perpendicular, and as far again). The code
checks that M is on m, that PP' is perpendicular to m (the dot product is 0), that PM = MP', and that Q is fixed.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import close, dist, flip, mirror  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

M0, M1 = (-0.4, -0.3), (4.4, 3.3)
P = (0.8, 2.4)
P1 = flip(P, M0, M1)
M = ((P[0] + P1[0]) / 2, (P[1] + P1[1]) / 2)
Q = (3.2, 2.4)
D = (M1[0] - M0[0], M1[1] - M0[1])

assert abs((M[0] - M0[0]) * D[1] - (M[1] - M0[1]) * D[0]) < 1e-9
assert abs((P1[0] - P[0]) * D[0] + (P1[1] - P[1]) * D[1]) < 1e-9
assert abs(dist(P, M) - dist(M, P1)) < 1e-9
assert close(flip(Q, M0, M1), Q)


@figure("s12-mov-flip-def", size=(WIDE, 2.1), alt="A dashed slanted line m. A point P above it and its image P prime below it. The segment from P to P prime meets m at M at a right angle, with equal marks on its two halves. A point Q on the line m is its own image.")
def mov_flip_def(c):
    mirror(c, M0, M1, "m", pos="right")
    c.segment(P, P1, color="ink")
    c.right_angle(M, P, M1)
    c.equal_marks(P, M, 1)
    c.equal_marks(M, P1, 1)
    c.point(P, "P", pos="above left")
    c.point(P1, "P'", pos="below right")
    c.point(M, "M", pos="below right")
    c.point(Q, "Q = Q'", pos="above left")
