"""S1, Chapter 5, fig:practice-add-line. Two number lines with jumps: (a) from 3, four jumps; (b) from 6, two jumps.

Method: one jump of one step for each unit added, starting at the first number; the end point is computed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

SUMS = [(3, 4), (6, 2)]
STEP = 1.1


def tikz() -> str:
    o = ""
    for i, (a, b) in enumerate(SUMS):
        y = -i * 2.3
        o += text(-0.9, y + 0.4, f"({'ab'[i]})", "\\large")
        o += number_line(0.0, y, 0, 10, STEP, size="\\large", highlight=(a,))
        for k in range(b):
            o += hop(nl_x(0.0, 0, a + k, STEP), nl_x(0.0, 0, a + k + 1, STEP), y + 0.1, 0.7)
    return scaled(o, SCALE)
