"""S1, Chapter 8, fig:practice-read-bundles. Five groups of bundles and sticks, (a) to (e): 23, 40, 15, 36 and 52.

Method: each group is drawn from divmod(n, 10), and tens_and_ones checks the sticks.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

ROWS = [[23, 40, 15], [36, 52]]
H = 1.3


def tikz() -> str:
    o, k = "", 0
    for r, nums in enumerate(ROWS):
        x, y = 0.6, -r * 2.4
        for n in nums:
            t, u = divmod(n, 10)
            s, w = tens_and_ones(x, y, t, u, H)
            o += s + text(x - 0.25, y + H, f"({'abcde'[k]})", anchor="north east")
            x += w + 1.3
            k += 1
    return scaled(o, SCALE)
