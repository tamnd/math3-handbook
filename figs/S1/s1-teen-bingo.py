"""S1, Chapter 7, fig:teen-bingo. The game Teen bingo: two boards of six numbers, and the cards 7 and 6 that cover 13.

Method: each board has six different numbers from 11 to 18; the two cards are added in the code, and the sum is the number with a counter on Lan's board.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

LAN = [11, 13, 14, 16, 17, 18]
BEN = [11, 12, 13, 15, 16, 18]
C1, C2 = 7, 6
SQ = 1.0


def board(x, y, nums, cover):
    o = ""
    for k, n in enumerate(nums):
        r, c = divmod(k, 3)
        cx, cy = x + c * SQ, y - r * SQ
        o += f"\\fill[white,draw=ink,{LINE}] {pt(cx, cy)} rectangle {pt(cx + SQ, cy + SQ)};\n"
        if n in cover:
            o += f"\\fill[accent!35,draw=accent,line width=1.2pt] {pt(cx + SQ / 2, cy + SQ / 2)} circle (0.4);\n"
        o += text(cx + SQ / 2, cy + SQ / 2, f"${n}$", "\\Large")
    return o


ALT = ("Two cards, 7 and 6, with a plus sign between them and an arrow to the number 13 on Lan's board. Lan's "
       "board has 11, 13, 14, 16, 17 and 18, with counters on 13 and 16. Ben's board has 11, 12, 13, 15, 16 and "
       "18, with a counter on 11.")


@figure("s1-teen-bingo", alt=ALT)
def tikz(_canvas) -> str:
    assert len(set(LAN)) == 6 and len(set(BEN)) == 6 and all(11 <= n <= 18 for n in LAN + BEN)
    s = C1 + C2
    assert s in LAN
    o = board(0, 0, LAN, {s, 16}) + text(1.5, -1.4, "Lan", sans=True)
    o += board(5.4, 0, BEN, {11}) + text(6.9, -1.4, "Ben", sans=True)
    o += card(1.2, 3.0, f"${C1}$", 0.9, 1.2, "\\huge") + card(2.7, 3.0, f"${C2}$", 0.9, 1.2, "\\huge")
    o += text(1.95, 3.0, "$+$", "\\Large")
    o += arrow(1.95, 2.3, 1.5, 1.45, "accent", "1.4pt")
    return scaled(o, SCALE)
