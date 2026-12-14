"""Chapter 2: a frog starts at 0 and makes 4 jumps of one step. It lands on 4."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403


JUMPS = 4


def tikz() -> str:
    s = 0.95
    o = number_line(0, 0, 0, 10, s, size="\\Large", tick=0.18)
    for k in range(JUMPS):
        o += hop(k * s, (k + 1) * s, 0.0, h=0.75, label=str(k + 1), size="\\small")
    o += frog(JUMPS * s, 0.2, 1.1)
    return o
