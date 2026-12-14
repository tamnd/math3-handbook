"""S1, Chapter 1, fig:dice-faces. The six faces of a die.

Method: the pips of a face come from a table by number; the kit checks each face.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403



SCALE = 1.4  # drawn at print size: see the width in the text


def tikz() -> str:
    o = ""
    for n in range(1, 7):
        x = (n - 1) * 1.5
        o += die(x, 0, n, 1.1)
        o += text(x, -0.9, str(n), "\\Large")
    return scaled(o, SCALE)
