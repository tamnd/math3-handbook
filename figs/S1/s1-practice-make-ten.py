"""S1, Chapter 4, fig:practice-make-ten. Five ten frames: (a) 7, (b) 2, (c) 5, (d) 9, (e) 4. How many more make ten?

Method: each frame is filled from its number, and the kit checks the counters.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

NUMS = [7, 2, 5, 9, 4]
CELL = 0.48


def tikz() -> str:
    o = ""
    for k, n in enumerate(NUMS):
        x = k * 2.75
        o += ten_frame(x, 0.0, n, 0, CELL)
        o += text(x + 1.2, -0.4, f"({'abcde'[k]})", "\\large")
    return scaled(o, SCALE)
