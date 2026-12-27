"""S1, Chapter 1, fig:apple-missed. Ben's count. One apple got no word, so 7 apples gave the last word six.

Method: the 7 apple places are fixed; one place gets no word, and the count is checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


APPLES = [(0.5, 0.4), (2.1, 0.2), (3.7, 0.6), (1.4, 1.75), (3.0, 2.0), (4.6, 1.8), (0.2, 2.9)]
WORDS = [1, 2, 3, None, 4, 5, 6]


SCALE = 1.67  # drawn at print size: see the width in the text


ALT = ("Seven apples. Six of them have a number beside them, from 1 to 6. One apple inside a dashed circle has a "
       "question mark in place of a number.")


@figure("s1-apple-missed", alt=ALT)
def tikz(_canvas) -> str:
    check_count("apples", len(APPLES), 7)
    assert max(w for w in WORDS if w) == 6
    o = ""
    for (x, y), n in zip(APPLES, WORDS):
        o += apple(x, y, 1.15)
        if n is None:
            o += f"\\draw[ink,line width=1.3pt,dash pattern=on 3pt off 2pt] {pt(x, y + 0.05)} circle (0.58);\n"
            o += tag(x + 0.5, y + 0.5, "?", fill="accent!35")
        else:
            o += tag(x + 0.5, y + 0.5, str(n))
    return scaled(o, SCALE)
