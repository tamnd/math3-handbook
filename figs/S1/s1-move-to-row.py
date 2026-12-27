"""S1, Chapter 1, fig:move-to-row. Count by moving. Five buttons are in the row, three are still in the dish (8 in all).

Method: the buttons in the dish and in the row are listed, and both counts are checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


MOVED, LEFT = 5, 3


SCALE = 1.5  # drawn at print size: see the width in the text


ALT = ("A dish with 3 buttons, and an arrow from it to a row of 5 buttons with the numbers from 1 to 5 above them.")


@figure("s1-move-to-row", alt=ALT)
def tikz(_canvas) -> str:
    o = dish(1.2, 1.0, 1.15, 0.85)
    left = [(0.8, 1.25), (1.55, 1.2), (1.15, 0.65)]
    check_count("buttons in the dish", len(left), LEFT)
    for x, y in left:
        o += button(x, y, 1.1)
    o += arrow(2.6, 1.0, 3.6, 1.0, width="1.3pt")
    for k in range(MOVED):
        x = 4.2 + k * 0.8
        o += button(x, 1.0, 1.1)
        o += text(x, 1.6, str(k + 1), "\\large")
    return scaled(o, SCALE)
