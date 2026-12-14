"""Chapter 2 exercises: a number line from 0 to 10 with three numbers hidden under boxes: 3, 6 and 9."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403


HIDDEN = [3, 6, 9]


def tikz() -> str:
    s = 0.95
    show = [n for n in range(11) if n not in HIDDEN]
    o = number_line(0, 0, 0, 10, s, labels=show, size="\\Large", tick=0.18)
    for n in HIDDEN:
        o += f"\\fill[accent!20,draw=ink,{LINE},rounded corners=2pt] {pt(n * s - 0.3, -0.85)} rectangle {pt(n * s + 0.3, -0.3)};\n"
        o += text(n * s, -0.575, "?", "\\Large")
    return o
