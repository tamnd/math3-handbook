"""S1, Chapter 2, fig:number-line-ten. The number line from 0 to 10.

Method: the marks sit at equal steps from 0.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402



SCALE = 1.2  # drawn at print size: see the width in the text


ALT = ("A number line with an arrow at the right end and marks at equal steps for the numbers from 0 to 10.")


@figure("s1-number-line-ten", alt=ALT)
def tikz(_canvas) -> str:
    return scaled(number_line(0, 0, 0, 10, 0.95, size="\\Large", tick=0.18), SCALE)
