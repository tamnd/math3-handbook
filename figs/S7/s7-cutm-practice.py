"""S7, Chapter 7, fig:cutm-practice. Shapes for the exercises, two in each row. A: a parallelogram with base 9 cm,
slanted side 5 cm and height 4 cm (36 cm²). B: a triangle with base 10 cm and height 6 cm (30 cm²). C: an obtuse
triangle with base 5 cm and its height of 4 cm outside (10 cm²). D: a trapezoid with parallel sides 11 cm and 5 cm and
height 4 cm (32 cm²).

Method: A (0,0), (9,0), (12,4), (3,4); B (0,0), (10,0), (7,6); C (0,0), (5,0), (8,4); D (0,0), (11,0), (8,4), (3,4);
each shape is then moved to its place in the 2 by 2 layout. The asserts check the slanted side of A and the areas.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, area, dim, dist, height, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PA = [(0, 0), (9, 0), (12, 4), (3, 4)]
PB = [(0, 0), (10, 0), (7, 6)]
PC = [(0, 0), (5, 0), (8, 4)]
PD = [(0, 0), (11, 0), (8, 4), (3, 4)]
assert dist(PA[0], PA[3]) == 5
assert (area(PA), area(PB), area(PC), area(PD)) == (36, 30, 10, 32)
AT = {"A": (1.5, 9.0), "B": (17.0, 9.0), "C": (1.5, 0.0), "D": (17.0, 0.0)}


def sh(name, p):
    return (p[0] + AT[name][0], p[1] + AT[name][1])


@figure("s7-cutm-practice", size=(FULL, 2.5), alt="Four shapes with dashed heights. A: a parallelogram with base 9 cm, slanted side 5 cm and height 4 cm. B: a triangle with base 10 cm and height 6 cm. C: an obtuse triangle with base 5 cm; the base is drawn longer with dots and the height of 4 cm falls outside. D: a trapezoid with parallel sides 11 cm and 5 cm and height 4 cm.")
def cutm_practice(c):
    kid(c)
    for name, s in (("A", PA), ("B", PB), ("C", PC), ("D", PD)):
        c.polygon([sh(name, p) for p in s], fill=LIGHT, width=0.9)
        c.text(sh(name, (-1.5, 2.0)), name)
    dim(c, sh("A", (0, 0)), sh("A", (9, 0)), "9 cm", "below")
    dim(c, sh("A", (0, 0)), sh("A", (3, 4)), "5 cm", "above left")
    height(c, sh("A", (8, 4)), sh("A", (8, 0)), sh("A", (0, 0)), "4 cm", pos="left")
    dim(c, sh("B", (0, 0)), sh("B", (10, 0)), "10 cm", "below")
    height(c, sh("B", (7, 6)), sh("B", (7, 0)), sh("B", (0, 0)))
    c.text(sh("B", (6.85, 2.6)), "6 cm", pos="left")
    dim(c, sh("C", (0, 0)), sh("C", (5, 0)), "5 cm", "below")
    c.segment(sh("C", (5, 0)), sh("C", (8.6, 0)), width=0.6, dash="dotted")
    height(c, sh("C", (8, 4)), sh("C", (8, 0)), sh("C", (0, 0)), "4 cm", pos="right")
    dim(c, sh("D", (0, 0)), sh("D", (11, 0)), "11 cm", "below")
    dim(c, sh("D", (3, 4)), sh("D", (8, 4)), "5 cm", "above")
    height(c, sh("D", (5.5, 4)), sh("D", (5.5, 0)), sh("D", (11, 0)), "4 cm", pos="right")
