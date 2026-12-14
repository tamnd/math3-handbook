"""S1, Chapter 5, fig:count-on-line. Count on from 5 to add 3: three jumps of one step, from 5 to 8.

Method: the marks sit at equal steps; the jumps start at the first number and there is one jump for each unit of the second number; the end is computed and marked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

START, ADD = 5, 3
STEP = 1.15


def tikz() -> str:
    o = number_line(0.0, 0.0, 0, 10, STEP, size="\\large", highlight=(START, START + ADD))
    for k in range(ADD):
        x1 = nl_x(0.0, 0, START + k, STEP)
        x2 = nl_x(0.0, 0, START + k + 1, STEP)
        o += hop(x1, x2, 0.1, 0.75, str(k + 1), size="\\large")
    return scaled(o, SCALE)
