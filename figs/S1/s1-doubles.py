"""S1, Chapter 5, fig:doubles. The doubles from 1 + 1 to 5 + 5. In each row the dark counters and the white counters are the same number, as in a mirror.

Method: row n has n dark counters to the left of a thin dashed line and n white counters to the right, placed from the line out; each side is counted and the sum is computed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

STEP = 0.66
R = 0.26
MID = 3.5


def tikz() -> str:
    o = f"\\draw[muted,line width=0.4pt,dash pattern=on 2pt off 2pt] {pt(MID, 0.45)} -- {pt(MID, -4 * 0.78 - 0.45)};\n"
    for n in range(1, 6):
        y = -(n - 1) * 0.78
        left = [(MID - 0.4 - k * STEP, y) for k in range(n)]
        right = [(MID + 0.4 + k * STEP, y) for k in range(n)]
        check_count("dark counters", len(left), n)
        check_count("white counters", len(right), n)
        for x, yy in left:
            o += counter(x, yy, R, 1)
        for x, yy in right:
            o += counter(x, yy, R, 2)
        o += text(7.4, y, f"${n} + {n} = {n + n}$", "\\Large", anchor="west")
    return scaled(o, SCALE)
