"""S1, Chapter 10, fig:face-prints. Press a face of a solid in paint, and it prints a flat shape: (a) a cube prints a square, (b) a cylinder prints a circle, (c) a cone prints a circle.

Method: each print is the flat face at the bottom of the solid above it: the square has the side of the cube, and the circles have the radius of the round faces.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

ALT = ("Three solid shapes, and under each one the print of its flat bottom face. (a) A cube prints a square. (b) "
       "A cylinder prints a circle. (c) A cone prints a circle.")


@figure("s1-face-prints", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    A, R1, R2 = 1.5, 0.8, 0.85
    o += solid_cube(0.6, 2.6, A)
    o += poly([(0.6, 0), (0.6 + A, 0), (0.6 + A, A), (0.6, A)], "accent!55")
    o += solid_cylinder(5.6, 2.8, R1, 1.6, "accent!35")
    o += f"\\filldraw[fill=accent!55,draw=ink,line width=1.2pt] {pt(5.6, 0.75)} circle ({f(R1)});\n"
    o += solid_cone(9.8, 2.8, R2, 2.0, "accent!30")
    o += f"\\filldraw[fill=accent!55,draw=ink,line width=1.2pt] {pt(9.8, 0.75)} circle ({f(R2)});\n"
    for k, x in enumerate([0.6 + A / 2 + 0.2, 5.6, 9.8]):
        o += arrow(x + 1.35, 2.9, x + 1.35, 1.3, "accent", "1.2pt")
        o += text(x, -0.55, f"({'abc'[k]})")
    return scaled(o, SCALE)
