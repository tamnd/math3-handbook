"""S1, Chapter 1, fig:tally-marks. Tally marks for 1 to 10. The fifth mark crosses the first four.

Method: the strokes come from tally_strokes(n), which checks that there are n of them.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402



SCALE = 1.0  # drawn at print size: see the width in the text
GAP, H, PITCH = 0.2, 0.95, 2.55


ALT = ("Tally marks for the numbers from 1 to 10. For 1 to 4 there are 1 to 4 upright marks. For 5 a slanted mark "
       "goes across four upright marks. For 6 to 9 there are 1 to 4 more upright marks beside such a group, and "
       "for 10 there are two groups.")


@figure("s1-tally-marks", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for n in range(1, 11):
        r, c = divmod(n - 1, 5)
        x, y = c * PITCH, -r * 2.0
        w = tally_width(n, GAP)
        o += tally(x - w / 2, y, n, h=H, gap=GAP, width=2.0)
        o += text(x, y - 0.45, str(n), "\\Large")
    return scaled(o, SCALE)
