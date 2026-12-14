"""S1, Chapter 7, fig:practice-teen-frames. Five pairs of ten frames, (a) to (e), that show 12, 15, 17, 19 and 20.

Method: each pair is a full frame (or two for 20) and a frame with the rest; ten_frame checks every count.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

NUMS = [12, 15, 17, 19, 20]
CELL = 0.44
PITCH = 2.7


def tikz() -> str:
    o = ""
    for k, n in enumerate(NUMS):
        x = k * PITCH
        o += ten_frame(x, 1.15, 10, 0, CELL) + ten_frame(x, 0, n - 10, 0, CELL)
        o += text(x + 2.5 * CELL, -0.45, f"({'abcde'[k]})")
    return scaled(o, SCALE)
