"""S1, Chapter 10, fig:sides-corners. (a) A triangle with its sides and corners. (b) A rectangle. (c) A circle.

Method: the corners come from a list of points; the sides are the lines between them, and the code counts both.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

ALT = ("Three flat shapes. (a) A triangle with a dot at each of its 3 corners; an arrow points to the top one with "
       "the word corner, and the bottom line is darker, with the word side. (b) A rectangle with a dot at each of "
       "its 4 corners. (c) A circle, with no corners.")


@figure("s1-sides-corners", alt=ALT)
def tikz(_canvas) -> str:
    tri = [(0.2, 0.0), (3.2, 0.0), (1.4, 2.6)]
    rect = [(4.8, 0.0), (8.4, 0.0), (8.4, 2.2), (4.8, 2.2)]
    o = poly(tri, "accent!15") + corners(tri, 0.11)
    o += f"\\draw[accent,line width=2.4pt] {pt(*tri[0])} -- {pt(*tri[1])};\n"
    o += text(1.7, -0.35, "side", "\\large", sans=True)
    o += arrow(0.0, 2.2, 1.25, 2.55, "ink", "0.8pt")
    o += text(-0.05, 2.15, "corner", "\\large", anchor="north", sans=True)
    o += poly(rect, "accent!15") + corners(rect, 0.11)
    o += circle_shape(11.4, 1.1, 1.25)
    for k, (x, n) in enumerate([(1.6, 3), (6.6, 4), (11.4, 0)]):
        o += text(x, -1.05, f"({'abc'[k]})", "\\normalsize")
    check_count("corners of the triangle", len(tri), 3)
    check_count("corners of the rectangle", len(rect), 4)
    return scaled(o, SCALE)


def circle_shape(x, y, r):
    return f"\\filldraw[fill=accent!15,draw=ink,line width=1.2pt] {pt(x, y)} circle ({f(r)});\n"
