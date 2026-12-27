"""S1, Chapter 5, fig:practice-add-frames. Five ten frames, (a) to (e), each with dark and white counters: 3 and 2, 6 and 3, 4 and 4, 2 and 7, 5 and 5.

Method: each frame is filled from its two parts (the kit checks the counters).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

PAIRS = [(3, 2), (6, 3), (4, 4), (2, 7), (5, 5)]
CELL = 0.48
PITCH = 2.7


ALT = ("Five ten frames with dark and white counters. (a) 3 dark and 2 white. (b) 6 dark and 3 white. (c) 4 dark "
       "and 4 white. (d) 2 dark and 7 white. (e) 5 dark and 5 white.")


@figure("s1-practice-add-frames", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, (a, b) in enumerate(PAIRS):
        x = k * PITCH
        o += ten_frame(x, 0.0, a, b, CELL)
        o += text(x + 2.5 * CELL, -0.4, f"({'abcde'[k]})", "\\large")
    return scaled(o, SCALE)
