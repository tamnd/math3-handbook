"""S1, Chapter 5, fig:add-frame-bond. (a) 4 dark and 3 white counters in a ten frame: 4 + 3 = 7. (b) The same as a number bond.

Method: the ten frame is filled from the two parts (the kit checks the counters); the sum in the label is computed from the parts.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

A, B = 4, 3
CELL = 0.8


ALT = ("Left, (a): a ten frame with 4 dark counters and 1 white counter in the top row and 2 white counters in the "
       "bottom row, and under it 4 plus 3 equals 7. Right, (b): a number bond with 7 at the top, joined to 4 and 3 "
       "below.")


@figure("s1-add-frame-bond", alt=ALT)
def tikz(_canvas) -> str:
    o = ten_frame(0.0, 0.0, A, B, CELL)
    o += text(2.0, -0.55, f"${A} + {B} = {A + B}$", "\\Large")
    o += text(2.0, -1.45, "(a)", "\\large")
    o += bond(7.6, 1.45, str(A + B), str(A), str(B), r=0.5, dx=1.2, dy=1.5)
    o += text(7.6, -1.45, "(b)", "\\large")
    return scaled(o, SCALE)
