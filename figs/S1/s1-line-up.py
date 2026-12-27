"""S1, Chapter 3, fig:line-up. Five children in a line at the door. Ben is third.

Method: the children stand at equal steps; the ordinal words are taken in order, one for each child, and the count is checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

WORDS = ["first", "second", "third", "fourth", "fifth"]
BEN = 2


ALT = ("Five children in a line in front of a door. Under them, starting at the door, are the words first, second, "
       "third, fourth and fifth. The third child has a darker shirt and the name Ben.")


@figure("s1-line-up", alt=ALT)
def tikz(_canvas) -> str:
    o = f"\\fill[accent!15,draw=ink,{LINE}] (-1.2,0) rectangle (-0.6,3.0);\n"
    o += f"\\fill[ink] (-0.75,1.5) circle (0.06);\n"
    xs = [0.6 + k * 2.2 for k in range(len(WORDS))]
    check_count("children", len(xs), 5)
    for k, (x, w) in enumerate(zip(xs, WORDS)):
        o += person(x, 0.0, 1.7, "accent!70" if k == BEN else "accent!25")
        o += text(x, -0.4, w, "\\large")
    o += text(xs[BEN], 2.55, "Ben", "\\large")
    o += f"\\draw[muted,line width=0.6pt] (-1.4,0) -- (10.0,0);\n"
    return scaled(o, SCALE)
