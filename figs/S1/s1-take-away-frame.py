"""S1, Chapter 6, fig:take-away-frame. 7 counters in a ten frame, and 2 of them are taken away: 7 - 2 = 5.

Method: the frame holds 7 counters and the last 2 are crossed out (take_away_frame checks both counts); the difference in the label is computed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

N, K = 7, 2
CELL = 1.25


def tikz() -> str:
    o = take_away_frame(0.0, 0.0, N, K, CELL)
    o += text(2.5 * CELL, -0.6, f"${N} - {K} = {N - K}$", "\\Large")
    return scaled(o, SCALE)
