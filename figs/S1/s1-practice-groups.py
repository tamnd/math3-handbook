"""S1, Chapter 1, fig:practice-groups. Four groups to count. (a) 5 flowers (b) 8 balloons (c) 10 stars (d) 6 cookies.

Method: each group is placed on a jittered grid (scatter) from its number, and the count is checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


COUNTS = {"a": 5, "b": 8, "c": 10, "d": 6}


SCALE = 1.45  # drawn at print size: see the width in the text


ALT = ("Four boxes with things to count. (a) Flowers in two rows, 3 above and 2 below. (b) Balloons in two rows, 5 "
       "above and 3 below. (c) Stars in three rows, 3, 4 and 3. (d) Cookies: 3 in a row at the top, 2 below on the "
       "left and 1 on the right.")


@figure("s1-practice-groups", alt=ALT)
def tikz(_canvas) -> str:
    o = panel(0, 0, 4.2, 3, "(a)") + panel(4.5, 0, 8.7, 3, "(b)") + panel(0, -3.3, 4.2, -0.3, "(c)")
    o += panel(4.5, -3.3, 8.7, -0.3, "(d)")
    fl = [(0.9 + k * 0.7, 1.9 - (k % 2) * 0.35) for k in range(5)]
    for x, y in fl:
        o += flower(x, y, 1.0)
    ba = scatter(8, 5.3, 1.1, 3.0, 1.3, 0.75, seed=11, gy=1.25)
    for x, y in ba:
        o += balloon(x, y, 0.75)
    st = scatter(10, 0.8, -2.85, 3.0, 1.85, 0.75, seed=5, gy=0.85)
    for x, y in st:
        o += star(x, y, 1.0)
    co = scatter(6, 5.5, -2.75, 2.8, 1.75, 0.8, seed=2)
    for x, y in co:
        o += cookie(x, y, 1.1)
    for name, got in (("a", len(fl)), ("b", len(ba)), ("c", len(st)), ("d", len(co))):
        check_count(name, got, COUNTS[name])
    return scaled(o, SCALE)
