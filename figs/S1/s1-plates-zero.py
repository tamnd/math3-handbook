"""S1, Chapter 2, fig:plates-zero. Plates with 3 cookies, 1 cookie and 0 cookies.

Method: the cookies of each plate are listed, and the count is checked for each plate.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


PLATES = [3, 1, 0]


SCALE = 1.35  # drawn at print size: see the width in the text


ALT = ("Three plates: the first with 3 cookies and the number 3 under it, the second with 1 cookie and the number "
       "1, the third empty, with the number 0.")


@figure("s1-plates-zero", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, n in enumerate(PLATES):
        x = k * 3.2
        o += dish(x, 0, 1.3, 0.75)
        places = [(-0.45, 0.12), (0.45, 0.12), (0.0, -0.25)][:n] if n != 1 else [(0, 0)]
        check_count("cookies", len(places), n)
        for dx, dy in places:
            o += cookie(x + dx, dy, 1.0)
        o += text(x, -1.25, str(n), "\\Huge")
    return scaled(o, SCALE)
