"""S1, Chapter 3, fig:match-straws. The cups and straws of the opening, matched one to one. One cup has no straw.

Method: the places are those of the opening; each straw k is joined to cup k, and the cups without a straw are counted and checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

CUPS, STRAWS = 6, 5


ALT = ("Six cups in a row above 5 straws. A line joins each straw to one cup. The sixth cup has no line, and a "
       "ring stands round it.")


@figure("s1-match-straws", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    cups = [(1.2 + k * 1.25, 2.2) for k in range(CUPS)]
    straws = [(0.4 + k * 2.3, 0.0) for k in range(STRAWS)]
    for (sx, sy), (cx, cy) in zip(straws, cups):
        o += match_line(sx + 0.05, sy + 1.55, cx, cy - 0.08)
    left = cups[len(straws):]
    check_count("cups without a straw", len(left), CUPS - STRAWS)
    for x, y in cups:
        o += cup(x, y, 1.5)
    for x, y in straws:
        o += straw(x, y, 1.5)
    for x, y in left:
        o += ring(x + 0.05, y + 0.45, 0.62)
    return scaled(o, SCALE)
