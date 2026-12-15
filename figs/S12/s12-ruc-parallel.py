"""S12, Chapter 3, fig:ruc-parallel. A parallel through P: a line through P cuts the line l at Q; the angle at Q
between l and QP is copied at P, on the far side of P. The new line m through P makes equal corresponding angles,
so m is parallel to l.

Method: the arc about Q with radius 1.2 cuts l at A and QP at B. The same arc about P cuts the line QP beyond P at
B', and the arc about B' with the radius AB gives A'. The code checks that A' is at the height of P, so m is
parallel to l, and that the two marked angles are 55 degrees.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import angle_at, dist, meet, polar, trace  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ANG, R = 55.0, 1.2
Q = (0.0, 0.0)
P = polar(Q, 2.8, ANG)
A, B = polar(Q, R, 0), polar(Q, R, ANG)
B2 = polar(P, R, ANG)
A2 = meet(P, R, B2, dist(A, B))[1]
assert abs(A2[1] - P[1]) < 1e-9 and A2[0] > P[0]
assert abs(angle_at(Q, A, B) - ANG) < 1e-9 and abs(angle_at(P, A2, B2) - ANG) < 1e-9


@figure("s12-ruc-parallel", size=(WIDE, 2.4), alt="A line l and a point P above it. A slanted line through P cuts l at Q. An arc about Q marks the angle between l and the slanted line. The same arc about P and a second arc copy this angle at P, above P. The new line m through P is parallel to l, and the two marked angles are equal.")
def parallel(a):
    a.segment((-1.4, 0.0), (4.4, 0.0), color="ink")
    a.segment(polar(Q, -0.8, ANG), polar(Q, 4.4, ANG), color="ink")
    a.arc(Q, R, -8, ANG + 12, color="accent", width=0.6)
    a.arc(P, R, -8, ANG + 12, color="accent", width=0.6)
    trace(a, B2, dist(A, B), A2, span=34)
    a.segment((P[0] - 3.0, P[1]), (P[0] + 2.8, P[1]), color="ink", width=1.0)
    a.angle(Q, A, B, r=10)
    a.angle(P, A2, B2, r=10)
    a.point(Q, "Q", pos="below right")
    a.point(P, "P", pos="above left")
    a.label((4.4, 0.0), "l", pos="above")
    a.label((P[0] + 2.8, P[1]), "m", pos="above")
