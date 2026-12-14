"""Chapter 1 exercises: dice faces and tally marks to read. (a) 4 (b) 6 (c) 7 (d) 9 (e) 5."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403



def tikz() -> str:
    o = ""
    o += text(-0.2, 0.9, "(a)", anchor="west") + die(1.3, 0.3, 4, 1.0)
    o += text(2.3, 0.9, "(b)", anchor="west") + die(3.8, 0.3, 6, 1.0)
    for k, (lab, n) in enumerate((("(c)", 7), ("(d)", 9), ("(e)", 5))):
        x = 5.0 + k * 2.4
        o += text(x - 0.1, 0.9, lab, anchor="west") + tally(x + 0.55, 0.0, n)
    return o
