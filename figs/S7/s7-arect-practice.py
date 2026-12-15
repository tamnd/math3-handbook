"""S7, Chapter 6, fig:arect-practice. Shapes for the exercises (lengths in centimetres, all corners square).
A: a T, top bar 8 by 2 and stem 2 wide, 6 high in all: 16 + 8 = 24 cm². B: a frame, 9 by 6 with a hole 3 by 2:
54 - 6 = 48 cm². C: a staircase of three steps 2 by 2, 6 wide and 6 high: 12 + 8 + 4 = 24 cm², and its perimeter
is also 24 cm.

Method: the corners come from the lengths; the asserts check each area by the shoelace and the perimeter of C.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, area, dim, kid, perimeter, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

T = [(3, 0), (5, 0), (5, 4), (8, 4), (8, 6), (0, 6), (0, 4), (3, 4)]
OUT, HOLE = rect(0, 0, 9, 6), rect(2, 2, 3, 2)
STAIR = [(0, 0), (6, 0), (6, 2), (4, 2), (4, 4), (2, 4), (2, 6), (0, 6)]
assert area(T) == 24
assert area(OUT) - area(HOLE) == 48
assert area(STAIR) == 24 and perimeter(STAIR) == 24


@figure("s7-arect-practice", size=(FULL, 1.8), panels=3, ratios=(8, 9, 6), share=True, alt="Three shapes with square corners. A is a T: a top bar 8 cm long and 2 cm high on a stem 2 cm wide; the T is 6 cm high. B is a rectangle 9 cm by 6 cm with a hole 3 cm by 2 cm in it. C is a staircase 6 cm wide and 6 cm high with three equal steps, each 2 cm across and 2 cm high.")
def arect_practice(a, b, c):
    for k in (a, b, c):
        kid(k)
    a.polygon(T, fill=LIGHT, width=0.9)
    dim(a, (0, 6), (8, 6), "8 cm", "above")
    dim(a, (8, 4), (8, 6), "2 cm", "right")
    dim(a, (3, 0), (5, 0), "2 cm", "below")
    a.path([(-0.6, 0), (-0.6, 6)], arrow="<->", width=0.5)
    a.segment((-0.8, 0), (3, 0), color="muted", width=0.4, dash="dotted")
    dim(a, (-0.6, 0), (-0.6, 6), "6 cm", "left")
    a.caption = "A"
    b.polygon(OUT, fill=LIGHT, width=0.9)
    b.polygon(HOLE, fill="white", width=0.9)
    dim(b, (0, 0), (9, 0), "9 cm", "below")
    dim(b, (0, 0), (0, 6), "6 cm", "left")
    dim(b, (2, 4), (5, 4), "3 cm", "above")
    dim(b, (5, 2), (5, 4), "2 cm", "right")
    b.caption = "B"
    c.polygon(STAIR, fill=LIGHT, width=0.9)
    dim(c, (0, 0), (6, 0), "6 cm", "below")
    dim(c, (0, 0), (0, 6), "6 cm", "left")
    dim(c, (6, 0), (6, 2), "2 cm", "right")
    dim(c, (0, 6), (2, 6), "2 cm", "above")
    c.caption = "C"
