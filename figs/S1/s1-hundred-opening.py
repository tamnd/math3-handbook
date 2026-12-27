"""S1, Chapter 9, fig:hundred-opening. Ten full ten frames in two rows of five: a hundred counters.

Method: ten_frame checks each frame holds 10 counters; the frames are counted and the total is checked to be 100.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

FRAMES = 10
CELL = 0.42
GAP = 0.32


ALT = ("Ten ten frames in two rows of five. Every frame is full of counters.")


@figure("s1-hundred-opening", alt=ALT)
def tikz(_canvas) -> str:
    o, total = "", 0
    for k in range(FRAMES):
        r, c = divmod(k, 5)
        o += ten_frame(c * (5 * CELL + GAP), -r * (2 * CELL + GAP), 10, 0, CELL)
        total += 10
    check_count("counters", total, 100)
    return scaled(o, SCALE)
