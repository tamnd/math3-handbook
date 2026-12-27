"""S1, Chapter 2, fig:ten-frames-all. The ten frames for 1 to 10.

Method: one frame for each number, filled top row first; the kit checks the counters.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402



SCALE = 1.05  # drawn at print size: see the width in the text


ALT = ("Ten ten frames in two rows, for the numbers from 1 to 10. In the frames of 1 to 5 the top row fills up "
       "from the left. In the frames of 6 to 10 the top row is full and the bottom row fills up.")


@figure("s1-ten-frames-all", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for n in range(1, 11):
        r, c = divmod(n - 1, 5)
        x, y = c * 2.6, -r * 1.9
        o += ten_frame(x, y, n, 0, cell=0.42)
        o += text(x + 1.05, y - 0.35, str(n), "\\Large")
    return scaled(o, SCALE)
