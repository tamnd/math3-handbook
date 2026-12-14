"""Chapter 2: the numbers 0 to 10, each as a digit or two and as a group of dots (rows of five)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403



def dots(x: float, y: float, n: int) -> str:
    o = ""
    for k in range(n):
        r, c = divmod(k, 5)
        o += counter(x + (c - 2) * 0.24, y - r * 0.26, 0.09, 1)
    return o


def tikz() -> str:
    o = ""
    for n in range(11):
        r, c = divmod(n, 6)
        x, y = c * 1.65 + (0.8 if r else 0), -r * 2.2
        o += f"\\fill[white,draw=ink,{LINE},rounded corners=4pt] {pt(x - 0.72, y - 0.95)} rectangle {pt(x + 0.72, y + 1.0)};\n"
        o += text(x, y + 0.45, str(n), "\\huge")
        o += dots(x, y - 0.3, n)
    return o
