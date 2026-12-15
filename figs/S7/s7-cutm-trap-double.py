"""S7, Chapter 7, fig:cutm-trap-double. Two copies of a trapezoid make a parallelogram. (a) The trapezoid ABCD with
parallel sides 7 cm and 3 cm and height 4 cm. (b) A copy, turned a half turn about M, the middle of BC, fits on BC.
Together they make a parallelogram with base 7 + 3 = 10 cm and height 4 cm, area 40 cm², so the trapezoid is 20 cm².

Method: A(0,0), B(7,0), C(5,4), D(2,4), M = (6,2); the copy is half_turn() of the trapezoid about M. The asserts check
that the union is the parallelogram (0,0), (10,0), (12,4), (2,4) and the areas.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, SHADE, area, dim, half_turn, height, kid, midpoint  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B, C, D = (0, 0), (7, 0), (5, 4), (2, 4)
T = [A, B, C, D]
M = midpoint(B, C)
COPY = half_turn(T, M)
assert COPY == [(12, 4), (5, 4), (7, 0), (10, 0)]
PAR = [(0, 0), (10, 0), (12, 4), (2, 4)]
assert area(T) == (7 + 3) * 4 / 2 == 20
assert area(PAR) == 10 * 4 == area(T) + area(COPY)


@figure("s7-cutm-trap-double", size=(FULL, 1.55), panels=2, ratios=(1, 1.6), share=True, alt="(a) A trapezoid ABCD with parallel sides of 7 cm at the bottom and 3 cm at the top, and a dashed height of 4 cm. (b) The trapezoid and a darker copy, turned a half turn about M, the middle of BC. Together they make a parallelogram. Its bottom is 7 cm and 3 cm, and its top is 3 cm and 7 cm.")
def cutm_trap_double(a, b):
    for k in (a, b):
        kid(k)
        k.polygon(T, fill=LIGHT, width=0.9)
        for p, n, pos in ((A, "A", "below left"), (B, "B", "below"), (C, "C", "above"), (D, "D", "above left")):
            k.label(p, n, pos=pos)
        dim(k, A, B, "7 cm", "below")
        dim(k, D, C, "3 cm", "above")
    height(a, D, (2, 0), B, "4 cm", pos="right")
    a.caption = "a trapezoid"
    b.polygon(COPY, fill=SHADE, width=0.9)
    dim(b, (7, 0), (10, 0), "3 cm", "below")
    dim(b, (5, 4), (12, 4), "7 cm", "above")
    b.point(M, "M", pos="left")
    b.caption = "two trapezoids"
