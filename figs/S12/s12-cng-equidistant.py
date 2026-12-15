"""S12, Chapter 5, fig:cng-equidistant. The perpendicular bisector of AB, with the midpoint M and a point P of it.
The triangles PMA and PMB share the side PM, have AM = MB and right angles at M, and PA = PB.

Method: A = (0, 0), B = (4, 0), M = (2, 0), and P = (2, 2.4) on the vertical line through M. The code checks that
PA = PB and that the angle at M is a right angle.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import PALE, P, angle_at, dist, mid  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

A, B = P(0, 0), P(4, 0)
M = mid(A, B)
Q = P(2, 2.4)
assert abs(dist(Q, A) - dist(Q, B)) < 1e-9 and abs(angle_at(M, A, Q) - 90) < 1e-9


@figure("s12-cng-equidistant", size=(HALF, 1.9), alt="A segment AB with its midpoint M and the perpendicular bisector through M, dashed. A point P on the bisector is joined to A and to B. AM and MB carry one stroke, PA and PB carry two strokes, and there is a right angle at M.")
def equidistant(a):
    a.polygon([tuple(A), tuple(B), tuple(Q)], fill=PALE, color="ink")
    a.segment(M + P(0, -0.6), M + P(0, 3.0), color="muted", dash="dashed")
    a.segment(Q, M)
    a.right_angle(M, B, Q)
    a.equal_marks(A, M, n=1)
    a.equal_marks(M, B, n=1)
    a.equal_marks(Q, A, n=2)
    a.equal_marks(Q, B, n=2)
    a.points([A, B, M, Q], ["A", "B", "M", "P"], pos=["below left", "below right", "below left", "above right"])
