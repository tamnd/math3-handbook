"""S1, Chapter 2, fig:ten-frame-flash. Three ten-frame cards, for 4, 8 and 6.

Method: one frame for each card, filled top row first; the kit checks the counters.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402



SCALE = 1.2  # drawn at print size: see the width in the text


ALT = ("Three cards, each with a ten frame. The first has 4 counters in the top row, the second a full top row and "
       "3 counters below, the third a full top row and 1 counter below.")


@figure("s1-ten-frame-flash", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, n in enumerate((4, 8, 6)):
        x = k * 3.6
        o += f"\\fill[white,draw=ink,{LINE},rounded corners=6pt] {pt(x - 0.3, -0.3)} rectangle {pt(x + 3.0, 1.7)};\n"
        o += ten_frame(x, 0, n, 0, cell=0.54)
    return scaled(o, SCALE)
