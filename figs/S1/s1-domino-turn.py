"""S1, Chapter 5, fig:domino-turn. A domino with 2 and 5, and the same domino turned round: 5 and 2. The number of pips does not change.

Method: the second domino has the two halves of the first in the other order (the kit checks the pips of each half); both sums are computed and must agree.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

A, B = 2, 5
S = 1.4


ALT = ("A domino with 2 pips on the left half and 5 on the right half, and under it 2 plus 5 equals 7. An arrow "
       "leads to the domino turned round, with 5 pips on the left and 2 on the right, and under it 5 plus 2 equals "
       "7.")


@figure("s1-domino-turn", alt=ALT)
def tikz(_canvas) -> str:
    assert A + B == B + A
    o = domino(1.4, 0.0, A, B, S) + domino(7.6, 0.0, B, A, S)
    o += arrow(3.3, 0.3, 5.7, 0.3, "accent", "1.2pt", 30)
    o += text(1.4, -1.15, f"${A} + {B} = {A + B}$", "\\Large")
    o += text(7.6, -1.15, f"${B} + {A} = {B + A}$", "\\Large")
    return scaled(o, SCALE)
