"""Chapter 1: the six faces of a die."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403



def tikz() -> str:
    o = ""
    for n in range(1, 7):
        x = (n - 1) * 1.5
        o += die(x, 0, n, 1.1)
        o += text(x, -0.9, str(n), "\\Large")
    return o
