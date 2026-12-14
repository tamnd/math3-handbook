"""S1, Chapter 3, fig:practice-signs. Pairs of ten frames to compare: (a) 8 and 6, (b) 2 and 9, (c) 4 and 4.

Method: each frame is filled from its number, and the kit checks the counters; a box between the frames waits for a sign.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

PAIRS = [(8, 6), (2, 9), (4, 4)]
CELL = 0.5


def tikz() -> str:
    o = ""
    for k, (a, b) in enumerate(PAIRS):
        y = -k * 1.6
        o += text(0.0, y + CELL, f"({'abc'[k]})", "\\large")
        o += ten_frame(0.6, y, a, 0, CELL)
        o += f"\\draw[ink,{LINE}] {pt(3.55, y + 0.15)} rectangle {pt(4.35, y + 0.85)};\n"
        o += ten_frame(4.75, y, b, 0, CELL)
    return scaled(o, SCALE)
