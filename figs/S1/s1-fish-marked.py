"""Chapter 1: count on paper. Ben marks each fish that he counts: 5 marked, 4 still to count."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403


FISH, MARKED = 9, 5


def tikz() -> str:
    o = f"\\fill[accent!6,draw=muted,line width=0.6pt,rounded corners=6pt] (-0.4,-0.4) rectangle (6.4,3.0);\n"
    places = scatter(FISH, 0.5, 0.3, 5.0, 2.0, 1.65, seed=7, gy=0.95)
    places.sort(key=lambda p: (p[0], p[1]))
    for k, (x, y) in enumerate(places):
        o += fish(x, y, 1.2, left=(k % 3 == 1))
        if k < MARKED:
            o += f"\\draw[ink,line width=1.6pt,line cap=round] {pt(x - 0.25, y - 0.3)} -- {pt(x + 0.25, y + 0.3)};\n"
    check_count("fish", len(places), FISH)
    return o
