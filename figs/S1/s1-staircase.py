"""S1, Chapter 2, fig:staircase. Towers of 1 to 10 cubes. Each tower has one more cube than the tower before.

Method: tower n has n cubes; the kit checks each tower.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402



SCALE = 1.47  # drawn at print size: see the width in the text


ALT = ("Ten towers of cubes in a row, like stairs, with 1, 2, 3 and so on up to 10 cubes. The number of cubes "
       "stands under each tower.")


@figure("s1-staircase", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    a = 0.4
    for n in range(1, 11):
        x = (n - 1) * 0.75
        o += tower(x, 0, n, a)
        o += text(x + a / 2, -0.35, str(n), "\\large")
    return scaled(o, SCALE)
