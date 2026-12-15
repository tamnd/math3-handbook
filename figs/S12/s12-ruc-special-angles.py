"""S12, Chapter 3, fig:ruc-special-angles. Angles with no protractor: (a) 60 degrees, the corner of the
equilateral triangle on AB; (b) 30 degrees, half of it; (c) 45 degrees, half of a right angle.

Method: in (a) C is the crossing of the circles (A, 3) and (B, 3). In (b) D is the crossing of arcs of one radius
about B and C, away from A. In (c) B and C are 2.6 from A on perpendicular arms, and D is the crossing of arcs about
them. The code checks the three angles.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import angle_at, dist, meet, polar, trace, name  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B, R = (0.0, 0.0), (3.0, 0.0), 3.0
C = meet(A, R, B, R)[0]
D = max(meet(B, 2.2, C, 2.2), key=lambda X: dist(A, X))
assert abs(angle_at(A, B, C) - 60) < 1e-9 and abs(angle_at(A, B, D) - 30) < 1e-9

B3, C3 = (2.6, 0.0), (0.0, 2.6)
D3 = max(meet(B3, 2.6, C3, 2.6), key=lambda X: dist(A, X))
assert abs(angle_at(A, B3, C3) - 90) < 1e-9 and abs(angle_at(A, B3, D3) - 45) < 1e-9


def sixty(cv):
    cv.segment(A, (3.8, 0.0), color="ink")
    cv.arc(A, R, -6, 70, color="accent", width=0.6)
    trace(cv, B, R, C, span=26)
    cv.segment(A, polar(A, 3.8, 60), color="ink")
    cv.point(A, "A", pos="below left")
    name(cv, B, "B", pos="below right")
    name(cv, C, "C", pos="left", gap=8)


@figure("s12-ruc-special-angles", size=(WIDE, 1.9), panels=3, alt="Three panels. In the first, an arc about A and an arc about B cross at C, and the ray AC makes an angle of 60 degrees with AB. In the second, the same angle is cut in half by the ray AD, which makes 30 degrees with AB. In the third, a right angle at A is cut in half by the ray AD, which makes 45 degrees.")
def special_angles(a, b, c):
    sixty(a)
    a.angle(A, B, C, label=r"60^\circ", r=12)
    a.caption = "60 degrees"

    sixty(b)
    trace(b, B, 2.2, D, span=30)
    trace(b, C, 2.2, D, span=30)
    b.segment(A, polar(A, 3.8, 30), color="ink", width=1.0)
    b.angle(A, B, D, label=r"30^\circ", r=16)
    name(b, D, "D", pos="right", gap=8)
    b.caption = "30 degrees"

    c.segment(A, (3.4, 0.0), color="ink")
    c.segment(A, (0.0, 3.4), color="ink")
    c.right_angle(A, B3, C3)
    c.arc(A, 2.6, -6, 96, color="accent", width=0.6)
    trace(c, B3, 2.6, D3, span=26)
    trace(c, C3, 2.6, D3, span=26)
    c.segment(A, polar(A, 4.0, 45), color="ink", width=1.0)
    c.angle(A, B3, D3, label=r"45^\circ", r=16)
    c.point(A, "A", pos="below left")
    name(c, B3, "B", pos="below right")
    name(c, C3, "C", pos="left")
    name(c, D3, "D", pos="right", gap=8)
    c.caption = "45 degrees"
