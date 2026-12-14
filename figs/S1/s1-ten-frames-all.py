"""Chapter 2: the ten frames for 1 to 10."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403



def tikz() -> str:
    o = ""
    for n in range(1, 11):
        r, c = divmod(n - 1, 5)
        x, y = c * 2.6, -r * 1.9
        o += ten_frame(x, y, n, 0, cell=0.42)
        o += text(x + 1.05, y - 0.35, str(n), "\\Large")
    return o
