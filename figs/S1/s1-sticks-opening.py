"""S1, Chapter 8, fig:sticks-opening. (a) A heap of 34 sticks. (b) The same 34 sticks as 3 bundles of ten and 4 sticks.

Method: (a) 34 places come from scatter with a fixed seed, and each stick leans by a small fixed angle; (b) tens_and_ones draws 3 bundles and 4 sticks; both counts are checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

N = 34
H = 1.1


ALT = ("Left, (a): a heap of many loose sticks that cross each other. Right, (b): 3 bundles of ten sticks and 4 "
       "loose sticks side by side.")


@figure("s1-sticks-opening", alt=ALT)
def tikz(_canvas) -> str:
    import random
    rng = random.Random(7)
    places = scatter(N, 0.3, 0.0, 4.8, 1.5, 0.27, seed=5, gy=0.75)
    check_count("sticks in the heap", len(places), N)
    o = text(-0.2, 2.9, "(a)", anchor="east")
    for x, y in places:
        a = rng.uniform(-28, 28)
        o += f"\\begin{{scope}}[shift={{{pt(x, y)}}},rotate={f(a)}]\n" + stick(0, 0, H) + "\\end{scope}\n"
    tens, ones = divmod(N, 10)
    s, w = tens_and_ones(7.4, 0.2, tens, ones, 2.0)
    o += text(7.1, 2.9, "(b)", anchor="east") + s
    return scaled(o, SCALE)
