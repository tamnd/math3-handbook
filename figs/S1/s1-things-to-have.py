"""S1, front matter (How to use this book), fig:things-to-have. Things to have at hand: counters, sticks with a band, a ten frame, a die, paper clips, and a pencil and paper.

Method: each thing is drawn by the kit at a computed place on two rows: 9 counters at fixed loose places in a dish (the code checks that no two touch and that all lie in the dish), 4 loose sticks beside one bundle() of exactly ten, an empty ten_frame(), a die() with 5 pips, three clip()s and a pencil() on a sheet.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

import math  # noqa: E402

from mhb.figlib import figure  # noqa: E402


ALT = ("Six kinds of things with their names: counters in a dish, sticks with one bundle of ten, an empty ten "
       "frame, a die, paper clips, and a pencil and paper.")


@figure("s1-things-to-have", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    # the top row: counters, sticks, ten frame
    o += dish(1.5, 1.0, 1.55, 1.0)
    spots = [(0.75, 1.25), (1.3, 1.5), (1.9, 1.35), (2.4, 1.0), (0.65, 0.68), (1.2, 0.9), (1.78, 0.82),
             (2.2, 0.45), (1.4, 0.3)]
    assert min(math.dist(a, b) for i, a in enumerate(spots) for b in spots[i + 1:]) > 0.54
    assert all(((x - 1.5) / 1.55) ** 2 + ((y - 1.0) / 1.0) ** 2 < 0.62 for x, y in spots)
    for x, y in spots:
        o += counter(x, y, 0.22)
    check_count("counters in the dish", len(spots), 9)
    o += text(1.5, -0.35, "counters", "\\large", sans=True)
    o += bundle(4.4, 0.1, 1.8)
    for k in range(4):
        o += stick(5.3 + k * 0.28, 0.1, 1.8)
    o += text(5.05, -0.35, "sticks", "\\large", sans=True)
    o += ten_frame(7.6, 0.3, 0, cell=0.62)
    o += text(7.6 + 2.5 * 0.62, -0.35, "ten frame", "\\large", sans=True)
    # the bottom row: die, paper clips, pencil and paper
    y = -2.15
    o += die(1.5, y + 0.1, 5, a=1.0)
    o += text(1.5, y - 0.95, "die", "\\large", sans=True)
    for k in range(3):
        o += clip(3.9, y + 0.65 - k * 0.48, 1.3, 0.32)
    o += text(4.55, y - 0.95, "paper clips", "\\large", sans=True)
    o += f"\\fill[white,draw=ink,{LINE}] {pt(7.3, y - 0.6)} rectangle {pt(10.7, y + 0.85)};\n"
    for k in range(3):
        o += f"\\draw[muted,{THIN}] {pt(7.55, y + 0.45 - k * 0.38)} -- {pt(10.45, y + 0.45 - k * 0.38)};\n"
    o += pencil(7.7, y - 0.15, 2.6, 0.3)
    o += text(9.0, y - 0.95, "pencil and paper", "\\large", sans=True)
    return scaled(o, SCALE)
