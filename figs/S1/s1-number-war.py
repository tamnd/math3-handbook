"""S1, Chapter 3, fig:number-war. A turn of the game Number war: Lan's card shows 7 and Ben's card shows 5. Lan's card has more.

Method: each card holds a ten frame filled from its number (the kit checks it) and the digit.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

def war_card(x: float, n: int, name: str) -> str:
    o = f"\\fill[white,draw=ink,{LINE},rounded corners=6pt] {pt(x, 0)} rectangle {pt(x + 3.6, 4.2)};\n"
    o += text(x + 1.8, 3.2, str(n), "\\Huge")
    o += ten_frame(x + 0.3, 0.55, n, 0, cell=0.6)
    o += text(x + 1.8, -0.4, name, "\\large")
    return o


ALT = ("Two cards. Lan's card has the number 7 and a ten frame with 7 counters. Ben's card has the number 5 and a "
       "ten frame with 5 counters.")


@figure("s1-number-war", alt=ALT)
def tikz(_canvas) -> str:
    return scaled(war_card(0.0, 7, "Lan") + war_card(5.2, 5, "Ben"), SCALE)
