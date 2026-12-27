"""S1, Chapter 2, fig:frog-jumps. A frog starts at 0 and makes 4 jumps of one step. It lands on 4.

Method: the marks sit at equal steps; one hop for each jump from 0, and the end is checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


JUMPS = 4


SCALE = 1.2  # drawn at print size: see the width in the text


ALT = ("A number line from 0 to 10. Four jumps of one step, numbered from 1 to 4, go from 0 to 4, where a frog "
       "sits.")


@figure("s1-frog-jumps", alt=ALT)
def tikz(_canvas) -> str:
    s = 0.95
    o = number_line(0, 0, 0, 10, s, size="\\Large", tick=0.18)
    ends = [(k + 1) * s for k in range(JUMPS)]
    check_count("jumps", len(ends), 4)
    o += frog(ends[-1], 0.12, 0.85)
    for k, x in enumerate(ends):
        o += hop(x - s, x, 0.0, h=1.0, label=str(k + 1), size="\\large")
    return scaled(o, SCALE)
