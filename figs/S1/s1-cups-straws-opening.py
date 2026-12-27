"""S1, Chapter 3, fig:cups-straws-opening. Six cups in a short row and five straws in a long row. Which group has more?

Method: the cups sit at a small step and the straws at a large step, so the row of straws is longer; both counts are checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

CUPS, STRAWS = 6, 5


ALT = ("A short row of 6 cups close together, and under it a longer row of 5 straws far apart. Lan stands beside "
       "them with a question mark.")


@figure("s1-cups-straws-opening", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    cups = [(1.2 + k * 1.25, 2.2) for k in range(CUPS)]
    straws = [(0.4 + k * 2.3, 0.0) for k in range(STRAWS)]
    check_count("cups", len(cups), CUPS)
    check_count("straws", len(straws), STRAWS)
    for x, y in cups:
        o += cup(x, y, 1.5)
    for x, y in straws:
        o += straw(x, y, 1.5)
    o += person(11.3, 0.0, 1.6) + bubble(11.0, 2.9, "?", 11.2, 1.95, w=0.9, h=0.8)
    o += text(11.3, -0.35, "Lan", "\\large")
    return scaled(o, SCALE)
