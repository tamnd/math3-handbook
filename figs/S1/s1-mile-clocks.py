"""S1, milestone check, fig:s1-mile-clocks. Two clocks: (a) 4 o'clock, (b) half past 9.

Method: the kit draws each clock from the hour and the minute; at half past 9 the hour hand sits halfway between 9 and 10.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

TIMES = [(4, 0), (9, 30)]


def tikz() -> str:
    o = ""
    for k, (h, m) in enumerate(TIMES):
        x = 1.6 + k * 4.6
        o += clock(x, 0, h, m, r=1.55, size="\\normalsize")
        o += text(x, -2.05, f"({'ab'[k]})")
    return scaled(o, SCALE)
