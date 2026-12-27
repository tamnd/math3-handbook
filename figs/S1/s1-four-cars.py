"""S1, Chapter 1, fig:four-cars. Four cars counted; the last word is four.

Method: one car and one word for each place in a row; the count is checked against 4.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


WORDS = ["one", "two", "three", "four"]


SCALE = 1.2  # drawn at print size: see the width in the text


ALT = ("Four cars in a row with the words one, two, three and four above them. The last word, four, has a frame, "
       "and an arrow leads from it to the number 4.")


@figure("s1-four-cars", alt=ALT)
def tikz(_canvas) -> str:
    o = f"\\draw[muted,line width=1pt] (-0.4,-0.1) -- (7.0,-0.1);\n"
    for k, w in enumerate(WORDS):
        x = 0.6 + k * 1.75
        o += car(x, 0.12, 1.25)
        if k == len(WORDS) - 1:
            o += f"\\draw[ink,line width=1pt,rounded corners=5pt] {pt(x - 0.6, 1.15)} rectangle {pt(x + 0.6, 1.75)};\n"
        o += text(x, 1.45, w, "\\large")
    o += arrow(6.75, 1.45, 7.55, 1.45, width="1.2pt")
    o += text(8.0, 1.45, "4", "\\Huge")
    check_count("cars", len(WORDS), 4)
    return scaled(o, SCALE)
