"""S1, milestone check, fig:s1-mile-chart. Three rows of the hundred chart, 31 to 60, with four numbers left blank: 37, 45, 52 and 60.

Method: the kit draws the rows from start = 31; the blanks are the numbers in HIDE, and each blank has a light tint so that the child sees where to look.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

START, ROWS = 31, 3
HIDE = (37, 45, 52, 60)
CELL = 0.9


ALT = ("Three rows of the hundred chart, from 31 to 60. Four cells are blank and tinted: the cell after 36, the "
       "cell after 44, the cell after 51 and the last cell, after 59.")


@figure("s1-mile-chart", alt=ALT)
def tikz(_canvas) -> str:
    fill = {n: "accent!20" for n in HIDE}
    o = hundred_chart(0, 0, CELL, fill=fill, hide=HIDE, start=START, rows=ROWS, size="\\large")
    for n in HIDE:
        if not START <= n < START + 10 * ROWS:
            raise ValueError(f"{n} is not on the rows of the chart")
    return scaled(o, SCALE)
