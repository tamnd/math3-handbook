"""S7, Chapter 3, fig:shp-by-angles. The three kinds of triangle by angles in Section 3: (a) a right triangle with a
right angle (the square mark) at its lower left corner; (b) an acute triangle with all three angles less than a right
angle (65, 55 and 60 degrees); (c) an obtuse triangle with one angle of 125 degrees.

Method: the corners come from the base and the two base angles; asserts check the angle sums and the kind of each
triangle.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, LINE, corner, corner_arc, frame, kid, polar, square_mark  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def apex(a, b, da, db):
    """The third corner of the triangle on the base ab (left to right) with the angles da at a and db at b."""
    ta, tb = math.tan(math.radians(da)), math.tan(math.radians(db))
    x = (b[0] - a[0]) * tb / (ta + tb)
    return (a[0] + x, a[1] + x * ta)


RIGHT = [(0.3, 0.15), (2.2, 0.15), (0.3, 1.55)]
ACUTE = [(0.1, 0.15), (2.1, 0.15), apex((0.1, 0.15), (2.1, 0.15), 65, 55)]
OBT = [(0.0, 0.15), (1.1, 0.15), polar((1.1, 0.15), 1.0, 55)]
OBT = [OBT[0], OBT[1], OBT[2]]
assert abs(corner(RIGHT, 0) - 90) < 1e-9
assert all(corner(ACUTE, i) < 90 for i in range(3))
assert abs(corner(OBT, 1) - 125) < 1e-9 and corner(OBT, 0) < 90 and corner(OBT, 2) < 90
for t in (RIGHT, ACUTE, OBT):
    assert abs(sum(corner(t, i) for i in range(3)) - 180) < 1e-9


@figure("s7-shp-by-angles", size=(FULL, 1.3), panels=3, share=True, alt="Three triangles. A right triangle with a square mark in one corner. An acute triangle with a small arc in each of its three corners. An obtuse triangle with a wide arc in the corner that opens more than a square corner.")
def shp_by_angles(a, b, c):
    for k in (a, b, c):
        kid(k, "normalsize")
        frame(k, -0.05, 0.0, 2.3, 1.75)
    a.polygon(RIGHT, fill=LIGHT, color="ink", width=LINE)
    square_mark(a, RIGHT, 0, s=0.2)
    a.caption = "right"
    b.polygon(ACUTE, fill=LIGHT, color="ink", width=LINE)
    for i in range(3):
        corner_arc(b, ACUTE, i, r=0.25)
    b.caption = "acute"
    c.polygon(OBT, fill=LIGHT, color="ink", width=LINE)
    corner_arc(c, OBT, 1, r=0.25)
    c.caption = "obtuse"
