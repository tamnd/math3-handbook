"""S7, Chapter 7, fig:cutm-trap-split. Two more ways to the area of the trapezoid of fig:cutm-trap-double. (a) The
diagonal DB cuts it into two triangles with the same height 4 cm: 7 x 4 / 2 + 3 x 4 / 2 = 14 + 6 = 20 cm². (b) Cut it
halfway up and turn the top piece a half turn about the middle of BC: the pieces make a parallelogram with base
7 + 3 = 10 cm and height 2 cm, area 20 cm².

Method: A(0,0), B(7,0), C(5,4), D(2,4). In (b) the cut is at y = 2, from (1,2) to (6,2), and the top piece turns about
(6,2). The asserts check the areas and the corners of the new parallelogram.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, PALE, SHADE, area, dim, half_turn, kid, mid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B, C, D = (0, 0), (7, 0), (5, 4), (2, 4)
T = [A, B, C, D]
T1, T2 = [A, B, D], [B, C, D]
assert area(T1) == 14 and area(T2) == 6 and area(T) == 20
LOW = [(0, 0), (7, 0), (6, 2), (1, 2)]
TOP = [(1, 2), (6, 2), (5, 4), (2, 4)]
NEW = half_turn(TOP, (6, 2))
assert NEW == [(11, 2), (6, 2), (7, 0), (10, 0)]
assert area(LOW) + area(NEW) == area([(0, 0), (10, 0), (11, 2), (1, 2)]) == 10 * 2 == 20


@figure("s7-cutm-trap-split", size=(FULL, 1.55), panels=2, ratios=(1, 1.5), share=True, alt="(a) The trapezoid cut by the diagonal DB into two triangles, one light and one dark. The light triangle has a base of 7 cm and the dark one has a base of 3 cm, at the top. (b) The trapezoid cut halfway up. The top piece is dashed in its old place, and it is turned and put at the right end of the bottom piece. Together they make a parallelogram 10 cm long and 2 cm high.")
def cutm_trap_split(a, b):
    kid(a)
    kid(b)
    a.polygon(T1, fill=LIGHT, width=0.9)
    a.polygon(T2, fill=SHADE, width=0.9)
    for p, n, pos in ((A, "A", "below left"), (B, "B", "below right"), (C, "C", "above right"), (D, "D", "above left")):
        a.label(p, n, pos=pos)
    dim(a, A, B, "7 cm", "below")
    dim(a, D, C, "3 cm", "above")
    a.caption = "two triangles"
    b.polygon(LOW, fill=LIGHT, width=0.9)
    b.polygon(TOP, fill=PALE, width=0.6, dash="dashed")
    b.polygon(NEW, fill=SHADE, width=0.9)
    b.path([(4.2, 3.3), (7.6, 3.4), (8.9, 1.4)], width=0.6, arrow="->", smooth=True)
    b.point((6, 2), r=1.4)
    dim(b, (0, 0), (10, 0), "10 cm", "below")
    b.segment((-0.6, 0), (-0.6, 2), width=0.5, arrow="<->")
    b.text((-0.6, 1), "2 cm", pos="left")
    b.caption = "cut halfway up and turn"
