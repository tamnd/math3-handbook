"""S1, Chapter 9, fig:skip-count-line. Skip counting on number lines: (a) by twos to 20, (b) by fives to 50, (c) by tens to 100.

Method: each line has its own step; the hops start at 0 and go by 2, 5 or 10, and each landing number is computed and labelled.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

ALT = ("Three number lines with ten equal jumps each, starting at 0. Top, (a): jumps of 2 up to 20. Middle, (b): "
       "jumps of 5 up to 50. Bottom, (c): jumps of 10 up to 100.")


@figure("s1-skip-count-line", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    rows = [(2, 20, 0.6), (5, 50, 0.24), (10, 100, 0.12)]
    for i, (by, end, step) in enumerate(rows):
        y = -i * 2.0
        o += number_line(0, y, 0, end, step, labels=list(range(0, end + 1, by)), size="\\small", tick=0.1)
        for a in range(0, end, by):
            o += hop(nl_x(0, 0, a, step), nl_x(0, 0, a + by, step), y + 0.08, 0.45)
        o += text(-0.45, y + 0.5, f"({'abc'[i]})", anchor="east")
    return scaled(o, SCALE)
