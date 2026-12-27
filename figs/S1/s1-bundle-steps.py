"""S1, Chapter 8, fig:bundle-steps. (a) Ten loose sticks are ten ones. (b) A band holds them together as one ten.

Method: (a) ten sticks in a row, counted; (b) the bundle helper draws exactly ten sticks with a band.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

H = 2.0


ALT = ("Left, (a): ten loose sticks side by side, with the words 10 ones. An arrow leads to the right, (b): the "
       "same ten sticks held together by a dark band, with the words 1 ten.")


@figure("s1-bundle-steps", alt=ALT)
def tikz(_canvas) -> str:
    xs = [k * 0.32 for k in range(10)]
    check_count("loose sticks", len(xs), 10)
    o = "".join(stick(x, 0, H) for x in xs)
    o += text(1.45, -0.5, "10 ones", "\\Large", sans=True) + text(-0.3, H + 0.3, "(a)", anchor="east")
    o += arrow(3.6, H / 2, 5.0, H / 2, "accent", "1.4pt")
    o += bundle(6.2, 0, H) + text(6.2, -0.5, "1 ten", "\\Large", sans=True) + text(5.4, H + 0.3, "(b)", anchor="east")
    return scaled(o, SCALE)
