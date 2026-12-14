"""S1, Chapter 1, fig:tally-cars. Ben makes one tally mark for each car that goes past: 8 cars, 8 marks.

Method: the cars sit on a grid of two rows of four; the tally strokes come from tally_strokes, which checks that
there are 8 of them; the number of cars is checked too. Panel (a) shows the cars, panel (b) the marks.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403


CARS = 8
SCALE = 1.1  # drawn at print size: see the width in the text


def tikz() -> str:
    places = [(0.85 + c * 1.9, 1.75 - r * 1.35) for r in range(2) for c in range(4)]
    check_count("cars", len(places), CARS)
    o = ""
    for y in (1.43, 0.08):
        o += f"\\draw[muted,line width=0.6pt] {pt(-0.1, y)} -- {pt(7.4, y)};\n"
    for x, y in places:
        o += car(x, y, 1.4)
    o += text(3.65, -0.45, "(a) the cars", "\\large")
    gap, h = 0.3, 1.5
    w = tally_width(CARS, gap)
    x0 = 8.3
    o += tally(x0, 0.35, CARS, h=h, gap=gap, width=2.4)
    o += text(x0 + w / 2, -0.45, "(b) the marks", "\\large")
    return scaled(o, SCALE)
