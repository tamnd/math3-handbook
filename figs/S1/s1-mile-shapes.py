"""S1, milestone check, fig:s1-mile-shapes. Four flat shapes to name: (a) a triangle with its point down, (b) a square, (c) a circle, (d) a long rectangle.

Method: the corners come from lists of points (the square from regular() with 4 corners turned 45 degrees); the code counts the corners of each shape.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width


ALT = ("Four flat shapes in a row. (a) Three straight sides, with a corner pointing down. (b) Four straight sides, "
       "all of the same length, and four square corners. (c) One round line with no corners. (d) Four straight "
       "sides and four square corners, much longer than it is high.")


@figure("s1-mile-shapes", alt=ALT)
def tikz(_canvas) -> str:
    tri = [(0.0, 2.2), (2.6, 2.2), (1.7, 0.0)]
    sq = regular(4.6, 1.1, 1.1 * 2 ** 0.5, 4, 45)
    rect = [(9.2, 0.55), (13.2, 0.55), (13.2, 1.65), (9.2, 1.65)]
    o = poly(tri, "accent!15") + poly(sq, "accent!15")
    o += f"\\filldraw[fill=accent!15,draw=ink,line width=1.2pt] {pt(7.6, 1.1)} circle (1.1);\n"
    o += poly(rect, "accent!15")
    check_count("corners of the triangle", len(tri), 3)
    check_count("corners of the square", len(sq), 4)
    check_count("corners of the rectangle", len(rect), 4)
    for k, x in enumerate([1.3, 4.6, 7.6, 11.2]):
        o += text(x, -0.55, f"({'abcd'[k]})")
    return scaled(o, SCALE)
