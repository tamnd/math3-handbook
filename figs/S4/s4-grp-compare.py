"""S4, Chapter 2, fig:s4-grp-compare. 346 012 and 345 678 in one place value chart, one under the other. Both have six
digits. Going from the left, the hundred thousands (3 and 3) and the ten thousands (4 and 4) are the same; the
thousands (6 and 5) are the first place that differs, so 346 012 is greater.

Method: the code lines up the digits and finds the first index where they differ (2); the tinted cells are the equal
places, and the cells of that index are shaded. The code checks the answer with Python's own comparison.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import FILL, LIGHT, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

A, B = 346012, 345678
SA, SB = str(A), str(B)
assert len(SA) == len(SB) == 6
FIRST = next(i for i in range(6) if SA[i] != SB[i])
assert FIRST == 2 and (SA[FIRST] > SB[FIRST]) == (A > B) and A > B
HEADS = ["H", "T", "O"] * 2
CW, CH, GAP = 1.0, 0.8, 0.35


def xs():
    out, x = [], 0.0
    for i in range(6):
        if i == 3:
            x += GAP
        out.append(x)
        x += CW
    return out


@figure("s4-grp-compare", size=(FULL, 2.1), alt="A place value chart with 346 012 over 345 678. The first two places hold the same digits. The thousands place holds 6 and 5, and it is shaded: this is where the numbers first differ.")
def compare(c):
    kid(c)
    X = xs()
    top = 2 * CH
    for j, name in enumerate(("thousands", "ones")):
        x0, x1 = X[3 * j], X[3 * j + 2] + CW
        rect(c, x0, top + 0.5, x1, top + 1.0, fill=LIGHT)
        c.text(((x0 + x1) / 2, top + 0.75), name, size="normalsize")
    for i in range(6):
        rect(c, X[i], top, X[i] + CW, top + 0.5, fill="white", width=0.5)
        c.text((X[i] + CW / 2, top + 0.25), HEADS[i], size="normalsize")
        for r, s in enumerate((SA, SB)):
            y = CH * (1 - r)
            fill = FILL if i == FIRST else (LIGHT if i < FIRST else "white")
            rect(c, X[i], y, X[i] + CW, y + CH, fill=fill, width=0.5)
            c.label((X[i] + CW / 2, y + CH / 2), s[i], pos="center", size="Large")
    x = X[5] + CW + 0.5
    c.text((x, CH * 1.5), "Lan", pos="right", size="large")
    c.text((x, CH * 0.5), "Ben", pos="right", size="large")
    c.arrow((X[FIRST] + CW / 2, -0.15), (X[FIRST] + CW / 2, -0.75), color="accent", width=1.0)
    c.label((X[FIRST] + CW / 2, -0.8), "6 > 5", pos="below", size="large", color="accent", gap=1.0)
