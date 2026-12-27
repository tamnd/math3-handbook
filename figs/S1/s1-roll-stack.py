"""S1, Chapter 10, fig:roll-stack. (a) A ball rolls. (b) Cubes stack. (c) Cylinders stack when they stand up, and roll when they lie down.

Method: the tower has 3 cubes, one on top of the next; the rolling things have a curved arrow under them; the code counts the cubes and the cylinders.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

ALT = ("(a) A ball with an arrow under it to the right. (b) Three cubes, one on top of the other. (c) Two "
       "cylinders, one standing on top of the other, and beside them a cylinder lying on its side with an arrow "
       "under it to the right.")


@figure("s1-roll-stack", alt=ALT)
def tikz(_canvas) -> str:
    o = solid_sphere(1.0, 0.8, 0.8, "accent!45")
    o += f"\\draw[accent,line width=1.3pt,-{{Stealth[length=5pt]}}] {pt(0.2, -0.25)} -- {pt(2.4, -0.25)};\n"
    cubes = 0
    for k in range(3):
        o += solid_cube(4.0, k * 0.95, 0.95)
        cubes += 1
    check_count("cubes", cubes, 3)
    cyl = 0
    for k in range(2):
        o += solid_cylinder(7.6, k * 1.2, 0.5, 1.2, "accent!35")
        cyl += 1
    # a cylinder on its side: the round face looks at us
    o += (f"\\filldraw[fill=accent!35,draw=ink,line width=1pt] {pt(9.6, 0.0)} -- {pt(11.7, 0.0)} arc (-90:90:0.18 and 0.5) "
          f"-- {pt(9.6, 1.0)} -- cycle;\n")
    o += f"\\filldraw[fill=accent!17,draw=ink,line width=1pt] {pt(9.6, 0.5)} ellipse (0.18 and 0.5);\n"
    cyl += 1
    check_count("cylinders", cyl, 3)
    o += f"\\draw[accent,line width=1.3pt,-{{Stealth[length=5pt]}}] {pt(9.6, -0.25)} -- {pt(11.9, -0.25)};\n"
    for k, x in enumerate([1.0, 4.7, 9.4]):
        o += text(x, -0.85, f"({'abc'[k]})")
    return scaled(o, SCALE)
