"""S1, Chapter 2, fig:one-step. From 6, one more is one step to the right (7); one less is one step to the left (5).

Method: the marks sit at equal steps; the hops go one step each way from 6.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402



SCALE = 1.2  # drawn at print size: see the width in the text


ALT = ("A number line from 0 to 10 with a dot at 6. One jump goes to the right to 7, with the words one more. One "
       "jump goes to the left to 5, with the words one less.")


@figure("s1-one-step", alt=ALT)
def tikz(_canvas) -> str:
    s = 0.95
    o = number_line(0, 0, 0, 10, s, size="\\Large", tick=0.18, highlight=[6])
    o += hop(6 * s, 7 * s, 0, h=0.8)
    o += hop(6 * s, 5 * s, 0, h=0.8)
    o += text(7 * s + 0.1, 0.75, "one more", "\\large", anchor="west")
    o += text(5 * s - 0.1, 0.75, "one less", "\\large", anchor="east")
    return scaled(o, SCALE)
