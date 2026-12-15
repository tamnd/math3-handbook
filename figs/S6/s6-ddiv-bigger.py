"""S6, Chapter 6, fig:ddiv-bigger. Three number lines from 0 to 6 with hops of 2, of 1 and of 0.5: there are 3, 6 and
12 hops, so 6 / 2 = 3, 6 / 1 = 6 and 6 / 0.5 = 12.

Method: the number of hops on each line is 6 / step, computed with Fractions; the hops are drawn from 0.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, hop, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

END = 6
STEPS = [F(2), F(1), F(1, 2)]
COUNTS = [END / s for s in STEPS]
assert COUNTS == [3, 6, 12]
U = 0.75


@figure("s6-ddiv-bigger", size=(FULL, 2.5), alt="Three number lines from 0 to 6. The first has 3 hops of 2, the second has 6 hops of 1, and the third has 12 hops of 0.5.")
def bigger(c):
    kid(c)
    for r, (s, n) in enumerate(zip(STEPS, COUNTS)):
        y = 2.6 - 1.3 * r
        c.path([(-0.1, y), (END * U + 0.3, y)], color="ink", width=0.7, arrow="->")
        for k in range(END + 1):
            c.segment((k * U, y - 0.13), (k * U, y + 0.13), color="ink", width=0.7)
            if k in (0, END):
                c.label((k * U, y - 0.15), str(k), pos="below", size="normalsize", gap=0.6)
        for k in range(int(n)):
            hop(c, float(k * s) * U, float((k + 1) * s) * U, y=y, height=min(0.45, 0.3 + 0.08 * float(s)))
        c.label((END * U + 0.6, y), f"{END} \\div {dec(s)} = {int(n)}", pos="right", size="large")
