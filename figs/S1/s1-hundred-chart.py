"""S1, Chapter 9, fig:hundred-chart. The hundred chart from 1 to 100. The row from 31 to 40 and the column of the numbers that end in 7 are tinted.

Method: hundred_chart writes each number n in row (n - 1) // 10 and column (n - 1) % 10; the tinted numbers are computed from those rules.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

CELL = 0.82


ALT = ("A chart with ten rows of ten numbers, from 1 to 100. The row from 31 to 40 and the column of the numbers "
       "that end in 7, from 7 to 97, are tinted. They cross at 37.")


@figure("s1-hundred-chart", alt=ALT)
def tikz(_canvas) -> str:
    fill = {n: "accent!22" for n in range(31, 41)}
    for n in range(7, 101, 10):
        fill[n] = "accent!40" if n == 37 else "accent!22"
    return scaled(hundred_chart(0, 0, CELL, fill=fill, size="\\normalsize"), SCALE)
