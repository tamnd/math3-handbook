"""S1, Chapter 7, fig:teen-opening. A full box of 10 eggs and 3 more eggs in a bowl. How many eggs are there?

Method: the box holds 10 eggs (egg_box checks them) and the bowl holds 3 eggs in a row; the two counts are checked and make 13.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

BOX, MORE = 10, 3


ALT = ("An egg box with two rows of five places, all full, and beside it a bowl with 3 eggs.")


@figure("s1-teen-opening", alt=ALT)
def tikz(_canvas) -> str:
    o = egg_box(0, 0, BOX, cell=0.95)
    xs = [6.6 + k * 0.62 for k in range(MORE)]
    check_count("eggs in the bowl", len(xs), MORE)
    for x in xs:
        o += egg(x, 0.95, 1.6)
    o += bowl(7.22, 0.75, 2.8, 0.75)
    check_count("eggs", BOX + len(xs), 13)
    return scaled(o, SCALE)
