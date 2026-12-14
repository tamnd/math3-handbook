"""S1, Chapter 11, fig:line-up-ends. (a) The ends do not line up, so we cannot tell. (b) The left ends line up: the middle pencil is the longest.

Method: the same three pencils are drawn twice: in (b) all left ends sit on one dashed line, so the right ends show the order of the lengths.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

PENCILS = [(2.4, 5.0, "accent!25"), (0.0, 6.4, "accent!45"), (4.6, 4.2, "accent!70")]


def tikz() -> str:
    o = ""
    for k, (x0, n, fill) in enumerate(PENCILS):
        o += pencil(x0 * 0.55, -k * 0.7, n * 0.75, 0.34, fill)
    o += text(-0.4, 0.4, "(a)", anchor="east")
    X = 7.6
    o += f"\\draw[muted,{THIN},dash pattern=on 3pt off 2pt] {pt(X - 0.12, 0.45)} -- {pt(X - 0.12, -1.85)};\n"
    for k, (x0, n, fill) in enumerate(PENCILS):
        o += pencil(X, -k * 0.7, n * 0.75, 0.34, fill)
    o += text(X - 0.55, 0.4, "(b)", anchor="east")
    return scaled(o, SCALE)
