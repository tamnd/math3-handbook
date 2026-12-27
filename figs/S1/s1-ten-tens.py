"""S1, Chapter 9, fig:ten-tens. Ten bundles of ten sticks, counted in tens from 10 to 100.

Method: the bundles stand in a row; the label under bundle k is 10 * k, and the bundles are counted to 10.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

H = 1.7
GAP = 0.36


ALT = ("Ten bundles of ten sticks in a row, with the numbers 10, 20, 30 and so on to 100 under them.")


@figure("s1-ten-tens", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k in range(1, 11):
        x = (k - 1) * (BUNDLE_W + GAP) + BUNDLE_W / 2
        o += bundle(x, 0, H)
        o += text(x, -0.4, f"${10 * k}$", "\\normalsize" if k < 10 else "\\large", color="accent" if k == 10 else "ink")
    check_count("bundles", 10, 10)
    return scaled(o, SCALE)
