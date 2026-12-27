"""S1, Chapter 10, fig:shape-robot. A robot made of flat shapes.

Method: the robot is a list of parts, each with its shape; the code counts the parts of each shape and checks the counts that the exercise uses: 1 triangle, 1 square, 6 other rectangles and 5 circles.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

PARTS = [
    ("triangle", [(2.6, 5.9), (3.4, 5.9), (3.0, 6.6)]),
    ("square", [(2.1, 4.1), (3.9, 4.1), (3.9, 5.9), (2.1, 5.9)]),
    ("circle", (2.6, 5.15, 0.25)),
    ("circle", (3.4, 5.15, 0.25)),
    ("rectangle", [(2.6, 4.35), (3.4, 4.35), (3.4, 4.6), (2.6, 4.6)]),
    ("rectangle", [(1.6, 1.6), (4.4, 1.6), (4.4, 4.0), (1.6, 4.0)]),
    ("circle", (3.0, 3.35, 0.2)),
    ("circle", (3.0, 2.8, 0.2)),
    ("circle", (3.0, 2.25, 0.2)),
    ("rectangle", [(0.9, 2.2), (1.5, 2.2), (1.5, 3.9), (0.9, 3.9)]),
    ("rectangle", [(4.5, 2.2), (5.1, 2.2), (5.1, 3.9), (4.5, 3.9)]),
    ("rectangle", [(2.0, 0.0), (2.7, 0.0), (2.7, 1.5), (2.0, 1.5)]),
    ("rectangle", [(3.3, 0.0), (4.0, 0.0), (4.0, 1.5), (3.3, 1.5)]),
]
FILL = {"triangle": "accent!55", "square": "accent!20", "rectangle": "accent!35", "circle": "white"}


ALT = ("A robot made of flat shapes. A triangle is its hat and a square its head, with two circles for the eyes "
       "and a rectangle for the mouth. The body is a rectangle with three circles for buttons, and four more "
       "rectangles make the arms and the legs.")


@figure("s1-shape-robot", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for kind, p in PARTS:
        if kind == "circle":
            x, y, r = p
            o += f"\\filldraw[fill={FILL[kind]},draw=ink,line width=1.1pt] {pt(x, y)} circle ({f(r)});\n"
        else:
            o += poly(p, FILL[kind], "1.1pt")
    kinds = [k for k, _ in PARTS]
    check_count("triangles", kinds.count("triangle"), 1)
    check_count("squares", kinds.count("square"), 1)
    check_count("other rectangles", kinds.count("rectangle"), 6)
    check_count("circles", kinds.count("circle"), 5)
    return scaled(o, SCALE)
