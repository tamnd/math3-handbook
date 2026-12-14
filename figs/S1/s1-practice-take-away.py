"""S1, Chapter 6, fig:practice-take-away. Five ten frames, (a) to (e), with some counters crossed out: 6 and 1, 9 and 4, 10 and 5, 4 and 4, 8 and 0.

Method: each frame holds its first number of counters and the last ones are crossed out (take_away_frame checks both counts).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

PAIRS = [(6, 1), (9, 4), (10, 5), (4, 4), (8, 0)]
CELL = 0.48
PITCH = 2.7


def tikz() -> str:
    o = ""
    for k, (n, t) in enumerate(PAIRS):
        x = k * PITCH
        o += take_away_frame(x, 0.0, n, t, CELL)
        o += text(x + 2.5 * CELL, -0.4, f"({'abcde'[k]})", "\\large")
    return scaled(o, SCALE)
