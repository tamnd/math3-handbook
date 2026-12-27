"""S1, Chapter 3, fig:practice-signs. Pairs of ten frames to compare: (a) 8 and 6, (b) 2 and 9, (c) 4 and 4.

Method: each frame is filled from its number, and the kit checks the counters; a box between the frames waits for a sign.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

PAIRS = [(8, 6), (2, 9), (4, 4)]
CELL = 0.5


ALT = ("Three pairs of ten frames with an empty box between them. (a) 8 counters on the left and 6 on the right. "
       "(b) 2 on the left and 9 on the right. (c) 4 on the left and 4 on the right.")


@figure("s1-practice-signs", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, (a, b) in enumerate(PAIRS):
        y = -k * 1.6
        o += text(0.0, y + CELL, f"({'abc'[k]})", "\\large")
        o += ten_frame(0.6, y, a, 0, CELL)
        o += f"\\draw[ink,{LINE}] {pt(3.55, y + 0.15)} rectangle {pt(4.35, y + 0.85)};\n"
        o += ten_frame(4.75, y, b, 0, CELL)
    return scaled(o, SCALE)
