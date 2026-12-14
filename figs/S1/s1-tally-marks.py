"""Chapter 1: tally marks for 1 to 10. The fifth mark crosses the first four."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403



def tikz() -> str:
    o = ""
    for n in range(1, 11):
        r, c = divmod(n - 1, 5)
        x, y = c * 2.0, -r * 1.7
        w = tally_width(n)
        o += tally(x + 0.8 - w / 2, y, n)
        o += text(x + 0.8, y - 0.35, str(n), "\\Large")
    return o
