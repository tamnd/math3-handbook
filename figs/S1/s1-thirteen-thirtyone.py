"""S1, Chapter 7, fig:thirteen-thirtyone. (a) 13 is 1 bundle of ten sticks and 3 sticks. (b) 31 is 3 bundles of ten sticks and 1 stick.

Method: tens_and_ones draws the bundles and the loose sticks and checks that the sticks make 13 and 31.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

H = 1.8


ALT = ("Left, (a): one bundle of ten sticks and 3 loose sticks, with the number 13. Right, (b): 3 bundles of ten "
       "sticks and 1 loose stick, with the number 31.")


@figure("s1-thirteen-thirtyone", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    s, w1 = tens_and_ones(0, 0, 1, 3, H)
    o += s + text(w1 / 2, -0.6, "$13$", "\\huge") + text(-0.3, H + 0.3, "(a)", anchor="east")
    x2 = w1 + 2.4
    s, w2 = tens_and_ones(x2, 0, 3, 1, H)
    o += s + text(x2 + w2 / 2, -0.6, "$31$", "\\huge") + text(x2 - 0.3, H + 0.3, "(b)", anchor="east")
    return scaled(o, SCALE)
