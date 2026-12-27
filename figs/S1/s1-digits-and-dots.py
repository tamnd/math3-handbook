"""S1, Chapter 2, fig:digits-and-dots. The numbers 0 to 10, each as a digit or two and as a group of dots (rows of five).

Method: each card draws n dots in rows of five, and the count is checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402



SCALE = 1.05  # drawn at print size: see the width in the text
PITCH, W, H = 2.05, 1.85, 2.3


def dots(x: float, y: float, n: int) -> str:
    """n dots in rows of five, the first row full before the second starts."""
    places = [(x + (c - 2) * 0.33, y - r * 0.36) for r, c in (divmod(k, 5) for k in range(n))]
    check_count("dots", len(places), n)
    return "".join(counter(px, py, 0.13, 1) for px, py in places)


ALT = ("Eleven cards in two rows, for the numbers from 0 to 10. Each card has the number and that many dots, in "
       "rows of five; the card of 0 has no dots.")


@figure("s1-digits-and-dots", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for n in range(11):
        r, c = divmod(n, 6)
        x, y = c * PITCH + (PITCH / 2 if r else 0), -r * (H + 0.25)
        o += f"\\fill[white,draw=ink,{LINE},rounded corners=4pt] {pt(x - W / 2, y - H / 2)} rectangle {pt(x + W / 2, y + H / 2)};\n"
        o += text(x, y + 0.5, str(n), "\\Huge")
        o += dots(x, y - 0.35, n)
    return scaled(o, SCALE)
