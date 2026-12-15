"""S12, Chapter 3, fig:ruc-no-triangle. Three lengths that give no triangle: (a) 2 cm, 3 cm and 6 cm, where the
circles about A and B do not meet; (b) 3 cm, 4 cm and 7 cm, where the circles touch at one point T of AB, so the
three points lie on one line.

Method: the circles are (A, 2) and (B, 3) with AB = 6, and (A, 3) and (B, 4) with AB = 7. The code checks that the
first pair has no crossing and that the second pair has one crossing, on the segment AB.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import meet  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A1, B1 = (0.0, 0.0), (6.0, 0.0)
A2, B2 = (0.0, 0.0), (7.0, 0.0)
assert meet(A1, 2.0, B1, 3.0) == []
T = meet(A2, 3.0, B2, 4.0)
assert len(T) == 1 and abs(T[0][0] - 3) < 1e-9 and abs(T[0][1]) < 1e-9
T = T[0]


@figure("s12-ruc-no-triangle", size=(WIDE, 1.7), panels=2, alt="Two panels. In the first, a segment AB of 6 centimetres with a circle of radius 2 about A and a circle of radius 3 about B; the circles do not meet. In the second, a segment AB of 7 centimetres with circles of radii 3 and 4 that touch at one point T on AB.")
def no_triangle(a, b):
    a.segment(A1, B1, color="ink")
    a.circle(A1, 2.0, color="accent", width=0.6)
    a.circle(B1, 3.0, color="accent", width=0.6)
    a.points([A1, B1], ["A", "B"], pos=["below left", "below right"])
    a.caption = "2 cm, 3 cm and 6 cm"

    b.segment(A2, B2, color="ink")
    b.circle(A2, 3.0, color="accent", width=0.6)
    b.circle(B2, 4.0, color="accent", width=0.6)
    b.points([A2, B2], ["A", "B"], pos=["below left", "below right"])
    b.point(T, "T", pos="above right")
    b.caption = "3 cm, 4 cm and 7 cm"
