"""S1, Chapter 1, fig:fish-marked. Count on paper. Ben marks each fish that he counts: 5 marked, 4 still to count.

Method: fish places on a jittered grid; the first 5 get a mark, and the counts are checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


FISH, MARKED = 9, 5


SCALE = 1.4  # drawn at print size: see the width in the text


ALT = ("Nine fish in a tank. The 5 fish on the left have a line drawn across them; the 4 others have no mark.")


@figure("s1-fish-marked", alt=ALT)
def tikz(_canvas) -> str:
    o = f"\\fill[accent!6,draw=muted,line width=0.6pt,rounded corners=6pt] (-0.4,-0.4) rectangle (6.4,3.0);\n"
    places = scatter(FISH, 0.5, 0.3, 5.0, 2.0, 1.65, seed=7, gy=0.95)
    places.sort(key=lambda p: (p[0], p[1]))
    for k, (x, y) in enumerate(places):
        o += fish(x, y, 1.2, left=(k % 3 == 1))
        if k < MARKED:
            o += f"\\draw[ink,line width=1.6pt,line cap=round] {pt(x - 0.25, y - 0.3)} -- {pt(x + 0.25, y + 0.3)};\n"
    check_count("fish", len(places), FISH)
    return scaled(o, SCALE)
