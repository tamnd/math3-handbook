"""S5, Chapter 7, fig:mixed-count-up. Count up from 1 3/4 to 3 1/4 on the number line: a hop of 1/4 to 2, a hop of 1
to 3 and a hop of 1/4 to 3 1/4. The hops make 1 2/4, the difference.

Method: the program checks 1/4 + 1 + 1/4 = 3 1/4 - 1 3/4 and lands each hop on the next point.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, hop, kid, mixed, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

START, END = 1 + F(3, 4), 3 + F(1, 4)
HOPS = [F(1, 4), F(1), F(1, 4)]
assert START + sum(HOPS) == END and sum(HOPS) == 1 + F(2, 4)


@figure("s5-mixed-count-up", size=(FULL, 1.8), alt="A number line from 1 to 3 and a half, with a tick at each quarter. From the point one and three quarters, a hop of one quarter goes to 2, a hop of 1 goes to 3, and a hop of one quarter goes to three and one quarter.")
def count_up(c):
    kid(c)
    X = numline(c, 1, F(7, 2), 4, unit=2.6, below="none", above="none")
    for w in (1, 2, 3):
        c.label((X(w), -0.2), str(w), pos="below", gap=1.0)
    p = START
    for h in HOPS:
        hop(c, X(p), X(p + h), height=0.45 if h < 1 else 0.6, label=fr(h) if h < 1 else "1")
        p += h
    dot(c, X(START), 0.0)
    dot(c, X(END), 0.0)
    c.label((X(START), -0.2), mixed(START), pos="below", color="accent", gap=1.0)
    c.label((X(END), -0.2), mixed(END), pos="below", color="accent", gap=1.0)
