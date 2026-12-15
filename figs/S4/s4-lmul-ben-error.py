"""S4, Chapter 5, fig:s4-lmul-ben-error. Ben's error. (a) His work: 230 and then 92 under it, so his sum is 322.
(b) The floor of 46 by 25 tiles: the 2 rows that 92 counts are dark, the 20 rows that 920 counts are the top part,
and the 5 rows of 230 are the bottom part.

Method: long_mult() draws Ben's rows as given; squared(46, 25, cut_y=(2, 20)) draws the tiles; the program checks
46 x 2 = 92, 46 x 20 = 920, 230 + 92 = 322 and 230 + 920 = 1150.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import DARK, LIGHT, MID, check, long_mult, squared  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

check("Ben", 230 + 46 * 2, 322)
check("right", 230 + 46 * 20, 1150)


@figure("s4-lmul-ben-error", size=(WIDE, 2.4), panels=2, ratios=(1, 1.5), share=False, alt="Left: Ben's work for 46 times 25, with 230 and then 92 under it, and the wrong sum 322. Right: the floor of 46 by 25 tiles; 92 counts only the 2 dark rows, but the second row of the work must count 20 rows, which is 920.")
def ben_error(a, b):
    kid(a)
    kid(b)
    long_mult(a, 46, 25, rows=["230", "92"], result="322", ncols=4)
    a.caption = "Ben's work"
    u = 0.08
    xe, ye = squared(b, 46, 25, u=u, cut_y=(2, 20), fills=[[DARK], [LIGHT], [MID]])
    xr = 46 * u + 0.15
    b.label((xr, (ye[0] + ye[1]) / 2), "92", pos="right")
    b.label((xr, (ye[1] + ye[2]) / 2 - 0.15), "920", pos="right", color="accent")
    b.label((xr, (ye[2] + ye[3]) / 2), "230", pos="right")
    b.caption = "the floor"
