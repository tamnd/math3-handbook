"""S1, Chapter 5, fig:add-zero. A plate with 4 cookies and an empty plate. 4 and 0 make 4.

Method: the cookies of the first plate are placed on a 2 by 2 grid and checked; the second plate is empty.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

N = 4


ALT = ("A plate with 4 cookies and the number 4 under it, a plus sign, and an empty plate with the number 0 under "
       "it.")


@figure("s1-add-zero", alt=ALT)
def tikz(_canvas) -> str:
    o = dish(1.8, 1.0, 1.6, 0.95) + dish(6.4, 1.0, 1.6, 0.95)
    cookies = [(1.3 + c * 1.0, 0.65 + r * 0.75) for r in range(2) for c in range(2)]
    check_count("cookies", len(cookies), N)
    for x, y in cookies:
        o += cookie(x, y, 1.15)
    o += text(4.1, 1.0, "$+$", "\\LARGE")
    o += text(1.8, -0.4, f"${N}$", "\\LARGE") + text(6.4, -0.4, "$0$", "\\LARGE")
    return scaled(o, SCALE)
