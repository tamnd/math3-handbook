"""S1, Chapter 2, fig:ten-frame-seven. 7 in a ten frame. The top row is full (5), the bottom row has 2. 3 places are empty.

Method: the kit fills the frame top row first and checks the counters.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402



SCALE = 1.53  # drawn at print size: see the width in the text


ALT = ("A ten frame with two rows of five cells. The top row is full, with the number 5 beside it. The bottom row "
       "has 2 counters and 3 empty cells, with the number 2 beside it. Under the frame stands the number 7.")


@figure("s1-ten-frame-seven", alt=ALT)
def tikz(_canvas) -> str:
    o = ten_frame(0, 0, 7, 0, cell=0.9)
    o += text(4.85, 1.35, "5", "\\Large", anchor="west")
    o += text(4.85, 0.45, "2", "\\Large", anchor="west")
    o += text(2.25, -0.45, "7", "\\Huge", anchor="north")
    return scaled(o, SCALE)
