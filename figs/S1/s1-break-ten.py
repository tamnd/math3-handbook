"""S1, Chapter 7, fig:break-ten. 13 - 5 by breaking the ten. (a) A full frame and 3 counters; 5 are taken from the full frame. (b) On the number line, 13 - 3 is 10, and 10 - 2 is 8.

Method: (a) the full frame has its last 5 counters crossed (take_away_frame checks them), so 5 + 3 = 8 stay; (b) the jumps back are 3 to reach 10 and then the 2 that are left of 5.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

N, K = 13, 5
CELL = 0.6
STEP = 0.58


ALT = ("Top, (a): a full ten frame with its bottom 5 counters crossed out, beside it 10 minus 5 equals 5; under it "
       "a ten frame with 3 counters, beside it 5 plus 3 equals 8. Bottom, (b): a number line from 0 to 20 with a "
       "jump of 3 back from 13 to 10 and a jump of 2 back from 10 to 8.")


@figure("s1-break-ten", alt=ALT)
def tikz(_canvas) -> str:
    o = take_away_frame(0, 1.6, 10, K, CELL) + ten_frame(0, 0, N - 10, 0, CELL)
    check_count("counters that stay", 10 - K + N - 10, N - K)
    o += text(-0.3, 3.0, "(a)", anchor="east")
    o += text(3.4, 2.2, f"$10 - {K} = {10 - K}$", "\\large", anchor="west")
    o += text(3.4, 0.6, f"${10 - K} + {N - 10} = {N - K}$", "\\large", anchor="west")
    x0 = 0.0
    y = -2.0
    o += text(-0.3, y + 1.3, "(b)", anchor="east")
    o += number_line(x0, y, 0, 20, STEP, size="\\normalsize", highlight=(N - K, 10, N))
    first = N - 10
    o += hop(nl_x(x0, 0, N, STEP), nl_x(x0, 0, 10, STEP), y + 0.12, 0.7, f"${first}$", size="\\Large")
    o += hop(nl_x(x0, 0, 10, STEP), nl_x(x0, 0, N - K, STEP), y + 0.12, 0.7, f"${K - first}$", size="\\Large")
    return scaled(o, SCALE)
