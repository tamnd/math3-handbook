"""S12, Chapter 3, fig:ruc-perp-bisector. The perpendicular bisector of AB: arcs of one radius about A and about B
cross at P and Q, and the line PQ cuts AB at its midpoint M at a right angle. A point R of the line is as far from
A as from B.

Method: P and Q are the crossings of the circles (A, 3.4) and (B, 3.4), with AB = 5. The code checks that M is
halfway from A to B, that PQ is perpendicular to AB, and that RA = RB for the point R of PQ.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import angle_at, dist, meet, trace, name  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B, RAD = (0.0, 0.0), (5.0, 0.0), 3.4
P, Q = meet(A, RAD, B, RAD)
M = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
R = (M[0], 1.4)
assert abs(dist(A, M) - dist(M, B)) < 1e-9 and abs(M[1]) < 1e-9
assert abs(angle_at(M, B, P) - 90) < 1e-9 and abs(dist(R, A) - dist(R, B)) < 1e-9


@figure("s12-ruc-perp-bisector", size=(WIDE, 2.8), alt="A segment AB. Arcs of the same radius about A and about B cross at P above AB and at Q below it. The line PQ cuts AB at its midpoint M at a right angle; the two halves of AB carry the same mark. A point R on PQ is joined to A and to B by dashed segments with the same mark.")
def perp_bisector(a):
    a.segment(A, B, color="ink")
    for X in (P, Q):
        trace(a, A, RAD, X, span=16)
        trace(a, B, RAD, X, span=16)
    a.segment((P[0], P[1] + 0.4), (Q[0], Q[1] - 0.4), color="ink", width=1.0)
    a.right_angle(M, B, P)
    a.equal_marks(A, M, 1)
    a.equal_marks(M, B, 1)
    a.segment(R, A, color="muted", dash="dashed")
    a.segment(R, B, color="muted", dash="dashed")
    a.equal_marks(R, A, 2)
    a.equal_marks(R, B, 2)
    a.points([A, B], ["A", "B"], pos=["left", "right"])
    name(a, P, "P", pos="left")
    name(a, Q, "Q", pos="left")
    a.point(M, "M", pos="below right")
    a.point(R, "R", pos="above right")
