"""S1, Chapter 6, fig:count-up. Two ways to find 9 - 7. (a) Count back 7 from 9: seven jumps. (b) Count up from 7 to 9: two jumps.

Method: (a) has one jump to the left for each unit of 7, from 9; (b) has one jump to the right for each step from 7 to 9; both end points are computed and agree on the answer 2.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

A, B = 9, 7
STEP = 1.1


ALT = ("Two number lines from 0 to 10. Top, (a): seven jumps of one step go to the left from 9 to 2. Bottom, (b): "
       "two jumps of one step go to the right from 7 to 9.")


@figure("s1-count-up", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    # (a) count back B from A
    o += text(-0.9, 0.5, "(a)", "\\large")
    o += number_line(0.0, 0.0, 0, 10, STEP, size="\\large", highlight=(A, A - B))
    back = [(A - k, A - k - 1) for k in range(B)]
    check_count("jumps back", len(back), B)
    for k, (p, q) in enumerate(back):
        o += hop(nl_x(0.0, 0, p, STEP), nl_x(0.0, 0, q, STEP), 0.1, 0.7, str(k + 1), size="\\normalsize")
    # (b) count up from B to A
    y = -2.5
    o += text(-0.9, y + 0.5, "(b)", "\\large")
    o += number_line(0.0, y, 0, 10, STEP, size="\\large", highlight=(B, A))
    up = [(n, n + 1) for n in range(B, A)]
    for k, (p, q) in enumerate(up):
        o += hop(nl_x(0.0, 0, p, STEP), nl_x(0.0, 0, q, STEP), y + 0.1, 0.7, str(k + 1), size="\\normalsize")
    check_count("jumps up", len(up), A - B)
    return scaled(o, SCALE)
