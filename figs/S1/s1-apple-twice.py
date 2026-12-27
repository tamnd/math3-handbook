"""S1, Chapter 1, fig:apple-twice. Lan's count. One apple got two words, so 7 apples gave the last word eight.

Method: the 7 apple places are fixed; the words are given to places, one place gets two words, and the count is checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


APPLES = [(0.5, 0.4), (2.1, 0.2), (3.7, 0.6), (1.4, 1.75), (3.0, 2.0), (4.6, 1.8), (0.2, 2.9)]
WORDS = [[1], [2], [3], [4, 5], [6], [7], [8]]   # the words that each apple got
TWICE = 3


SCALE = 1.67  # drawn at print size: see the width in the text


ALT = ("Seven apples with the numbers from 1 to 8 beside them. One apple inside a circle has two numbers, 4 and 5; "
       "each of the other apples has one number.")


@figure("s1-apple-twice", alt=ALT)
def tikz(_canvas) -> str:
    check_count("apples", len(APPLES), 7)
    assert sum(len(w) for w in WORDS) == 8
    o = ""
    for i, (x, y) in enumerate(APPLES):
        o += apple(x, y, 1.15)
        if i == TWICE:
            o += f"\\draw[ink,line width=1.3pt] {pt(x, y + 0.05)} circle (0.58);\n"
        for j, n in enumerate(WORDS[i]):
            o += tag(x + 0.5 + j * 0.42, y + 0.5, str(n), fill="accent!35" if i == TWICE else "white")
    return scaled(o, SCALE)
