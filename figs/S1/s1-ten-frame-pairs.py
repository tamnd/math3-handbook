"""S1, Chapter 4, fig:ten-frame-pairs. Ten frames for the ten pairs. Dark counters fill the frame from the start, white counters fill the empty places.

Method: frame k has 10 - k dark and k white counters, for k = 1 to 5; the kit fills the top row first and checks the counters, and the two parts are checked to make 10.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

CELL = 0.48
PITCH = 2.7  # frame width 5 * CELL = 2.4, so the gap is 0.3


ALT = ("Five full ten frames with dark and then white counters: 9 and 1, 8 and 2, 7 and 3, 6 and 4, 5 and 5.")


@figure("s1-ten-frame-pairs", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k in range(1, 6):
        a, b = 10 - k, k
        assert a + b == 10
        x = (k - 1) * PITCH
        o += ten_frame(x, 0.0, a, b, CELL)
        o += text(x + 2.5 * CELL, -0.4, f"${a}$ and ${b}$", "\\large")
    return scaled(o, SCALE)
