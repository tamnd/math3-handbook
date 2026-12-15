"""S4, Chapter 2, fig:s4-grp-places. The places from ones to millions as a row of boxes with their values 1, 10,
100, ..., 1 000 000, the largest on the left. A hop with "x 10" joins each box to the box on its left, and a brace
over each three hops says "x 1000": one thousand is 1000 ones, and one million is 1000 thousands.

Method: the values are 10**k for k = 0 to 6; the code checks that each is 10 times the one on its right, and that
three steps of 10 make 1000.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import FILL, LIGHT, hop, rect, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

VALS = [10 ** k for k in range(6, -1, -1)]          # left to right: 1 000 000 down to 1
assert all(VALS[i] == 10 * VALS[i + 1] for i in range(6))
assert 10 * 10 * 10 == 1000 and VALS[0] == 1000 * VALS[3] and VALS[3] == 1000 * VALS[6]
W, G, H = 1.72, 0.22, 0.9


@figure("s4-grp-places", size=(FULL, 1.9), alt="Seven boxes in a row hold 1 000 000, 100 000, 10 000, 1000, 100, 10 and 1. Each box is 10 times the box on its right, and each three steps make 1000.")
def places(c):
    kid(c)
    xs = [i * (W + G) for i in range(7)]
    for i, v in enumerate(VALS):
        fill = FILL if v in (1, 1000, 1000000) else LIGHT
        rect(c, xs[i], 0, xs[i] + W, H, fill=fill)
        c.label((xs[i] + W / 2, H / 2), tex(v), pos="center", size="normalsize")
    for i in range(6):
        hop(c, xs[i + 1] + W * 0.5, xs[i] + W * 0.5, y=-0.12, height=0.42, below=True, label="\\times 10",
            size="small")
    for s, e in ((3, 0), (6, 3)):
        c.brace((xs[e] + W * 0.5 + (0.06 if e else 0), H + 0.12), (xs[s] + W * 0.5 - (0.06 if s == 3 else 0), H + 0.12),
                "\\times 1000", size="normalsize")
