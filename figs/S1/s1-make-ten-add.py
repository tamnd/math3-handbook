"""S1, Chapter 7, fig:make-ten-add. 8 + 5 by making ten. (a) 8 counters and 5 counters. (b) 2 of the 5 move into the first frame: 10 and 3.

Method: the first frame holds 8 dark counters; 10 - 8 = 2 white counters move into it and 5 - 2 = 3 stay; both panels are counted and hold 13.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

A, B = 8, 5
CELL = 0.62
MOVE = 10 - A


ALT = ("Left, (a): a ten frame with 8 dark counters above a ten frame with 5 white counters, and under them 8 plus "
       "5. An arrow with the number 2 leads to the right, (b): the first frame is full, with 8 dark and 2 white "
       "counters, the second holds 3 white counters, and under them 10 plus 3 equals 13.")


@figure("s1-make-ten-add", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for i, (top_w, low_w) in enumerate(((0, B), (MOVE, B - MOVE))):
        x0 = i * 5.6
        o += ten_frame(x0, 1.7, A, top_w, CELL) + ten_frame(x0, 0, 0, low_w, CELL)
        check_count("counters in the panel", A + top_w + low_w, A + B)
        o += text(x0 - 0.3, 3.2, f"({'ab'[i]})", anchor="east")
    o += text(1.55, -0.55, f"${A} + {B}$", "\\Large")
    o += text(5.6 + 1.55, -0.55, f"$10 + {B - MOVE} = {A + B}$", "\\Large")
    o += arrow(3.6, 1.65, 5.1, 2.6, "accent", "1.4pt", 20)
    o += text(4.3, 2.75, f"${MOVE}$", "\\Large", color="accent")
    return scaled(o, SCALE)
