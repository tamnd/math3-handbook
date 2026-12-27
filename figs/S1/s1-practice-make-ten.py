"""S1, Chapter 4, fig:practice-make-ten. Five ten frames: (a) 7, (b) 2, (c) 5, (d) 9, (e) 4. How many more make ten?

Method: each frame is filled from its number, and the kit checks the counters.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

NUMS = [7, 2, 5, 9, 4]
CELL = 0.48


ALT = ("Five ten frames. (a) A full top row and 2 counters in the bottom row. (b) 2 counters in the top row. (c) A "
       "full top row and an empty bottom row. (d) A full top row and 4 counters in the bottom row. (e) 4 counters "
       "in the top row.")


@figure("s1-practice-make-ten", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, n in enumerate(NUMS):
        x = k * 2.75
        o += ten_frame(x, 0.0, n, 0, CELL)
        o += text(x + 1.2, -0.4, f"({'abcde'[k]})", "\\large")
    return scaled(o, SCALE)
