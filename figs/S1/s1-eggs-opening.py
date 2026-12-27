"""S1, Chapter 2, fig:eggs-opening. Ben puts the eggs of the morning in a box with ten places: 6 eggs.

Method: the box fills its places top row first, and the number of eggs is checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


EGGS = 6


SCALE = 1.5  # drawn at print size: see the width in the text


ALT = ("An egg box with two rows of five places. All 5 places of the top row and the first place of the bottom row "
       "hold an egg. Ben stands beside the box with a question mark.")


@figure("s1-eggs-opening", alt=ALT)
def tikz(_canvas) -> str:
    o = egg_box(0, 0, EGGS, cell=0.95)
    o += person(6.4, -0.1, 1.5, fill="accent!55") + text(6.4, -0.35, "Ben", sans=True)
    o += bubble(5.4, 2.6, "?", 6.0, 1.75)
    return scaled(o, SCALE)
