"""S1, Chapter 1, fig:practice-dots-tallies. Dice faces and tally marks to read. (a) 4 (b) 6 (c) 7 (d) 9 (e) 5.

Method: die pips and tally strokes come from their number, and the kit checks each count.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402



SCALE = 1.05  # drawn at print size: see the width in the text
GAP, H = 0.25, 1.1


ALT = ("Two dice and three groups of tally marks. (a) A die with one pip in each corner. (b) A die with two "
       "columns of three pips. (c) Four upright marks with a fifth mark across them, then 2 more marks. (d) Four "
       "upright marks with a fifth mark across them, then 4 more marks. (e) Four upright marks with a fifth mark "
       "across them.")


@figure("s1-practice-dots-tallies", alt=ALT)
def tikz(_canvas) -> str:
    items = [("(a)", "die", 4), ("(b)", "die", 6), ("(c)", "tally", 7), ("(d)", "tally", 9), ("(e)", "tally", 5)]
    o, x = "", 0.0
    for lab, kind, n in items:
        w = 1.4 if kind == "die" else tally_width(n, GAP) + GAP
        if kind == "die":
            o += die(x + w / 2, 0.55, n, 1.4)
        else:
            o += tally(x + GAP * 0.6, 0.0, n, h=H, gap=GAP, width=2.0)
        o += text(x + w / 2, -0.55, lab, "\\large")
        x += w + 0.95
    return scaled(o, SCALE)
