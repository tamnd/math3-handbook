"""S1, Chapter 9, fig:race-to-100. The game Race to 100: Ben has 4 bundles and 7 sticks, rolls 5, and makes a new bundle: 52.

Method: 47 + 5 is drawn as 4 bundles and 7 + 5 = 12 sticks; 10 of the sticks become a bundle, so the result is drawn from divmod(52, 10); the die shows 5.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

START, ROLL = 47, 5
H = 1.5


ALT = ("Left: 4 bundles of ten sticks and 7 loose sticks, with the number 47, and a die that shows 5. An arrow "
       "leads to the right: 5 bundles and 2 loose sticks, with the number 52.")


@figure("s1-race-to-100", alt=ALT)
def tikz(_canvas) -> str:
    t, u = divmod(START, 10)
    s, w = tens_and_ones(0, 0, t, u, H, gap=0.14)
    o = s + text(w / 2, -0.55, f"${START}$", "\\huge")
    o += die(w + 0.75, H / 2, ROLL, 0.85)
    t2, u2 = divmod(START + ROLL, 10)
    assert t2 == t + 1
    x2 = w + 2.1
    o += arrow(w + 1.3, H / 2, x2 - 0.15, H / 2, "accent", "1.4pt")
    s, w2 = tens_and_ones(x2, 0, t2, u2, H, gap=0.14)
    o += s + text(x2 + w2 / 2, -0.55, f"${START + ROLL}$", "\\huge")
    return scaled(o, SCALE)
