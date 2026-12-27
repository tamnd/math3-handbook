"""S1, Chapter 8, fig:practice-read-bundles. Five groups of bundles and sticks, (a) to (e): 23, 40, 15, 36 and 52.

Method: each group is drawn from divmod(n, 10), and tens_and_ones checks the sticks.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

ROWS = [[23, 40, 15], [36, 52]]
H = 1.3


ALT = ("Five groups of bundles of ten sticks and loose sticks. (a) 2 bundles and 3 sticks. (b) 4 bundles and no "
       "loose sticks. (c) 1 bundle and 5 sticks. (d) 3 bundles and 6 sticks. (e) 5 bundles and 2 sticks.")


@figure("s1-practice-read-bundles", alt=ALT)
def tikz(_canvas) -> str:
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
