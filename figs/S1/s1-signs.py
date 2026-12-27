"""S1, Chapter 3, fig:signs. The three signs. 7 > 4: seven is greater than four. 3 < 6: three is less than six. 5 = 5: five is equal to five.

Method: each row has two ten frames filled from the two numbers (the kit checks them), and the sign is chosen by comparing the numbers, not typed by hand.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

ROWS = [(7, 4), (3, 6), (5, 5)]
CELL = 0.55


def sign(a: int, b: int) -> str:
    return ">" if a > b else "<" if a < b else "="


ALT = ("Three pairs of ten frames with a sign between them. 7 counters and 4 counters with the sign for greater "
       "than. 3 counters and 6 counters with the sign for less than. 5 counters and 5 counters with the sign for "
       "equal. Beside each pair the same is written with digits.")


@figure("s1-signs", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, (a, b) in enumerate(ROWS):
        y = -k * 1.9
        o += ten_frame(0.0, y, a, 0, CELL)
        o += ten_frame(4.6, y, b, 0, CELL)
        o += text(3.7, y + CELL, f"${sign(a, b)}$", "\\Huge")
        o += text(9.3, y + CELL, f"${a} {sign(a, b)} {b}$", "\\LARGE", anchor="west")
    return scaled(o, SCALE)
