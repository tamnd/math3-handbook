"""S1, Chapter 9, fig:add-ten-chart. Ten more on the hundred chart: from 34 down to 44, and down again to 54.

Method: the hops join the cell of n to the cell of n + 10, which is one row lower in the same column; each arrow is checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

CELL = 0.85
PATH = [34, 44, 54]


def centre(n):
    r, c = divmod(n - 1, 10)
    return (c + 0.5) * CELL, -(r + 0.5) * CELL


def tikz() -> str:
    o = hundred_chart(0, 0, CELL, fill={n: "accent!25" for n in PATH}, rows=7, size="\\normalsize")
    for a, b in zip(PATH, PATH[1:]):
        assert b == a + 10 and (a - 1) % 10 == (b - 1) % 10
        (x1, y1), (x2, y2) = centre(a), centre(b)
        o += (f"\\draw[accent,line width=1.6pt,-{{Stealth[length=5pt]}}] {pt(x1 + 0.3, y1 - 0.12)} -- {pt(x2 + 0.3, y2 + 0.12)};\n")
    return scaled(o, SCALE)
