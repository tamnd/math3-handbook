"""S1, Chapter 7, fig:practice-teen-sums. Three sums to find by making ten, (a) to (c): 9 + 4, 7 + 6 and 8 + 7.

Method: each panel has a frame with the first number and a frame with the second number; ten_frame checks the counts.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

SUMS = [(9, 4), (7, 6), (8, 7)]
CELL = 0.55
PITCH = 4.3


def tikz() -> str:
    o = ""
    for k, (a, b) in enumerate(SUMS):
        x = k * PITCH
        o += ten_frame(x, 1.5, a, 0, CELL) + ten_frame(x, 0, 0, b, CELL)
        o += text(x + 2.5 * CELL, -0.5, f"({'abc'[k]})  ${a} + {b}$", "\\large")
    return scaled(o, SCALE)
