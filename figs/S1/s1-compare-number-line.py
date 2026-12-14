"""S1, Chapter 3, fig:compare-number-line. 6 and 8 on the number line. 8 is further to the right, so 8 is more than 6.

Method: the marks sit at equal steps from 0; the two numbers get a dot and a hop shows the 2 steps between them.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

STEP = 1.15


def tikz() -> str:
    o = number_line(0, 0, 0, 10, STEP, size="\\Large", tick=0.2, highlight=(6, 8))
    o += hop(6 * STEP, 7 * STEP, 0.0, h=0.7, label="1", size="\\large")
    o += hop(7 * STEP, 8 * STEP, 0.0, h=0.7, label="2", size="\\large")
    o += arrow(9.2, -1.15, 11.8, -1.15, color="accent", width="1.2pt")
    o += text(9.05, -1.15, "more", "\\large", anchor="east")
    return scaled(o, SCALE)
