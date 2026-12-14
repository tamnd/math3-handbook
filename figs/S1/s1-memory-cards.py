"""S1, Chapter 4, fig:memory-cards. The game Make-ten memory. Two cards are turned up: 3 and 7 make ten, so the player keeps them.

Method: 12 cards on a grid of 4 by 3; the cards turned up show a digit and dots in rows of five, and their numbers are checked to make 10.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

UP = {(1, 0): 3, (2, 2): 7}


def tikz() -> str:
    assert sum(UP.values()) == 10
    o = ""
    W, H = 1.9, 2.4
    for c in range(4):
        for r in range(3):
            x, y = c * (W + 0.35), -r * (H + 0.3)
            if (c, r) in UP:
                n = UP[(c, r)]
                o += f"\\fill[white,draw=accent,line width=1.4pt,rounded corners=5pt] {pt(x, y)} rectangle {pt(x + W, y + H)};\n"
                o += text(x + W / 2, y + H * 0.66, str(n), "\\Huge")
                dots = [(x + W / 2 + (j % 5 - 2) * 0.3, y + 0.55 - (j // 5) * 0.32) for j in range(n)]
                check_count("dots on the card", len(dots), n)
                for dx, dy in dots:
                    o += counter(dx, dy, 0.12, 1)
            else:
                o += f"\\fill[accent!30,draw=ink,{LINE},rounded corners=5pt] {pt(x, y)} rectangle {pt(x + W, y + H)};\n"
                o += f"\\draw[white,line width=1.2pt,rounded corners=3pt] {pt(x + 0.2, y + 0.2)} rectangle {pt(x + W - 0.2, y + H - 0.2)};\n"
    return scaled(o, SCALE)
