"""S7, Chapter 7, fig:cutm-tri-double. Two copies of a triangle make a parallelogram. (a) The triangle ABC, base
5 cm, height 3 cm. (b) A copy, turned a half turn about M, the middle of BC, fits on the side BC. The two triangles
make a parallelogram with base 5 cm and height 3 cm, area 15 cm², so the triangle is 7.5 cm².

Method: A(0,0), B(5,0), C(2,3); the copy is half_turn() of the triangle about M = (3.5, 1.5). The asserts check that
the four corners form a parallelogram (opposite sides equal and parallel) and the areas.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, SHADE, area, dim, half_turn, height, kid, midpoint  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B, C = (0, 0), (5, 0), (2, 3)
T = [A, B, C]
M = midpoint(B, C)
COPY = half_turn(T, M)
A2 = COPY[0]
assert COPY[1] == C and COPY[2] == B and A2 == (7, 3)
PAR = [A, B, A2, C]
assert (B[0] - A[0], B[1] - A[1]) == (A2[0] - C[0], A2[1] - C[1])
assert area(PAR) == 5 * 3 == 2 * area(T)


@figure("s7-cutm-tri-double", size=(FULL, 1.5), panels=2, ratios=(1, 1.4), share=True, alt="(a) A triangle ABC with a base of 5 cm and a dashed height of 3 cm. (b) The same triangle and a darker copy of it. The copy is turned a half turn about M, the middle of the side BC, and it fits on that side. Together they make a parallelogram with a base of 5 cm and a height of 3 cm.")
def cutm_tri_double(a, b):
    for k in (a, b):
        kid(k)
        k.polygon(T, fill=LIGHT, width=0.9)
        k.label(A, "A", pos="below left")
        k.label(B, "B", pos="below right")
        k.label(C, "C", pos="above left")
        dim(k, A, B, "5 cm", "below")
    height(a, C, (2, 0), B, "3 cm", pos="right")
    a.caption = "a triangle"
    b.polygon(COPY, fill=SHADE, width=0.9)
    b.point(M, "M", pos="below left")
    b.path([(4.3, 2.5), (4.9, 2.35), (5.2, 1.9)], width=0.6, arrow="->", smooth=True)
    b.caption = "two triangles"
