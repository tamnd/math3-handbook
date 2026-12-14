"""S1, Chapter 4, fig:ten-towers. Eleven towers of 10 cubes. In each tower the dark part and the light part make ten: 10 and 0, 9 and 1, and so on down to 0 and 10.

Method: tower k has 10 - k dark cubes under k light cubes, for k = 0 to 10; each tower is checked to have 10 cubes.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

CUBE = 0.42


def tikz() -> str:
    o = ""
    for k in range(11):
        x = k * 0.95
        dark = 10 - k
        cubes = [block(x, j * CUBE, CUBE, "accent!70" if j < dark else "accent!12") for j in range(10)]
        check_count("cubes in the tower", len(cubes), 10)
        o += "".join(cubes)
        o += text(x + 0.25, -0.35, str(dark), "\\large")
        o += text(x + 0.25, 10 * CUBE + 0.45, str(k), "\\large")
    return scaled(o, SCALE)
