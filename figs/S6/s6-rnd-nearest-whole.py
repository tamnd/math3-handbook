"""S6, Chapter 3, fig:rnd-nearest-whole. A number line from 3 to 4 in tenths. A dashed line marks 3.5, the middle.
A dot at 3.4 has an arrow back to 3, and a dot at 3.7 has an arrow on to 4: each number rounds to the nearer whole
number.

Method: dnumline() with step 1/10; for each dot the program finds the nearer whole number with Fractions (and checks
that it is the one the tenths digit gives), then draws hop() to it.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dnumline, dot, hop, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LO, HI = F(3), F(4)
NUMS = [F(34, 10), F(37, 10)]


def nearest(v):
    down, up = F(int(v)), F(int(v)) + 1
    return down if v - down < up - v else up


TARGETS = [nearest(v) for v in NUMS]
assert TARGETS == [3, 4]
assert all(t == (int(v) + (1 if int(v * 10) % 10 >= 5 else 0)) for v, t in zip(NUMS, TARGETS))


@figure("s6-rnd-nearest-whole", size=(WIDE, 2.0), alt="A number line from 3 to 4 in tenths with a dashed line at 3.5. An arrow goes from 3.4 back to 3, and an arrow goes from 3.7 on to 4.")
def nearest_whole(c):
    kid(c)
    X = dnumline(c, LO, HI, "0.1", unit=9.0, size="normalsize", small="normalsize", over=0.3)
    m = (LO + HI) / 2
    c.segment((X(m), -0.05), (X(m), 1.5), dash="dashed", width=0.6)
    for v, t in zip(NUMS, TARGETS):
        dot(c, X(v), 0.0)
        hop(c, X(v), X(t) + (0.08 if t < v else -0.08), y=0.15, height=0.8 if t < v else 0.6)
