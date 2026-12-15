"""S5, Chapter 10, fig:fdiv-halves-line. How many halves are in 3: a number line from 0 to 3 in halves, with 6 hops of
1/2 from 0, numbered 1 to 6 over the hops.

Method: the hops land at k/2 for k = 1..6, and the last one is at 3; the program checks it.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import hop, kid, mixed, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

STEP, END = F(1, 2), 3
N = int(END / STEP)
assert N == 6 and N * STEP == END


@figure("s5-div-halves-line", size=(FULL, 1.3), alt="A number line from 0 to 3 with a tick at each half. Six hops of one half go from 0 to 3, numbered 1 to 6.")
def halves_line(c):
    kid(c)
    X = numline(c, 0, END, 2, unit=3.6, below="none", above="none")
    for k in range(N + 1):
        v = k * STEP
        c.label((X(v), -0.2), mixed(v) if v else "0", pos="below", gap=1.0)
    for k in range(N):
        hop(c, X(k * STEP), X((k + 1) * STEP), height=0.55, label=str(k + 1))
