"""S1, Chapter 1, fig:stars-two-orders. The same 6 stars counted in two orders. Both counts end at six.

Method: the star places are fixed; each count is a permutation of the places, and both are checked to use each star once.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


STARS = [(0.5, 0.6), (1.5, 1.9), (2.6, 0.9), (0.9, 2.9), (2.9, 2.7), (1.8, 0.2)]
ORDER_A = [0, 5, 2, 4, 1, 3]   # the first count goes round from the left
ORDER_B = [4, 2, 5, 0, 3, 1]   # the second starts at the top right


SCALE = 1.42  # drawn at print size: see the width in the text


def count(dx: float, order: list[int], name: str) -> str:
    o = ""
    path = [STARS[i] for i in order]
    o += "\\draw[muted,line width=0.8pt,dash pattern=on 3pt off 2pt,-{Stealth[length=5pt]}] " + " -- ".join(
        pt(x + dx, y) for x, y in path) + ";\n"
    for x, y in STARS:
        o += star(x + dx, y, 1.35)
    for n, i in enumerate(order, 1):
        x, y = STARS[i]
        fill = "accent!35" if n == len(order) else "white"
        o += tag(x + dx + 0.42, y + 0.35, str(n), fill=fill)
    o += text(dx + 1.7, -0.55, name, sans=True)
    return o


ALT = ("The same 6 stars drawn twice, with the numbers from 1 to 6 beside them and a dashed path from each number "
       "to the next. Left, (a), first count: the path starts at the left star in the middle and ends at the top "
       "left star. Right, (b), second count: the path starts at the top right star, and another star gets the "
       "number 6.")


@figure("s1-stars-two-orders", alt=ALT)
def tikz(_canvas) -> str:
    assert sorted(ORDER_A) == sorted(ORDER_B) == list(range(len(STARS)))
    check_count("stars", len(STARS), 6)
    o = count(0.0, ORDER_A, "(a) first count") + count(5.0, ORDER_B, "(b) second count")
    return scaled(o, SCALE)
