"""S7, back matter, fig:s7-mile-cut. Questions 8 and 9 of the milestone check, with lengths in centimetres.
(a) A parallelogram with base 8 and height 5: area 40. (b) A triangle with base 6 and height 5: area 15. (c) A
trapezoid with parallel sides 4 and 10 and height 6: area (4 + 10) x 6 / 2 = 42. (d) A triangle with base 4 whose
height 6 falls outside it, past the end of the base: area 12.

Method: the corners come from the given lengths; asserts check each area with the shoelace formula.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_mile import LIGHT, dim, kid, shoelace  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PAR = [(0, 0), (8, 0), (10.5, 5), (2.5, 5)]
TRI = [(0, 0), (6, 0), (4.5, 5)]
TRAP = [(0, 0), (10, 0), (7, 6), (3, 6)]
OBT = [(0, 0), (4, 0), (7, 6)]
assert shoelace(PAR) == 40 and shoelace(TRI) == 15 and shoelace(TRAP) == 42 and shoelace(OBT) == 12


@figure("s7-mile-cut", size=(FULL, 1.45), panels=4, ratios=(10.5, 8, 10, 7), share=True, alt="A parallelogram with base 8 cm and height 5 cm; a triangle with base 6 cm and height 5 cm; a trapezoid with parallel sides 4 cm and 10 cm and height 6 cm; a triangle with base 4 cm whose height of 6 cm is outside it.")
def mile_cut(a, b, c, d):
    for k in (a, b, c, d):
        kid(k)
    a.polygon(PAR, fill=LIGHT, width=0.9)
    a.segment((2.5, 5), (2.5, 0), color="ink", width=0.7, dash="dashed")
    a.right_angle((2.5, 0), (3.5, 0), (2.5, 1), s=4)
    dim(a, (0, 0), (8, 0), "8 cm", "below")
    dim(a, (2.5, 0), (2.5, 5), "5 cm", "right")
    a.caption = "a parallelogram"
    b.polygon(TRI, fill=LIGHT, width=0.9)
    b.segment((4.5, 5), (4.5, 0), color="ink", width=0.7, dash="dashed")
    b.right_angle((4.5, 0), (3.5, 0), (4.5, 1), s=4)
    dim(b, (0, 0), (6, 0), "6 cm", "below")
    b.segment((4.5, 5), (7.0, 5), color="muted", width=0.5, dash="dotted")
    b.segment((6.0, 0), (7.0, 0), color="muted", width=0.5, dash="dotted")
    b.path([(6.8, 0), (6.8, 5)], arrow="<->", color="ink", width=0.6)
    dim(b, (6.8, 0), (6.8, 5), "5 cm", "right")
    b.caption = "a triangle"
    c.polygon(TRAP, fill=LIGHT, width=0.9)
    c.segment((3, 6), (3, 0), color="ink", width=0.7, dash="dashed")
    c.right_angle((3, 0), (4, 0), (3, 1), s=4)
    dim(c, (0, 0), (10, 0), "10 cm", "below")
    dim(c, (3, 6), (7, 6), "4 cm", "above")
    dim(c, (3, 0), (3, 6), "6 cm", "right")
    c.caption = "a trapezoid"
    d.polygon(OBT, fill=LIGHT, width=0.9)
    d.segment((4, 0), (7, 0), color="ink", width=0.7, dash="dotted")
    d.segment((7, 6), (7, 0), color="ink", width=0.7, dash="dashed")
    d.right_angle((7, 0), (6, 0), (7, 1), s=4)
    dim(d, (0, 0), (4, 0), "4 cm", "below")
    dim(d, (7, 0), (7, 6), "6 cm", "right")
    d.caption = "a triangle"
