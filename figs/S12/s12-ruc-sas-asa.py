"""S12, Chapter 3, fig:ruc-sas-asa. Two more ways to fix a triangle: (a) two sides, 5 cm and 4 cm, and the angle of
50 degrees between them; (b) the side of 6 cm and the angles of 40 and 70 degrees at its ends.

Method: in (a) C is 4 cm from A on the ray at 50 degrees. In (b) C is the crossing of the ray from A at 40 degrees
and the ray from B at 180 - 70 = 110 degrees. The code checks the sides and angles, and that the third angle in (b)
is 70 degrees.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import angle_at, cross, dist, draw_triangle, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A1, B1 = (0.0, 0.0), (5.0, 0.0)
C1 = polar(A1, 4.0, 50)
assert abs(angle_at(A1, B1, C1) - 50) < 1e-9 and abs(dist(A1, C1) - 4) < 1e-9

A2, B2 = (0.0, 0.0), (6.0, 0.0)
C2 = cross(A2, 40, B2, 110)
assert abs(angle_at(A2, B2, C2) - 40) < 1e-9 and abs(angle_at(B2, C2, A2) - 70) < 1e-9
assert abs(angle_at(C2, A2, B2) - 70) < 1e-9


@figure("s12-ruc-sas-asa", size=(WIDE, 2.2), panels=2, alt="Two panels. In the first, a triangle with the sides 5 centimetres and 4 centimetres from A and the angle of 50 degrees between them. In the second, a triangle on a side AB of 6 centimetres with the angle of 40 degrees at A and the angle of 70 degrees at B; the two rays meet at C.")
def sas_asa(a, b):
    draw_triangle(a, [A1, B1, C1])
    a.segment(C1, polar(A1, 5.0, 50), color="muted", dash="dashed")
    a.angle(A1, B1, C1, label=r"50^\circ", r=12)
    a.points([A1, B1, C1], ["A", "B", "C"], pos=["below left", "below right", "left"])
    a.text((2.5, 0.0), "5 cm", pos="below")
    a.text(polar(A1, 2.0, 50), "4 cm", pos="above left")
    a.caption = "two sides and the angle between"

    draw_triangle(b, [A2, B2, C2])
    b.angle(A2, B2, C2, label=r"40^\circ", r=12)
    b.angle(B2, C2, A2, label=r"70^\circ", r=12)
    b.points([A2, B2, C2], ["A", "B", "C"], pos=["below left", "below right", "above"])
    b.text((3.0, 0.0), "6 cm", pos="below")
    b.caption = "a side and the two angles at its ends"
