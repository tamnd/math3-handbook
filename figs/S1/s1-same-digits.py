"""S1, Chapter 8, fig:same-digits. (a) 24 is 2 tens and 4 ones. (b) 42 is 4 tens and 2 ones.

Method: tens_and_ones draws each number from divmod(n, 10) and checks the sticks.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

H = 1.8


ALT = ("Left, (a): 2 bundles of ten sticks and 4 loose sticks, with the number 24. Right, (b): 4 bundles of ten "
       "sticks and 2 loose sticks, with the number 42.")


@figure("s1-same-digits", alt=ALT)
def tikz(_canvas) -> str:
    o, x = "", 0.0
    for k, n in enumerate((24, 42)):
        t, u = divmod(n, 10)
        s, w = tens_and_ones(x, 0, t, u, H)
        o += s + text(x + w / 2, -0.6, f"${n}$", "\\huge") + text(x - 0.3, H + 0.3, f"({'ab'[k]})", anchor="east")
        x += w + 2.0
    return scaled(o, SCALE)
