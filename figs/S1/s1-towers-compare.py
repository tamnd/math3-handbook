"""S1, Chapter 3, fig:towers-compare. Towers of 6 and 8 cubes, side by side. The cubes match up to 6; the tower of 8 has 2 more.

Method: tower n has n cubes (the kit checks it); the cubes above the shorter tower are drawn in a darker tint and counted.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

A, B = 6, 8
CUBE = 0.6


ALT = ("A tower of 6 cubes and a tower of 8 cubes side by side. A dashed line runs at the top of the tower of 6. "
       "Above the line the tower of 8 has 2 more cubes, drawn darker.")


@figure("s1-towers-compare", alt=ALT)
def tikz(_canvas) -> str:
    o = tower(0.0, 0.0, A, CUBE) + tower(1.6, 0.0, A, CUBE)
    extra = [block(1.6, k * CUBE, CUBE, "accent!75") for k in range(A, B)]
    check_count("cubes above", len(extra), B - A)
    o += "".join(extra)
    o += f"\\draw[muted,line width=0.6pt,dash pattern=on 3pt off 2pt] {pt(-0.3, A * CUBE)} -- {pt(2.7, A * CUBE)};\n"
    o += text(0.3, -0.4, str(A), "\\Large") + text(1.9, -0.4, str(B), "\\Large")
    return scaled(o, SCALE)
