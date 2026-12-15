"""S6, Chapter 6, fig:ddiv-hops. How many 0.4 are in 2: a number line from 0 to 2 in tenths, with 5 hops of 0.4 from 0,
numbered 1 to 5.

Method: the hops land at k x 0.4 for k = 1..5, and the last one is at 2; the program checks it.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dnumline, hop, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

STEP, END = F(2, 5), 2
N = int(END / STEP)
assert N * STEP == END and N == 5


@figure("s6-ddiv-hops", size=(FULL, 1.3), alt="A number line from 0 to 2 in tenths. Five hops of 0.4 go from 0 to 2, numbered 1 to 5.")
def hops(c):
    kid(c)
    X = dnumline(c, 0, END, "0.1", unit=4.2, label_every=2, small="normalsize")
    for k in range(N):
        hop(c, X(k * STEP), X((k + 1) * STEP), height=0.5, label=str(k + 1))
