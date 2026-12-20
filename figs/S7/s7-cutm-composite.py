"""S7, Chapter 7, fig:cutm-composite. Shapes made of triangles, rectangles and trapezoids. (a) The end wall of a
shed: a rectangle 6 m by 3 m with a triangle on top, 2 m high, and a door 1 m by 2 m. Wall to paint:
18 + 6 - 2 = 22 m². (b) A field ABCD cut by the path AC, 10 m long, into two triangles with heights 4 m and 3 m:
20 + 15 = 35 m².

Method: the wall is the pentagon (0,0), (6,0), (6,3), (3,5), (0,3) and the door the rectangle (2.5,0) to (3.5,2). The
field is A(0,0), B(3,-4), C(10,0), D(7,3). The asserts check the areas with the shoelace formula.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, SHADE, area, dim, height, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

WALL = [(0, 0), (6, 0), (6, 3), (3, 5), (0, 3)]
DOOR = rect(2.5, 0, 1, 2)
assert area(WALL) == 6 * 3 + 6 * 2 / 2 == 24
assert area(WALL) - area(DOOR) == 22
A, B, C, D = (0, 0), (3, -4), (10, 0), (7, 3)
FIELD = [A, B, C, D]
assert area([A, B, C]) == 20 and area([A, C, D]) == 15 and area(FIELD) == 35


@figure("s7-cutm-composite", size=(FULL, 1.75), panels=2, ratios=(1, 1.45), alt="(a) The end wall of a shed: a rectangle 6 m wide and 3 m high with a triangle on top that is 2 m high. A white door 1 m wide and 2 m high is in the middle. (b) A field ABCD with four straight sides. A path AC, 10 m long, cuts it into two triangles. Dashed heights of 4 m from B and 3 m from D meet the path at right angles.")
def cutm_composite(a, b):
    kid(a)
    kid(b)
    a.polygon(WALL, fill=LIGHT, width=0.9)
    a.segment((0, 3), (6, 3), width=0.5, dash="dashed")
    a.polygon(DOOR, fill="white", width=0.9)
    height(a, (3, 5), (3, 3), (6, 3))
    a.text((2.95, 3.65), "2 m", pos="left", size="footnotesize")
    dim(a, (0, 0), (6, 0), "6 m", "below")
    dim(a, (0, 0), (0, 3), "3 m", "left")
    a.text((4.8, 1.0), "door", size="small")
    a.caption = "a wall"
    b.polygon([A, B, C], fill=SHADE, width=0.9)
    b.polygon([A, C, D], fill=LIGHT, width=0.9)
    height(b, B, (3, 0), C, "4 m", pos="right")
    height(b, D, (7, 0), A, "3 m", pos="left")
    b.text((5.1, -0.1), "10 m", pos="below", size="small")
    for p, n, pos in ((A, "A", "left"), (B, "B", "below"), (C, "C", "right"), (D, "D", "above")):
        b.label(p, n, pos=pos)
    b.caption = "a field"
