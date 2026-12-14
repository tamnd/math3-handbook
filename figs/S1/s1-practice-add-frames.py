"""S1, Chapter 5, fig:practice-add-frames. Five ten frames, (a) to (e), each with dark and white counters: 3 and 2, 6 and 3, 4 and 4, 2 and 7, 5 and 5.

Method: each frame is filled from its two parts (the kit checks the counters).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

PAIRS = [(3, 2), (6, 3), (4, 4), (2, 7), (5, 5)]
CELL = 0.48
PITCH = 2.7


def tikz() -> str:
    o = ""
    for k, (a, b) in enumerate(PAIRS):
        x = k * PITCH
        o += ten_frame(x, 0.0, a, b, CELL)
        o += text(x + 2.5 * CELL, -0.4, f"({'abcde'[k]})", "\\large")
    return scaled(o, SCALE)
