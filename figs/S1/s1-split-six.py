"""S1, Chapter 4, fig:split-six. All the ways to break 6 into two parts. Each row has 6 counters; the dark part goes down by one and the white part goes up by one.

Method: row k has 6 - k dark counters and k white counters, for k = 0 to 6; each row is checked to have 6.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

N = 6


def tikz() -> str:
    o = ""
    for k in range(N + 1):
        y = -k * 0.72
        dark, white = N - k, k
        places = [(0.4 + j * 0.66, y) for j in range(N)]
        check_count("counters in the row", dark + white, N)
        for j, (x, yy) in enumerate(places):
            o += counter(x, yy, 0.26, 1 if j < dark else 2)
        o += text(4.9, y, f"${dark}$ and ${white}$", "\\Large", anchor="west")
    return scaled(o, SCALE)
