"""S1, Chapter 9, fig:practice-skip-groups. Groups to skip count: (a) 8 pairs of counters, (b) 6 rows of 5 stars, (c) 4 full ten frames.

Method: each group is drawn from its size and the number of groups; the kit counts every object, and the totals 16, 30 and 40 are checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

ALT = ("Three pictures of equal groups. (a) 8 rings with 2 counters in each. (b) 6 rows with 5 stars in each. (c) "
       "4 full ten frames.")


@figure("s1-practice-skip-groups", alt=ALT)
def tikz(_canvas) -> str:
    o, n = "", 0
    for k in range(8):
        x = (k % 4) * 0.95
        y = 0.9 - (k // 4) * 0.9
        o += f"\\draw[muted,{THIN}] {pt(x + 0.27, y)} ellipse (0.43 and 0.28);\n"
        o += counter(x + 0.1, y, 0.15) + counter(x + 0.44, y, 0.15)
        n += 2
    check_count("counters", n, 16)
    o += text(-0.35, 1.6, "(a)", anchor="east")
    n = 0
    for r in range(6):
        o += f"\\draw[muted,{THIN},rounded corners=5pt] {pt(4.38, 1.27 - r * 0.4)} rectangle {pt(6.5, 1.63 - r * 0.4)};\n"
        for c in range(5):
            o += star(4.6 + c * 0.42, 1.45 - r * 0.4, 0.42)
            n += 1
    check_count("stars", n, 30)
    o += text(4.25, 1.6, "(b)", anchor="east")
    n = 0
    for k in range(4):
        x, y = 7.6 + (k % 2) * 2.6, 0.75 - (k // 2) * 1.2
        o += ten_frame(x, y, 10, 0, 0.48)
        n += 10
    check_count("counters in the frames", n, 40)
    o += text(7.45, 1.6, "(c)", anchor="east")
    return scaled(o, SCALE)
