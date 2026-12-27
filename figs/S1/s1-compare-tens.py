"""S1, Chapter 8, fig:compare-tens. 52 and 48 as bundles and sticks. 52 has 5 tens and 48 has 4 tens, so 52 is greater.

Method: each row is drawn from divmod(n, 10); the bundle that only the first row has is framed in the accent color.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

A, B = 52, 48
H = 1.3


ALT = ("Top row: the number 52 with 5 bundles of ten and 2 loose sticks; a frame stands round the fifth bundle. "
       "Bottom row: the number 48 with 4 bundles of ten and 8 loose sticks.")


@figure("s1-compare-tens", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, n in enumerate((A, B)):
        y = -k * 2.3
        t, u = divmod(n, 10)
        s, w = tens_and_ones(1.3, y, t, u, H)
        o += s + text(0.4, y + H / 2, f"${n}$", "\\huge")
    ta, tb = A // 10, B // 10
    assert ta == tb + 1
    x5 = 1.3 + tb * (BUNDLE_W + 0.22)
    o += frame_box(x5 - 0.12, -0.15, x5 + BUNDLE_W + 0.12, H + 0.15, "accent", width="1.4pt")
    return scaled(o, SCALE)
