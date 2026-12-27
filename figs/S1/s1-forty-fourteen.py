"""S1, Chapter 8, fig:forty-fourteen. (a) 14 is 1 ten and 4 ones. (b) 40 is 4 tens and 0 ones.

Method: tens_and_ones draws each number from divmod(n, 10) and checks the sticks.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

H = 1.8


ALT = ("Left, (a): one bundle of ten sticks and 4 loose sticks, with the number 14. Right, (b): four bundles of "
       "ten sticks and no loose sticks, with the number 40.")


@figure("s1-forty-fourteen", alt=ALT)
def tikz(_canvas) -> str:
    o, x = "", 0.0
    for k, n in enumerate((14, 40)):
        t, u = divmod(n, 10)
        s, w = tens_and_ones(x, 0, t, u, H)
        o += s + text(x + w / 2, -0.6, f"${n}$", "\\huge") + text(x - 0.3, H + 0.3, f"({'ab'[k]})", anchor="east")
        x += w + 2.2
    return scaled(o, SCALE)
