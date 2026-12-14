"""S1, Chapter 9, fig:skip-count-chart. The hundred chart with the fives tinted and the tens ringed.

Method: a number gets the tint when n % 5 == 0 and the ring when n % 10 == 0.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

CELL = 0.62


def tikz() -> str:
    fill = {n: "accent!30" for n in range(5, 101, 5)}
    mark = [n for n in range(10, 101, 10)]
    check_count("fives", len(fill), 20)
    return scaled(hundred_chart(0, 0, CELL, fill=fill, mark=mark, size="\\small"), SCALE)
