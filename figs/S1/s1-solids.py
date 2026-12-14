"""S1, Chapter 10, fig:solids. Four solid shapes: a cube, a sphere, a cylinder and a cone.

Method: each solid is drawn by its kit function at a computed place along a row; the names sit under the solids.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

def tikz() -> str:
    o = solid_cube(0, 0, 2.0)
    o += solid_sphere(4.4, 1.15, 1.15, "accent!40")
    o += solid_cylinder(7.6, 0, 0.95, 2.1, "accent!35")
    o += solid_cone(10.9, 0, 1.0, 2.5, "accent!30")
    for x, s in [(1.0, "cube"), (4.4, "sphere"), (7.6, "cylinder"), (10.9, "cone")]:
        o += text(x, -0.65, s, "\\large", sans=True)
    return scaled(o, SCALE)
