"""S1, Chapter 10, fig:triangles-circles. (a) Four triangles: they look different, but each has 3 sides and 3 corners. (b) Three circles of different sizes.

Method: each triangle is a list of 3 points, so it has 3 sides and 3 corners; the circles differ only in their radius.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

TRIS = [[(0, 0), (2.0, 0), (1.0, 1.8)],
        [(2.6, 1.8), (4.6, 1.8), (3.6, 0.0)],
        [(5.2, 0), (5.2, 1.8), (6.6, 0)],
        [(6.9, 0.3), (8.6, 0.0), (7.4, 1.5)]]


ALT = ("Left, (a): four triangles with a dot at each corner. One stands on a side, one points down, one has a "
       "square corner and one is tilted. Right, (b): a small, a middle and a large circle.")


@figure("s1-triangles-circles", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for t in TRIS:
        check_count("corners", len(t), 3)
        o += poly(t, "accent!25") + corners(t, 0.08)
    o += text(4.3, -0.6, "(a)")
    for k, r in enumerate([0.35, 0.65, 0.95]):
        x = 9.5 + [0, 1.15, 2.85][k]
        o += f"\\filldraw[fill=accent!25,draw=ink,line width=1.2pt] {pt(x, 0.9)} circle ({f(r)});\n"
    o += text(11.0, -0.6, "(b)")
    return scaled(o, SCALE)
