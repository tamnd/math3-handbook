"""Chapter 1: four cars counted; the last word is four."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403


WORDS = ["one", "two", "three", "four"]


def tikz() -> str:
    o = f"\\draw[muted,line width=1pt] (-0.4,-0.1) -- (7.0,-0.1);\n"
    for k, w in enumerate(WORDS):
        x = 0.6 + k * 1.75
        o += car(x, 0.12, 1.25)
        if k == len(WORDS) - 1:
            o += f"\\draw[ink,line width=1pt,rounded corners=5pt] {pt(x - 0.6, 1.15)} rectangle {pt(x + 0.6, 1.75)};\n"
        o += text(x, 1.45, w, "\\large")
    o += text(7.9, 0.5, "4 cars", "\\LARGE")
    check_count("cars", len(WORDS), 4)
    return o
