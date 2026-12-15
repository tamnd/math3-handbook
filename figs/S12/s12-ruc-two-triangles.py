"""S12, Chapter 3, fig:ruc-two-triangles. The arcs about A and B with the radii 5 cm and 4 cm cross twice: at C
above the line AB and at C' below it. The triangles ABC and ABC' have the same three sides; each is the mirror
image of the other in the line AB.

Method: C and C' are the two crossings of the circles (A, 5) and (B, 4). The code checks the four lengths and that
C' is the mirror image of C in the line AB, which here is the x axis.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import PALE, dist, draw_triangle, meet, trace  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = (0.0, 0.0), (6.0, 0.0)
C, C2 = meet(A, 5.0, B, 4.0)
assert abs(dist(A, C) - 5) < 1e-9 and abs(dist(A, C2) - 5) < 1e-9
assert abs(dist(B, C) - 4) < 1e-9 and abs(dist(B, C2) - 4) < 1e-9
assert abs(C[0] - C2[0]) < 1e-9 and abs(C[1] + C2[1]) < 1e-9


@figure("s12-ruc-two-triangles", size=(WIDE, 2.6), alt="The segment AB with an arc about A and an arc about B above it and below it. The arcs cross at C above AB and at C prime below AB. The triangle ABC is shaded, and the triangle ABC prime is shaded lighter.")
def two_triangles(a):
    draw_triangle(a, [A, B, C])
    draw_triangle(a, [A, B, C2], fill=PALE)
    for X in (C, C2):
        trace(a, A, 5.0, X, span=16)
        trace(a, B, 4.0, X, span=20)
    a.points([A, B], ["A", "B"], pos=["left", "right"])
    a.point(C, "C", pos="above")
    a.point(C2, "C'", pos="below")
