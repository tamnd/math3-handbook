"""S1, Chapter 4, fig:practice-bonds. Four number bonds with a missing number: (a) 8 with parts 5 and ?, (b) 10 with parts ? and 6, (c) ? with parts 4 and 4, (d) 9 with parts 9 and ?.

Method: each bond is listed as (whole, part, part) with one number hidden; the full bond is checked before a number is hidden.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

BONDS = [(8, 5, 3, 2), (10, 4, 6, 1), (8, 4, 4, 0), (9, 9, 0, 2)]  # whole, part, part, which one is hidden


ALT = ("Four number bonds, each with one number missing. (a) 8 at the top, 5 and a question mark below. (b) 10 at "
       "the top, a question mark and 6 below. (c) A question mark at the top, 4 and 4 below. (d) 9 at the top, 9 "
       "and a question mark below.")


@figure("s1-practice-bonds", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, (w, a, b, hide) in enumerate(BONDS):
        assert a + b == w
        vals = [str(w), str(a), str(b)]
        vals[hide] = "?"
        x = 1.4 + k * 3.25
        o += bond(x, 1.6, vals[0], vals[1], vals[2], r=0.45, dx=0.95, dy=1.3)
        o += text(x, -0.4, f"({'abcd'[k]})", "\\large")
    return scaled(o, SCALE)
