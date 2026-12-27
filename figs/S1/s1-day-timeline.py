"""S1, Chapter 11, fig:day-timeline. Lan's day, from earlier to later: she wakes up at 7, goes to school at 8, eats lunch at 12, plays at 4 and goes to bed at 8.

Method: the clocks sit along a line in the order of the day; each clock is drawn by the kit from its hour, and the code checks that the hours of the day go up from left to right (12 to 20 on a 24-hour count).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

EVENTS = [(7, "wake up"), (8, "school"), (12, "lunch"), (16, "play"), (20, "bed")]


ALT = ("A line with an arrow from earlier to later, and five clocks above it: wake up at 7 o'clock, school at 8, "
       "lunch at 12, play at 4 and bed at 8.")


@figure("s1-day-timeline", alt=ALT)
def tikz(_canvas) -> str:
    hours = [h for h, _ in EVENTS]
    assert hours == sorted(hours)
    o = f"\\draw[ink,line width=1pt,-{{Stealth[length=6pt]}}] {pt(-0.1, 0)} -- {pt(12.8, 0)};\n"
    for k, (h, s) in enumerate(EVENTS):
        x = 1.05 + k * 2.65
        o += clock(x, 1.45, h % 12, 0, r=1.0, numbers=True, size="\\scriptsize")
        o += f"\\fill[accent] {pt(x, 0)} circle (0.09);\n"
        o += text(x, -0.4, s, "\\normalsize", sans=True)
    o += text(0.2, -1.0, "earlier", "\\normalsize", sans=True) + text(12.1, -1.0, "later", "\\normalsize", sans=True)
    return scaled(o, SCALE)
