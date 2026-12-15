"""S6, Chapter 4, fig:dadd-count-up. 5.2 - 1.75 by counting up on the number line from 1.75: a hop of 0.25 to 2, a
hop of 3 to 5 and a hop of 0.2 to 5.2. The three hops make 3.45.

Method: dnumline() from 1 to 6 with a tick at each quarter and a number at each whole number; the hops run between the Fractions 1.75, 2, 5 and
5.2, and the program checks 0.25 + 3 + 0.2 = 3.45.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dnumline, dot, hop, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

STOPS = [F("1.75"), F(2), F(5), F("5.2")]
HOPS = [b - a for a, b in zip(STOPS, STOPS[1:])]
assert dec(sum(HOPS)) == "3.45" == dec(STOPS[-1] - STOPS[0])


@figure("s6-dadd-count-up", size=(WIDE, 1.5), alt="A number line from 1 to 6. Hops go from 1.75 to 2, from 2 to 5 and from 5 to 5.2. They are labelled 0.25, 3 and 0.2.")
def count_up(c):
    kid(c)
    X = dnumline(c, 1, 6, "0.25", unit=1.75, label_every=4)
    for a, b, h in zip(STOPS, STOPS[1:], HOPS):
        hop(c, X(a), X(b), height=0.55 if b - a > 1 else 0.3, label="+" + dec(h), size="normalsize")
    for v in (STOPS[0], STOPS[-1]):
        dot(c, X(v), 0.0)
        c.label((X(v), -0.75), dec(v), pos="below", color="accent", size="normalsize", gap=0.5)
