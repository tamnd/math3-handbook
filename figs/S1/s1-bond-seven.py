"""S1, Chapter 4, fig:bond-seven. (a) 7 counters: 5 dark and 2 white. (b) The number bond: the whole 7 at the top, the parts 5 and 2 below.

Method: the row is made from the two parts (counter_row checks each part), and the bond shows the same numbers; the parts are checked to make the whole.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

WHOLE, A, B = 7, 5, 2


ALT = ("Left, (a): a row of 5 dark counters and 2 white counters, with a bracket and the number 5 under the dark "
       "ones and a bracket and the number 2 under the white ones. Right, (b): a number bond with 7 at the top, "
       "joined to 5 and 2 below.")


@figure("s1-bond-seven", alt=ALT)
def tikz(_canvas) -> str:
    assert A + B == WHOLE
    ca, _ = counter_row(A, 0.4, 1.0, 0.72, 0.28, 1)
    cb, _ = counter_row(B, 0.4 + A * 0.72 + 0.35, 1.0, 0.72, 0.28, 2)
    o = ca + cb
    o += f"\\draw[ink,line width=1pt] (0.1,0.6) -- (0.1,0.45) -- {pt(0.4 + (A - 1) * 0.72 + 0.3, 0.45)} -- {pt(0.4 + (A - 1) * 0.72 + 0.3, 0.6)};\n"
    x2 = 0.4 + A * 0.72 + 0.35
    o += f"\\draw[ink,line width=1pt] {pt(x2 - 0.3, 0.6)} -- {pt(x2 - 0.3, 0.45)} -- {pt(x2 + (B - 1) * 0.72 + 0.3, 0.45)} -- {pt(x2 + (B - 1) * 0.72 + 0.3, 0.6)};\n"
    o += text(1.95, 0.0, str(A), "\\Large") + text(x2 + 0.36, 0.0, str(B), "\\Large")
    o += text(3.1, -0.75, "(a)", "\\large")
    o += bond(9.6, 1.6, str(WHOLE), str(A), str(B), r=0.5, dx=1.2, dy=1.5)
    o += text(9.6, -0.75, "(b)", "\\large")
    return scaled(o, SCALE)
