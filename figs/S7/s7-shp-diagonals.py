"""S7, Chapter 3, fig:shp-diagonals. The diagonals of five shapes (Section 5), dashed, with marks where they cross.
Square: the diagonals are equal, cut each other in half (one tick on each half) and meet at a right angle. Rectangle:
equal and cut in half, one tick on each half. Rhombus: cut in half (one and two ticks) and meet at a right angle.
Parallelogram: cut in half (one and two ticks). Kite: the long diagonal cuts the short one in half and meets it at a
right angle.

Method: the crossing point is found from the corners; asserts check each mark (equal halves, right angles).
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, LINE, frame, kid, shift, ticks  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SHAPES = {
    "square": [(0.3, 0.15), (1.7, 0.15), (1.7, 1.55), (0.3, 1.55)],
    "rectangle": [(0.05, 0.3), (2.15, 0.3), (2.15, 1.45), (0.05, 1.45)],
    "rhombus": [(1.1, 0.0), (2.05, 0.85), (1.1, 1.7), (0.15, 0.85)],
    "parallelogram": [(0.0, 0.3), (1.6, 0.3), (2.2, 1.4), (0.6, 1.4)],
    "kite": [(1.1, 0.0), (1.85, 1.15), (1.1, 1.65), (0.35, 1.15)],
}


def cross(pts):
    """The point where the diagonals from corner 0 to 2 and from corner 1 to 3 meet."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = pts[0], pts[2], pts[1], pts[3]
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


def halves(pts):
    m = cross(pts)
    return [math.dist(pts[i], m) for i in range(4)]


def square_at(pts):
    m = cross(pts)
    u, v = (pts[0][0] - m[0], pts[0][1] - m[1]), (pts[1][0] - m[0], pts[1][1] - m[1])
    return abs(u[0] * v[0] + u[1] * v[1]) < 1e-9


# the tick counts on the halves from the crossing to corners 0, 1, 2, 3 (0 for none), and the right angle mark
MARKS = {"square": ([1, 1, 1, 1], True), "rectangle": ([1, 1, 1, 1], False), "rhombus": ([1, 2, 1, 2], True),
         "parallelogram": ([1, 2, 1, 2], False), "kite": ([0, 1, 0, 1], True)}
for name, pts in SHAPES.items():
    h = halves(pts)
    n, right = MARKS[name]
    for i in range(4):
        for j in range(4):
            if n[i] and n[i] == n[j]:
                assert abs(h[i] - h[j]) < 1e-9, (name, i, j)
    assert square_at(pts) == right, name


@figure("s7-shp-diagonals", size=(FULL, 1.2), panels=5, share=True, alt="Five shapes with their two diagonals dashed: a square, a rectangle, a rhombus, a parallelogram and a kite. Ticks show which halves of the diagonals are equal, and a square mark shows where the diagonals meet at a right angle: in the square, the rhombus and the kite.")
def shp_diagonals(*ks):
    for k, (name, pts) in zip(ks, SHAPES.items()):
        kid(k, "normalsize")
        frame(k, -0.05, -0.05, 2.25, 1.75)
        k.polygon(pts, fill=LIGHT, color="ink", width=LINE)
        k.segment(pts[0], pts[2], color="accent", width=0.8, dash="dashed")
        k.segment(pts[1], pts[3], color="accent", width=0.8, dash="dashed")
        m = cross(pts)
        n, right = MARKS[name]
        for i in range(4):
            if n[i]:
                ticks(k, m, pts[i], n=n[i], s=0.08)
        if right:
            k.right_angle(m, pts[0], pts[1], s=4.5)
        k.caption = name
