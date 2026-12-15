"""S12, Chapter 3, fig:ruc-copy-angle. To copy an angle: (a) an arc about the vertex O cuts the arms at A and B;
(b) the same arc about P cuts the new ray at A', and an arc about A' with the radius AB cuts it at B'. The angle at
P between the rays to A' and B' is a copy of the angle at O.

Method: A' is at the distance OA from P on the ray, and B' is the upper crossing of the circles (P, OA) and (A',
AB). The code checks that the two triangles OAB and PA'B' have the same sides and that the angle at P is 50 degrees,
as the angle at O is.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import angle_at, dist, meet, polar, trace  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ANG, R, ARM = 50.0, 2.0, 3.4
O = (0.0, 0.0)
A, B = polar(O, R, 0), polar(O, R, ANG)
P = (0.0, 0.0)
A2 = (R, 0.0)
B2 = meet(P, R, A2, dist(A, B))[0]
assert abs(dist(P, B2) - R) < 1e-9 and abs(dist(A2, B2) - dist(A, B)) < 1e-9
assert abs(angle_at(P, A2, B2) - ANG) < 1e-9 and abs(angle_at(O, A, B) - ANG) < 1e-9


@figure("s12-ruc-copy-angle", size=(WIDE, 2.2), panels=2, alt="Two panels. In the first, an angle with the vertex O; an arc about O cuts its arms at A and B, and a dashed segment joins A and B. In the second, a ray from P; the same arc about P cuts it at A prime, an arc about A prime cuts the first arc at B prime, and a ray from P through B prime makes an angle equal to the first one.")
def copy_angle(a, b):
    a.segment(O, polar(O, ARM, 0), color="ink")
    a.segment(O, polar(O, ARM, ANG), color="ink")
    a.arc(O, R, -8, ANG + 12, color="accent", width=0.6)
    a.segment(A, B, color="muted", dash="dashed")
    a.angle(O, A, B, r=9)
    a.point(O, "O", pos="below left")
    a.point(A, "A", pos="below right")
    a.point(B, "B", pos="left")
    a.caption = "the given angle"

    b.segment(P, polar(P, ARM, 0), color="ink")
    b.arc(P, R, -8, ANG + 12, color="accent", width=0.6)
    trace(b, A2, dist(A, B), B2, span=30)
    b.segment(P, polar(P, ARM, ANG), color="ink", width=1.0)
    b.angle(P, A2, B2, r=9)
    b.point(P, "P", pos="below left")
    b.point(A2, "A'", pos="below right")
    b.point(B2, "B'", pos="left")
    b.caption = "the copy at P"
