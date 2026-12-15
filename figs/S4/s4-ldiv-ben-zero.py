"""S4, Chapter 6, fig:s4-ldiv-ben-zero. Ben's error. (a) Ben's work for 816 / 8: he writes 1 over the 8, skips the
1 ten, and writes 2 next to the 1, so his quotient is 12. (b) The blocks: each of 8 trays gets 1 hundred, no ten and 2
ones, which is 102.

Method: Ben's rows are the true rows of long_steps(816, 8) with his quotient digits; the program checks that the trays
hold 8 x 102 = 816 and that Ben's 12 is not 816 / 8.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import LIGHT, blocks, check, long_division, long_steps, tray  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

_, Q, ROWS, R = long_steps(816, 8)
check("quotient", Q, [1, 0, 2])
BEN = [1, 2, None]
assert 12 * 8 != 816 and 8 * 102 == 816
U = 0.04


@figure("s4-ldiv-ben-zero", size=(FULL, 2.4), panels=2, ratios=(0.8, 1.4), share=False, alt="Left: Ben's long division of 816 by 8 with the wrong quotient 12. Right: eight trays, each with 1 hundred and 2 ones and no tens, which is 102 in each tray.")
def ben_zero(a, b):
    kid(a)
    kid(b)
    long_division(a, 816, 8, wrong=(BEN, ROWS))
    a.caption = "Ben's work"
    w, h = 0.66, 0.55
    for k in range(8):
        x, y = (k % 4) * (w + 0.1), -(k // 4) * (h + 0.12)
        tray(b, x, y, w, h, fill=LIGHT)
        blocks(b, x + 0.06, y + 0.07, h=1, o=2, u=U, ones_per_col=2)
    b.caption = "1 hundred, 0 tens, 2 ones each"
