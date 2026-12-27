"""S1, Chapter 6, fig:practice-fact-family. Three number bonds, (a) to (c): 8 with 5 and 3, 10 with 6 and 4, 9 with 7 and 2.

Method: each bond is drawn from its whole and parts, and the parts are checked to make the whole.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

BONDS = [(8, 5, 3), (10, 6, 4), (9, 7, 2)]


ALT = ("Three number bonds. (a) 8 at the top, 5 and 3 below. (b) 10 at the top, 6 and 4 below. (c) 9 at the top, 7 "
       "and 2 below.")


@figure("s1-practice-fact-family", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, (w, a, b) in enumerate(BONDS):
        assert a + b == w
        x = 1.3 + k * 4.0
        o += bond(x, 1.5, str(w), str(a), str(b), r=0.5, dx=1.15, dy=1.5)
        o += text(x, -0.7, f"({'abc'[k]})", "\\large")
    return scaled(o, SCALE)
