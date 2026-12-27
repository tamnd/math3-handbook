"""S1, Chapter 2, fig:practice-ten-frames. Ten frames to read: (a) 3, (b) 9, (c) 5, (d) 0, (e) 8.

Method: each frame fills its places top row first from its number; the kit checks the counters.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402



SCALE = 1.34  # drawn at print size: see the width in the text


ALT = ("Five ten frames. (a) 3 counters in the top row. (b) A full top row and 4 counters in the bottom row. (c) A "
       "full top row and an empty bottom row. (d) No counters. (e) A full top row and 3 counters in the bottom "
       "row.")


@figure("s1-practice-ten-frames", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, (lab, n) in enumerate((("(a)", 3), ("(b)", 9), ("(c)", 5), ("(d)", 0), ("(e)", 8))):
        r, c = divmod(k, 3)
        x, y = c * 3.2, -r * 1.6
        o += text(x - 0.1, y + 0.55, lab, anchor="east") + ten_frame(x, y, n, 0, cell=0.5)
    return scaled(o, SCALE)
