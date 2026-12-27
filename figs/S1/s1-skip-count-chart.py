"""S1, Chapter 9, fig:skip-count-chart. The hundred chart with the fives tinted and the tens ringed.

Method: a number gets the tint when n % 5 == 0 and the ring when n % 10 == 0.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

CELL = 0.62


ALT = ("The hundred chart from 1 to 100. The column of the numbers that end in 5 and the column of the numbers "
       "that end in 0 are tinted. The numbers 10, 20, 30 and so on to 100 also have a ring.")


@figure("s1-skip-count-chart", alt=ALT)
def tikz(_canvas) -> str:
    fill = {n: "accent!30" for n in range(5, 101, 5)}
    mark = [n for n in range(10, 101, 10)]
    check_count("fives", len(fill), 20)
    return scaled(hundred_chart(0, 0, CELL, fill=fill, mark=mark, size="\\small"), SCALE)
