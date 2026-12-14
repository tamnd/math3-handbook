"""S1, Chapter 8, fig:place-chart. 34 in a tens and ones chart: 3 bundles in the tens column and 4 sticks in the ones column.

Method: place_chart puts the bundles and the loose sticks of the number in their columns and writes the two digits of divmod(34, 10) under them.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

N = 34


def tikz() -> str:
    t, u = divmod(N, 10)
    return scaled(place_chart(0, 0, t, u, colw=3.6, h=1.6), SCALE)
