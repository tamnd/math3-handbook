"""S4, Chapter 6, fig:s4-ldiv-practice. Two pages to finish. (a) 252 as base ten blocks, 2 hundreds, 5 tens and 2
ones, with 4 empty trays. (b) Ben's long division of 742 by 7: he skips the 0 of the tens and writes the quotient 16.

Method: the program checks 252 / 4 = 63 for (a), and for (b) that Ben's rows are the true rows of 742 / 7 = 106 while
his quotient 16 is wrong.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import LIGHT, blocks, check, long_division, long_steps, tray  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

check("252", divmod(252, 4), (63, 0))
_, Q, ROWS, R = long_steps(742, 7)
check("742", (Q, R), ([1, 0, 6], 0))
BEN = [1, 6, None]
assert 16 * 7 != 742
U = 0.045


@figure("s4-ldiv-practice", size=(FULL, 2.3), panels=2, ratios=(1.3, 0.8), share=False, alt="Left: 2 hundreds, 5 tens and 2 ones, and four empty trays. Right: Ben's long division of 742 by 7 with the quotient 16.")
def practice(a, b):
    kid(a)
    kid(b)
    blocks(a, 0, 0.75, h=2, t=5, o=2, u=U)
    w, h = 0.62, 0.5
    for k in range(4):
        tray(a, k * (w + 0.1), 0, w, h, fill=LIGHT)
    a.caption = "share among 4"
    long_division(b, 742, 7, wrong=(BEN, ROWS))
    b.caption = "Ben's work"
