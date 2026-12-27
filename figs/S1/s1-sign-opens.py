"""S1, Chapter 3, fig:sign-opens. The sign opens toward the bigger number. The ends of the open side reach the top and the foot of the tower of 9; the point touches the tower of 2.

Method: towers of 9 and 2 cubes (checked by the kit); the two arms of the sign run from the top and the foot of the tall tower to one point beside the short tower.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

A, B = 9, 2
CUBE = 0.45


ALT = ("A tower of 9 cubes on the left and a tower of 2 cubes on the right. Between them stands a large sign: its "
       "open side is as high as the tower of 9, and its point touches the tower of 2. Under it stands 9 is greater "
       "than 2, written with the sign.")


@figure("s1-sign-opens", alt=ALT)
def tikz(_canvas) -> str:
    o = tower(0.0, 0.0, A, CUBE) + tower(4.4, 0.0, B, CUBE)
    top, foot = A * CUBE, 0.0
    tip = (4.1, B * CUBE / 2)
    o += (f"\\draw[accent,line width=3pt,line cap=round,line join=round] {pt(1.0, top - 0.1)} -- {pt(*tip)} -- "
          f"{pt(1.0, foot + 0.1)};\n")
    o += text(0.25, -0.4, str(A), "\\Large") + text(4.65, -0.4, str(B), "\\Large")
    o += text(2.45, -0.45, f"${A} > {B}$", "\\LARGE")
    return scaled(o, SCALE)
