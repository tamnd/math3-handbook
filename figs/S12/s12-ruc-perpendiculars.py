"""S12, Chapter 3, fig:ruc-perpendiculars. Two perpendiculars to a line: (a) at the point P of the line, from the
points A and B that a circle about P cuts on it; (b) from the point P off the line, from the points A and B that an
arc about P cuts on it, with the crossing D of two arcs on the other side.

Method: in both panels P is as far from A as from B, and so is the crossing of the two arcs of one radius about A
and B. The code checks that the line through these two points is perpendicular to the line AB, and in (b) that it
meets AB at the foot F of P.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import angle_at, dist, foot, meet, meet_line, trace, name  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

L0, L1 = (-2.8, 0.0), (2.8, 0.0)
P1 = (0.0, 0.0)
A1, B1 = meet_line(P1, 1.6, L0, L1)
C1 = meet(A1, 2.6, B1, 2.6)[0]
assert abs(angle_at(P1, B1, C1) - 90) < 1e-9

P2 = (0.4, 2.0)
A2, B2 = meet_line(P2, 2.6, L0, L1)
D2 = meet(A2, 2.4, B2, 2.4)[1]
F2 = foot(P2, L0, L1)
assert D2[1] < 0 and abs(D2[0] - P2[0]) < 1e-9 and abs(F2[0] - P2[0]) < 1e-9
assert abs(dist(P2, A2) - dist(P2, B2)) < 1e-9


@figure("s12-ruc-perpendiculars", size=(WIDE, 2.4), panels=2, alt="Two panels. In the first, a point P on a line; a circle about P cuts the line at A and B, arcs about A and B cross at C above the line, and the line PC is perpendicular to the first line. In the second, a point P above a line; an arc about P cuts the line at A and B, arcs about A and B cross at D below the line, and the line PD meets the first line at a right angle at F.")
def perpendiculars(a, b):
    a.segment(L0, L1, color="ink")
    trace(a, P1, 1.6, A1, span=30)
    trace(a, P1, 1.6, B1, span=30)
    trace(a, A1, 2.6, C1, span=26)
    trace(a, B1, 2.6, C1, span=26)
    a.segment(P1, (C1[0], C1[1] + 0.4), color="ink", width=1.0)
    a.right_angle(P1, B1, C1)
    a.point(P1, "P", pos="below")
    name(a, A1, "A", pos="below right")
    name(a, B1, "B", pos="below right")
    name(a, C1, "C", pos="left")
    a.caption = "at a point of the line"

    b.segment(L0, L1, color="ink")
    trace(b, P2, 2.6, A2, span=24)
    trace(b, P2, 2.6, B2, span=24)
    trace(b, A2, 2.4, D2, span=26)
    trace(b, B2, 2.4, D2, span=26)
    b.segment((P2[0], P2[1] + 0.3), D2, color="ink", width=1.0)
    b.right_angle(F2, L1, P2)
    b.point(P2, "P", pos="right")
    name(b, A2, "A", pos="below left")
    name(b, B2, "B", pos="below right")
    name(b, D2, "D", pos="right")
    b.point(F2, "F", pos="below left")
    b.caption = "from a point off the line"
