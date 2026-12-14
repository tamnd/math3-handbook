"""S1, Chapter 11, fig:oclock. Three clocks: 3 o'clock, 7 o'clock and 12 o'clock. The minute hand points to 12.

Method: each clock is drawn by the kit with minute 0, so the minute hand points to 12 and the hour hand points to the hour.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

def tikz() -> str:
    o = ""
    for k, h in enumerate([3, 7, 12]):
        x = 1.6 + k * 4.4
        o += clock(x, 0, h, 0, r=1.55, size="\\normalsize")
        o += text(x, -2.05, f"{h} o'clock", "\\large", sans=True)
    return scaled(o, SCALE)
