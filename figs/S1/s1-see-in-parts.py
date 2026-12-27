"""S1, Chapter 1, fig:see-in-parts. See a group in parts. 6 is two rows of three, 7 is five and two, 8 is four and four.

Method: each card is listed as its parts, and the sum of the parts is checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402



SCALE = 1.3  # drawn at print size: see the width in the text


def card_of(x0: float, groups: list[list[tuple[float, float]]], label: str) -> str:
    o = f"\\fill[white,draw=ink,{LINE},rounded corners=5pt] {pt(x0, 0)} rectangle {pt(x0 + 2.6, 2.2)};\n"
    for g, pts in enumerate(groups):
        for x, y in pts:
            o += counter(x0 + x, y, 0.22, 1 if g == 0 else 2)
    o += text(x0 + 1.3, -0.45, label, "\\Large")
    return o


ALT = ("Three cards with dark dots and ringed white dots. The card of 6 has a row of 3 dark dots above a row of 3 "
       "white dots. The card of 7 has 5 dark dots placed as on a die and 2 white dots beside them. The card of 8 "
       "has a square of 4 dark dots beside a square of 4 white dots.")


@figure("s1-see-in-parts", alt=ALT)
def tikz(_canvas) -> str:
    six = [[(0.6 + k * 0.7, 1.5) for k in range(3)], [(0.6 + k * 0.7, 0.7) for k in range(3)]]
    seven = [[(0.5, 1.7), (1.3, 1.7), (0.9, 1.1), (0.5, 0.5), (1.3, 0.5)], [(2.05, 1.4), (2.05, 0.8)]]
    eight = [[(0.45, 1.6), (1.0, 1.6), (0.45, 0.6), (1.0, 0.6)], [(1.6, 1.6), (2.15, 1.6), (1.6, 0.6), (2.15, 0.6)]]
    for g, n in ((six, 6), (seven, 7), (eight, 8)):
        check_count("dots", sum(len(p) for p in g), n)
    return scaled(card_of(0, six, "6") + card_of(3.2, seven, "7") + card_of(6.4, eight, "8"), SCALE)
