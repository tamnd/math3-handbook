"""S1, Chapter 11, fig:half-past. Three clocks at half past: half past 2, half past 6 and half past 11. The minute hand points to 6.

Method: each clock is drawn by the kit with minute 30, so the minute hand points to 6 and the hour hand sits halfway between the hour and the next hour.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

ALT = ("Three clocks with the names half past 2, half past 6 and half past 11. On each clock the long minute hand "
       "points to 6 and the short hour hand is halfway between its number and the next one.")


@figure("s1-half-past", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, h in enumerate([2, 6, 11]):
        x = 1.6 + k * 4.4
        o += clock(x, 0, h, 30, r=1.55, size="\\normalsize")
        o += text(x, -2.05, f"half past {h}", "\\large", sans=True)
    return scaled(o, SCALE)
