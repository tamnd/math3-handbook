"""S1, Chapter 5, fig:cover-sum. The game Cover the sum. Two cards, 2 and 3, and a strip from 0 to 10 where some numbers are already covered.

Method: the strip has 11 squares at equal steps; the covered numbers are listed, and the sum of the two cards is computed and must not be covered.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

A, B = 2, 3
COVERED = [4, 7, 9]
SQ = 1.05


ALT = ("Two cards, 2 and 3, with a plus sign between them. An arrow goes from the cards to the 5 on a strip of "
       "squares from 0 to 10. Counters already cover the squares of 4, 7 and 9.")


@figure("s1-cover-sum", alt=ALT)
def tikz(_canvas) -> str:
    assert A + B not in COVERED
    o = ""
    for n in range(11):
        x = n * SQ
        o += f"\\fill[white,draw=ink,{LINE}] {pt(x, 0)} rectangle {pt(x + SQ, SQ)};\n"
        o += text(x + SQ / 2, SQ / 2, f"${n}$", "\\Large")
    for n in COVERED:
        o += counter(n * SQ + SQ / 2, SQ / 2, 0.4, 1)
    o += card(3.0, 3.0, "$2$", 1.2, 1.6, "\\huge") + card(5.4, 3.0, "$3$", 1.2, 1.6, "\\huge")
    o += text(4.2, 3.0, "$+$", "\\LARGE")
    x5 = (A + B) * SQ + SQ / 2
    o += arrow(6.2, 2.6, x5 + 0.15, SQ + 0.12, "accent", "1.4pt", -25)
    return scaled(o, SCALE)
