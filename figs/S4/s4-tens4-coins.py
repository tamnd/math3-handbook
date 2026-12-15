"""S4, Chapter 4, fig:s4-tens4-coins. Coins of one kind: (a) 12 coins of 10 are 120; (b) 12 coins of 100 are 1200.
The same 12 coins are worth ten times as much in (b).

Method: the coins stand in 2 rows of 6; the code checks 12 x 10 = 120 and 12 x 100 = 1200 = 10 x 120.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import coin, kid  # noqa: E402

N = 12
assert N * 10 == 120 and N * 100 == 1200 == 10 * (N * 10)
S, STEP = 0.62, 0.72


@figure("s4-tens4-coins", size=(FULL, 1.5), panels=2, ratios=(1, 1), share=True, alt="On the left, 12 coins of 10 in two rows of 6. On the right, 12 coins of 100 in two rows of 6.")
def coins(a, b):
    for c, v in ((a, 10), (b, 100)):
        kid(c)
        for k in range(N):
            row, col = divmod(k, 6)
            coin(c, (col * STEP, -row * STEP), S, str(v))
        c.caption = f"$12 \\times {v} = {12 * v}$"
