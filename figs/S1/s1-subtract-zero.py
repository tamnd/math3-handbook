"""S1, Chapter 6, fig:subtract-zero. (a) 5 apples and none taken away: 5 - 0 = 5. (b) 5 apples and all taken away: 5 - 5 = 0.

Method: both rows have 5 apples at equal steps; in (a) no apple is crossed, in (b) every apple is crossed; the crosses are counted and the results computed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

N = 5
STEP = 0.95


def tikz() -> str:
    o = ""
    for i, k in enumerate((0, N)):
        x0 = i * 6.4
        places = [(x0 + j * STEP, 0.0) for j in range(N)]
        check_count("apples", len(places), N)
        for x, y in places:
            o += apple(x, y, 1.1)
        crossed = places[N - k:] if k else []
        check_count("apples taken away", len(crossed), k)
        for x, y in crossed:
            o += cross(x, y, 0.36)
        o += text(x0 + 2 * STEP, -1.0, f"${N} - {k} = {N - k}$", "\\Large")
        o += text(x0 + 2 * STEP, -1.85, f"({'ab'[i]})", "\\large")
    return scaled(o, SCALE)
