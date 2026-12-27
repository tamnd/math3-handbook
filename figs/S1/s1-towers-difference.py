"""S1, Chapter 6, fig:towers-difference. Towers of 8 and 5 cubes. Above the dashed line, the tower of 8 has 3 more cubes: 8 - 5 = 3.

Method: tower n has n cubes (the kit checks it); the cubes above the shorter tower are drawn darker and counted; that count is the difference.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

TALL, SHORT = 8, 5
A = 0.6


ALT = ("A tower of 5 cubes and a tower of 8 cubes side by side. A dashed line runs at the top of the tower of 5. "
       "Above the line the tower of 8 has 3 more cubes, drawn darker, with a bracket and the number 3.")


@figure("s1-towers-difference", alt=ALT)
def tikz(_canvas) -> str:
    o = tower(0.0, 0.0, SHORT, A) + tower(2.0, 0.0, SHORT, A)
    extra = [block(2.0, (SHORT + k) * A, A, "accent!75") for k in range(TALL - SHORT)]
    check_count("cubes above the line", len(extra), TALL - SHORT)
    o += "".join(extra)
    o += f"\\draw[muted,line width=0.4pt,dash pattern=on 3pt off 2pt] {pt(-0.3, SHORT * A)} -- {pt(3.2, SHORT * A)};\n"
    o += text(0.3, -0.4, f"${SHORT}$", "\\Large") + text(2.3, -0.4, f"${TALL}$", "\\Large")
    o += f"\\draw[ink,line width=1pt] {pt(2.95, SHORT * A + 0.05)} -- {pt(3.1, SHORT * A + 0.05)} -- {pt(3.1, TALL * A - 0.05)} -- {pt(2.95, TALL * A - 0.05)};\n"
    o += text(3.3, (SHORT + TALL) / 2 * A, f"${TALL - SHORT}$", "\\Large", anchor="west")
    return scaled(o, SCALE)
