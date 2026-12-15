"""S4, Chapter 3, fig:s4-rnd4-places. The number 24 873 rounded to four places, in a column of rows: to the nearest
ten it is 24 870, to the nearest hundred 24 900, to the nearest thousand 25 000 and to the nearest ten thousand
20 000. In each row the digit after the rounding place, the one to look at, is shaded in the number on the left.

Method: rnd() of the kit gives each rounded number; the code checks them against the list in the text and checks
the digit to look at in each row.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import FILL, rect, rnd, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 24873
S = str(N)
ROWS = [("ten", 10), ("hundred", 100), ("thousand", 1000), ("ten thousand", 10000)]
WANT = [24870, 24900, 25000, 20000]
assert [rnd(N, u) for _, u in ROWS] == WANT
LOOK = [len(S) - len(str(u)) + 1 for _, u in ROWS]  # the index of the digit after the rounding place
assert [S[i] for i in LOOK] == ["3", "7", "8", "4"]
CW, CH = 0.55, 0.62


@figure("s4-rnd4-places", size=(FULL, 2.4), alt="24 873 rounded four ways. To the nearest ten: 24 870. To the nearest hundred: 24 900. To the nearest thousand: 25 000. To the nearest ten thousand: 20 000. In each row the digit to look at is shaded.")
def places(c):
    kid(c)
    for k, ((name, u), r, look) in enumerate(zip(ROWS, WANT, LOOK)):
        y = -0.95 * k
        x = 0.0
        for i, d in enumerate(S):
            if i == 2:
                x += 0.15
            rect(c, x, y, x + CW, y + CH, fill=FILL if i == look else "white", width=0.5)
            c.label((x + CW / 2, y + CH / 2), d, pos="center", size="large")
            x += CW
        c.text((x + 0.4, y + CH / 2), f"to the nearest {name}", pos="right", size="normalsize")
        c.arrow((8.2, y + CH / 2), (9.4, y + CH / 2), color="accent", width=1.0)
        c.label((9.7, y + CH / 2), tex(r), pos="right", size="large", color="accent")
