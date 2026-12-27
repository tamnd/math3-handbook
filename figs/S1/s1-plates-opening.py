"""S1, Chapter 5, fig:plates-opening. Lan's plate has 4 apples and Ben's plate has 3 apples. How many apples are there in all?

Method: the apples of each plate sit on a small grid inside the plate; each plate is counted and checked, and the two counts make the whole.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

LAN, BEN = 4, 3


ALT = ("Lan stands beside a plate with 4 apples, and Ben stands beside a plate with 3 apples.")


@figure("s1-plates-opening", alt=ALT)
def tikz(_canvas) -> str:
    o = dish(2.9, 1.1, 2.0, 1.25) + dish(8.1, 1.1, 2.0, 1.25)
    lan = [(2.35 + c * 1.1, 0.7 + r * 0.95) for r in range(2) for c in range(2)]
    ben = [(7.55, 0.7), (8.65, 0.7), (8.1, 1.65)]
    check_count("apples on Lan's plate", len(lan), LAN)
    check_count("apples on Ben's plate", len(ben), BEN)
    for x, y in lan + ben:
        o += apple(x, y, 1.15)
    o += person(0.0, -0.3, 1.5) + text(0.0, -0.6, "Lan", sans=True)
    o += person(11.0, -0.3, 1.5, fill="accent!55") + text(11.0, -0.6, "Ben", sans=True)
    return scaled(o, SCALE)
