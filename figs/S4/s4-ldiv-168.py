"""S4, Chapter 6, fig:s4-ldiv-168. 168 shared among 7. (a) The 1 hundred is too few for 7 trays, so it is changed
for 10 tens: with the 6 tens there are 16 tens. (b) Each of the 7 trays gets 2 tens and 4 ones, which is 24.

Method: divmod(16, 7) gives 2 tens each and 2 tens left; 2 tens and 8 ones are 28 ones, and divmod(28, 7) gives 4
ones each; the program checks that 7 x 24 = 168.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import LIGHT, blocks, check, flat, rod, tray  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N, K = 168, 7
T, RT = divmod(16, K)
O, RO = divmod(RT * 10 + 8, K)
check("share", (T, O, RO), (2, 4, 0))
check("168", K * (10 * T + O), N)
U = 0.045


@figure("s4-ldiv-168", size=(FULL, 2.0), panels=2, ratios=(1, 1.25), share=False, alt="Left: one hundred block is changed for ten tens, and with six more tens there are 16 tens. Right: seven trays, each with 2 tens and 4 ones.")
def d168(a, b):
    kid(a)
    kid(b)
    flat(a, 0, 0, U)
    a.arrow((0.55, 0.22), (0.9, 0.22), color="ink", width=0.8)
    x = 1.0
    for k in range(16):
        rod(a, x, 0, U)
        x += U + 0.035 + (0.08 if k == 9 else 0)
    a.label((0.22, -0.25), "1 \\text{ hundred}", pos="center", size="small")
    a.label((1.0 + 0.4, -0.25), "16 \\text{ tens}", pos="center", size="small")
    a.caption = "change 1 hundred for 10 tens"
    w, h = 0.5, 0.56
    for k in range(K):
        x, y = (k % 4) * (w + 0.1), -(k // 4) * (h + 0.12)
        tray(b, x, y, w, h, fill=LIGHT)
        blocks(b, x + 0.06, y + 0.06, t=T, o=O, u=U, ones_per_col=2)
    b.caption = "24 in each tray"
