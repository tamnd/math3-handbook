"""S1, Chapter 1, fig:birds-one-word. Five birds on a fence, one number word for each.

Method: one bird and one word for each place in a row; the count is checked against 5.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


WORDS = ["one", "two", "three", "four", "five"]


SCALE = 1.55  # drawn at print size: see the width in the text


ALT = ("Five birds in a row on a fence. Under each bird an arrow points up to it from one word: one, two, three, "
       "four, five.")


@figure("s1-birds-one-word", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    xs = [0.8 + k * 1.6 for k in range(len(WORDS))]
    o += f"\\fill[accent!15,draw=ink,{LINE}] (0,0.55) rectangle (7.8,0.75);\n"
    for x in (0.2, 2.75, 5.3, 7.6):
        o += f"\\fill[accent!15,draw=ink,{LINE}] {pt(x - 0.1, -0.3)} rectangle {pt(x + 0.1, 0.95)};\n"
    for x, w in zip(xs, WORDS):
        o += bird(x, 1.0, 1.25)
        o += arrow(x, -0.25, x, 0.4, color="muted", width="0.7pt")
        o += text(x, -0.55, w, "\\large")
    check_count("birds", len(xs), 5)
    return scaled(o, SCALE)
