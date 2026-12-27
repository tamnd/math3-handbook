"""S1, Chapter 5, fig:count-on-dice. (a) Two dice: 5 and 3. (b) Count on: keep the 5 in your head, as under a cup, and count the 3 pips on: 6, 7, 8.

Method: the dice faces are drawn from their numbers (the kit checks the pips); in (b) the counters after the cup are numbered from the first number on, so the last label is the sum.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

A, B = 5, 3


ALT = ("Left, (a): two dice with a plus sign between them, one with 5 pips and one with 3 pips. Right, (b): a cup "
       "turned over with the number 5 on it, and beside it 3 white counters with the numbers 6, 7 and 8 above "
       "them.")


@figure("s1-count-on-dice", alt=ALT)
def tikz(_canvas) -> str:
    o = die(0.9, 1.0, A, 1.6) + die(3.5, 1.0, B, 1.6)
    o += text(2.2, 1.0, "$+$", "\\LARGE")
    o += text(2.2, -0.6, "(a)", "\\large")
    cx = 6.4
    o += f"\\fill[accent!35,draw=ink,{LINE},line join=round] {pt(cx - 1.0, 0.25)} -- {pt(cx + 1.0, 0.25)} -- {pt(cx + 0.75, 1.75)} -- {pt(cx - 0.75, 1.75)} -- cycle;\n"
    o += text(cx, 1.0, f"${A}$", "\\huge")
    code, places = counter_row(B, 8.2, 0.55, 1.05, 0.33, 2)
    o += code
    for k, (x, y) in enumerate(places):
        o += text(x, y + 0.85, f"${A + k + 1}$", "\\Large")
    o += f"\\draw[muted,line width=0.6pt] (5.1,0.22) -- (10.8,0.22);\n"
    o += text(8.0, -0.6, "(b)", "\\large")
    return scaled(o, SCALE)
