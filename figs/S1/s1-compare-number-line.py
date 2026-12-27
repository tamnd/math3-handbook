"""S1, Chapter 3, fig:compare-number-line. 6 and 8 on the number line. 8 is further to the right, so 8 is more than 6.

Method: the marks sit at equal steps from 0; the two numbers get a dot and a hop shows the 2 steps between them.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

STEP = 1.15


ALT = ("A number line from 0 to 10 with dots at 6 and 8. Two jumps of one step go to the right from 6 to 8. An "
       "arrow under the line points to the right with the word more.")


@figure("s1-compare-number-line", alt=ALT)
def tikz(_canvas) -> str:
    o = number_line(0, 0, 0, 10, STEP, size="\\Large", tick=0.2, highlight=(6, 8))
    o += hop(6 * STEP, 7 * STEP, 0.0, h=0.7, label="1", size="\\large")
    o += hop(7 * STEP, 8 * STEP, 0.0, h=0.7, label="2", size="\\large")
    o += arrow(9.2, -1.15, 11.8, -1.15, color="accent", width="1.2pt")
    o += text(9.05, -1.15, "more", "\\large", anchor="east")
    return scaled(o, SCALE)
