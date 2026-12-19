"""S12, Chapter 3, fig:ruc-ssa. The angle at A is 30 degrees and AB = 6 cm; the side BC lies opposite the angle.
The circle about B meets the other arm of the angle (a) twice when BC = 4 cm, (b) once, at a right angle, when
BC = 3 cm, and (c) not at all when BC = 2 cm.

Method: B is 6 cm from A in the direction 30 degrees, so it is 3 cm above the line of the other arm. The code
checks that the circle (B, 4) meets that line in two points on the arm, the circle (B, 3) in one point with a right
angle there, and the circle (B, 2) in none.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import PALE, angle_at, draw_triangle, meet_line, polar, trace  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, END = (0.0, 0.0), (8.6, 0.0)
B = polar(A, 6.0, 30)
TWO = meet_line(B, 4.0, A, END)
ONE = meet_line(B, 3.0, A, END)
assert len(TWO) == 2 and all(0 < X[0] < END[0] for X in TWO)
assert len(ONE) == 1 and abs(angle_at(ONE[0], A, B) - 90) < 1e-6
assert meet_line(B, 2.0, A, END) == []


def frame(cv, mark=r"30^\circ"):
    cv.segment(A, END, color="ink")
    cv.segment(A, B, color="ink")
    cv.angle(A, END, B, r=14 if mark else 9)
    if mark:
        # the label of the angle goes on its own, a little above the lower arm, so that it does not sit on it
        cv.label(A, mark, pos=17, gap=16)
    cv.point(A, "A", pos="below left")
    cv.point(B, "B", pos="above")


@figure("s12-ruc-ssa", size=(WIDE, 1.9), panels=3, alt="Three panels with the same angle of 30 degrees at A and the same side AB. In the first, an arc about B cuts the other arm twice, and two triangles appear. In the second, the arc touches the arm once, at a right angle. In the third, the arc is too short and does not reach the arm.")
def ssa(a, b, c):
    draw_triangle(a, [A, TWO[1], B], fill=PALE)
    draw_triangle(a, [A, TWO[0], B])
    frame(a, mark=None)
    for X in TWO:
        trace(a, B, 4.0, X, span=26)
    a.point(TWO[0], "C", pos="below")
    a.point(TWO[1], "C'", pos="below")
    a.caption = "BC = 4 cm: two"

    draw_triangle(b, [A, ONE[0], B])
    frame(b)
    trace(b, B, 3.0, ONE[0], span=40)
    b.right_angle(ONE[0], B, END)
    b.point(ONE[0], "C", pos="below")
    b.caption = "BC = 3 cm: one"

    frame(c)
    c.arc(B, 2.0, 220, 320, color="accent", width=0.6)
    c.caption = "BC = 2 cm: none"
