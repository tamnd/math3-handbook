"""S1, milestone check, fig:s1-mile-count. (a) A messy group of 13 stars to count. (b) 4 bundles of ten sticks and 7 loose sticks: 47 sticks.

Method: the stars sit at the places that scatter() gives for n = 13 from a fixed seed, and the code counts them; the sticks come from tens_and_ones(4, 7), which counts each stick.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

STARS = 13
TENS, ONES = 4, 7


ALT = ("Left, (a): stars in three uneven rows, with 5 in the first row, 5 in the second and 3 in the third. Right, "
       "(b): 4 bundles of ten sticks and 7 loose sticks.")


@figure("s1-mile-count", alt=ALT)
def tikz(_canvas) -> str:
    places = scatter(STARS, 0.5, 0.4, 4.6, 2.2, 0.95, seed=7, gy=0.8)
    check_count("stars", len(places), STARS)
    o = "".join(star(x, y, 1.05) for x, y in places)
    o += text(2.8, -0.6, "(a)")
    s, w = tens_and_ones(6.6, 0.15, TENS, ONES, 2.4)
    o += s + text(6.6 + w / 2, -0.6, "(b)")
    return scaled(o, SCALE)
