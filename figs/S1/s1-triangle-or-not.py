"""S1, Chapter 10, fig:triangle-or-not. Six shapes, (a) to (f). Which of them are triangles?

Method: each shape is a list of points with a note on how it is drawn (closed, open or with a round side); the code marks a shape as a triangle when it is closed, has straight sides and has 3 corners, and the answers use that mark.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

SHAPES = {
    "a": ("closed", [(0, 1.6), (1.8, 1.6), (0.9, 0)]),
    "b": ("open", [(2.6, 0.25), (2.6 + 0.6, 1.6), (2.6 + 1.25, 0.15)]),
    "c": ("round", [(4.6, 0), (6.4, 0), (5.5, 1.6)]),
    "d": ("closed", [(7.0, 0), (9.0, 0.5), (7.3, 1.6)]),
    "e": ("closed", [(9.6, 0), (11.2, 0), (11.4, 1.5), (9.8, 1.3)]),
    "f": ("closed", [(11.9, 0), (13.1, 0), (11.9, 1.7)]),
}
TRIANGLES = [k for k, (how, p) in SHAPES.items() if how == "closed" and len(p) == 3]


ALT = ("Six shapes. (a) Three straight sides, with one corner pointing down. (b) Three straight lines that leave a "
       "gap at the bottom left. (c) Two straight sides and one round side. (d) Three straight sides, with one "
       "corner pointing to the right. (e) Four straight sides. (f) Three straight sides, one upright and one "
       "level.")


@figure("s1-triangle-or-not", alt=ALT)
def tikz(_canvas) -> str:
    assert TRIANGLES == ["a", "d", "f"]
    o = ""
    for k, (how, p) in SHAPES.items():
        if how == "closed":
            o += poly(p, "accent!25")
        elif how == "open":
            o += poly(p, "", closed=False)
            o += poly([p[2], (p[0][0] + 0.45, p[0][1] + 0.06)], "", closed=False)
        else:
            (x0, y0), (x1, y1), (x2, y2) = p
            o += (f"\\filldraw[fill=accent!25,draw=ink,line width=1.2pt,line join=round] {pt(x0, y0)} -- {pt(x1, y1)} "
                  f".. controls {pt(x1 + 0.2, y1 + 1.0)} and {pt(x2 + 0.7, y2 + 0.4)} .. {pt(x2, y2)} -- cycle;\n")
        xs = [q[0] for q in p]
        o += text((min(xs) + max(xs)) / 2, -0.5, f"({k})")
    return scaled(o, SCALE)
