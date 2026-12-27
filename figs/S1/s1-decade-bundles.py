"""S1, Chapter 8, fig:decade-bundles. One, two, three and four bundles of ten: 10, 20, 30 and 40 sticks.

Method: group k has k bundles; the number under it is 10 * k, computed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

H = 1.6
GAP = 0.9


ALT = ("Four groups of bundles of ten sticks: 1 bundle with the number 10, 2 bundles with 20, 3 bundles with 30 "
       "and 4 bundles with 40.")


@figure("s1-decade-bundles", alt=ALT)
def tikz(_canvas) -> str:
    o, x = "", 0.0
    for k in range(1, 5):
        s, w = tens_and_ones(x, 0, k, 0, H, gap=0.1)
        o += s + text(x + w / 2, -0.55, f"${10 * k}$", "\\huge")
        x += w + GAP
    return scaled(o, SCALE)
