"""S1, Chapter 6, fig:count-back-line. Count back from 9 to take away 3: three jumps to the left, from 9 to 6.

Method: one jump of one step to the left for each unit taken away, from the first number; the end is computed and marked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

START, TAKE = 9, 3
STEP = 1.15


def tikz() -> str:
    o = number_line(0.0, 0.0, 0, 10, STEP, size="\\large", highlight=(START, START - TAKE))
    for k in range(TAKE):
        o += hop(nl_x(0.0, 0, START - k, STEP), nl_x(0.0, 0, START - k - 1, STEP), 0.1, 0.75, str(k + 1), size="\\large")
    return scaled(o, SCALE)
