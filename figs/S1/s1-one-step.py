"""Chapter 2: from 6, one more is one step to the right (7); one less is one step to the left (5)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403



def tikz() -> str:
    s = 0.95
    o = number_line(0, 0, 0, 10, s, size="\\Large", tick=0.18, highlight=[6])
    o += hop(6 * s, 7 * s, 0, h=0.8)
    o += hop(6 * s, 5 * s, 0, h=0.8)
    o += text(7 * s + 0.1, 0.75, "one more", "\\large", anchor="west")
    o += text(5 * s - 0.1, 0.75, "one less", "\\large", anchor="east")
    return o
