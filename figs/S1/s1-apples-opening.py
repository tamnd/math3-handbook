"""S1, Chapter 1, fig:apples-opening. 7 apples in a bowl. Lan says 8, Ben says 6.

Method: the apple places are listed once, and their number is checked against 7.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403


APPLES = 7


SCALE = 1.5  # drawn at print size: see the width in the text


def tikz() -> str:
    o = bowl(4.0, 1.25, 4.2, 1.1)
    places = [(2.65 + k * 0.9, 1.55) for k in range(4)] + [(3.1 + k * 0.9, 2.2) for k in range(3)]
    check_count("apples", len(places), APPLES)
    for x, y in places:
        o += apple(x, y, 1.15)
    o += person(0.6, -0.2, 1.5) + text(0.6, -0.45, "Lan", sans=True)
    o += person(7.4, -0.2, 1.5, fill="accent!55") + text(7.4, -0.45, "Ben", sans=True)
    o += bubble(1.1, 2.9, "8", 0.75, 1.95)
    o += bubble(6.9, 2.9, "6", 7.25, 1.95)
    return scaled(o, SCALE)
