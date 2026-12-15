"""S12, Chapter 3, fig:ruc-sss-steps. A triangle with the sides 6 cm, 5 cm and 4 cm in three steps: (a) draw AB of
6 cm; (b) draw an arc about A with the radius 5 cm; (c) draw an arc about B with the radius 4 cm, and join the
crossing C to A and to B.

Method: C is the upper crossing of the circle (A, 5) and the circle (B, 4). The code checks AC = 5 and BC = 4.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import dist, draw_triangle, meet, trace  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = (0.0, 0.0), (6.0, 0.0)
C = meet(A, 5.0, B, 4.0)[0]
assert abs(dist(A, C) - 5) < 1e-9 and abs(dist(B, C) - 4) < 1e-9 and C[1] > 0


@figure("s12-ruc-sss-steps", size=(WIDE, 2.2), panels=3, alt="Three steps. First a segment AB of 6 centimetres. Then an arc about A with the radius 5 centimetres. Then an arc about B with the radius 4 centimetres; the two arcs cross at C, and the triangle ABC is drawn.")
def sss_steps(a, b, c):
    for cv in (a, b, c):
        cv.segment(A, B, color="ink")
        cv.points([A, B], ["A", "B"], pos=["below left", "below right"])
    a.text((3.0, 0.0), "6 cm", pos="below")
    a.point(C, color="white")
    a.caption = "draw AB"

    trace(b, A, 5.0, C, span=30)
    b.segment(A, C, color="muted", dash="dashed")
    b.text(((A[0] + C[0]) / 2, (A[1] + C[1]) / 2), "5 cm", pos="above left")
    b.caption = "arc about A"

    draw_triangle(c, [A, B, C])
    trace(c, A, 5.0, C, span=30)
    trace(c, B, 4.0, C, span=36)
    c.point(C, "C", pos="above")
    c.text(((B[0] + C[0]) / 2, (B[1] + C[1]) / 2), "4 cm", pos="right")
    c.caption = "arc about B, join C"
