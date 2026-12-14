"""S1, Chapter 3, fig:practice-match. Three pairs of rows to compare: (a) 6 and 4, (b) 5 and 5, (c) 3 and 7.

Method: each row is a row of counters from its number (counter_row checks it); the row with fewer counters is spread out, so length does not give the answer.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

PAIRS = [(6, 4), (5, 5), (3, 7)]


def tikz() -> str:
    o = ""
    for k, (a, b) in enumerate(PAIRS):
        y = -k * 1.7
        sa = 0.62 if a >= b else 0.62 * (b - 1) / max(a - 1, 1)
        sb = 0.62 if b >= a else 0.62 * (a - 1) / max(b - 1, 1)
        if a == b:
            sa, sb = 0.62, 0.95
        ca, _ = counter_row(a, 1.0, y + 0.55, sa, 0.24, 1)
        cb, _ = counter_row(b, 1.0, y - 0.15, sb, 0.24, 2)
        o += text(0.0, y + 0.2, f"({'abc'[k]})", "\\large") + ca + cb
    return scaled(o, SCALE)
