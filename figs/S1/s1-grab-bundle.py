"""S1, Chapter 8, fig:grab-bundle. The game Grab and bundle: Lan has 2 bundles and 7 sticks, Ben has 3 bundles and 1 stick, and 27 < 31.

Method: each hand is drawn from divmod(n, 10); the sign is chosen by comparing the two numbers in the code.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

LAN, BEN = 27, 31
H = 1.6


ALT = ("Lan has 2 bundles of ten sticks and 7 loose sticks, with the number 27. Ben has 3 bundles of ten sticks "
       "and 1 loose stick, with the number 31. Between the numbers stands the sign for less than.")


@figure("s1-grab-bundle", alt=ALT)
def tikz(_canvas) -> str:
    o, x = "", 0.0
    for k, (who, n) in enumerate((("Lan", LAN), ("Ben", BEN))):
        t, u = divmod(n, 10)
        s, w = tens_and_ones(x, 0, t, u, H)
        o += s + text(x + w / 2, -0.6, f"${n}$", "\\huge") + text(x + w / 2, H + 0.4, who, sans=True)
        x += w + 2.6
        if k == 0:
            sign = "<" if LAN < BEN else ">"
            o += text(x - 1.3, -0.6, f"${sign}$", "\\huge", color="accent")
    return scaled(o, SCALE)
