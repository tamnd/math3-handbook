"""S12, Chapter 3, fig:ruc-angle-bisector. The bisector of the angle at O: an arc about O cuts the arms at A and B,
arcs of one radius about A and about B cross at C, and the ray OC cuts the angle into two equal angles.

Method: the angle is 70 degrees. A and B are 2.4 from O on the arms, and C is the crossing of the circles (A, 2)
and (B, 2) away from O. The code checks that the angles AOC and COB are 35 degrees each.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import angle_at, dist, meet, polar, trace, name  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ANG, ARM, R1, R2 = 70.0, 4.2, 2.4, 2.0
O = (0.0, 0.0)
A, B = polar(O, R1, 0), polar(O, R1, ANG)
C = max(meet(A, R2, B, R2), key=lambda X: dist(O, X))
assert abs(angle_at(O, A, C) - ANG / 2) < 1e-9 and abs(angle_at(O, C, B) - ANG / 2) < 1e-9


@figure("s12-ruc-angle-bisector", size=(WIDE, 2.6), alt="An angle with the vertex O. An arc about O cuts the arms at A and B. Arcs of the same radius about A and about B cross at C. The ray from O through C cuts the angle into two angles with the same mark.")
def angle_bisector(a):
    a.segment(O, polar(O, ARM, 0), color="ink")
    a.segment(O, polar(O, ARM, ANG), color="ink")
    a.arc(O, R1, -3, ANG + 3, color="accent", width=0.6)
    trace(a, A, R2, C, span=30)
    trace(a, B, R2, C, span=30)
    a.segment(O, polar(O, ARM + 0.4, ANG / 2), color="ink", width=1.0)
    a.angle(O, A, C, r=16)
    a.angle(O, C, B, r=19)
    a.point(O, "O", pos="below left")
    name(a, A, "A", pos="below right")
    name(a, B, "B", pos="left")
    name(a, C, "C", pos="below right")
