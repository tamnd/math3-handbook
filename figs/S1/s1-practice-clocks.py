"""S1, Chapter 11, fig:practice-clocks. Six clocks, (a) to (f), for the exercises.

Method: each clock is drawn by the kit from its hour and minute; the times are 4:00, 9:30, 1:00, 5:30, 10:00 and 12:30.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

TIMES = [(4, 0), (9, 30), (1, 0), (5, 30), (10, 0), (12, 30)]


ALT = ("Six clocks. (a) The short hand points to 4, the long hand to 12. (b) The short hand is between 9 and 10, "
       "the long hand points to 6. (c) The short hand points to 1, the long hand to 12. (d) The short hand is "
       "between 5 and 6, the long hand points to 6. (e) The short hand points to 10, the long hand to 12. (f) The "
       "short hand is between 12 and 1, the long hand points to 6.")


@figure("s1-practice-clocks", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, (h, m) in enumerate(TIMES):
        x = 1.15 + k * 2.25
        o += clock(x, 0, h, m, r=1.0, size="\\scriptsize")
        o += text(x, -1.45, f"({'abcdef'[k]})")
    return scaled(o, SCALE)
