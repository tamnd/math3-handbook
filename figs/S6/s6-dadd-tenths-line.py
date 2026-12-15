"""S6, Chapter 4, fig:dadd-tenths-line. 0.6 + 0.7 on the number line from 0 to 2 in tenths: a hop of 6 tenths from 0
and a hop of 7 tenths from 0.6 end at 1.3.

Method: dnumline() with a tick at each tenth; the hops run between the Fractions 0, 6/10 and 13/10, and the program
checks 0.6 + 0.7 = 1.3.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dnumline, dot, hop, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = F("0.6"), F("0.7")
assert dec(A + B) == "1.3"


@figure("s6-dadd-tenths-line", size=(WIDE, 1.3), alt="A number line from 0 to 2 in tenths. A hop of 0.6 goes from 0 to 0.6, and a hop of 0.7 goes from 0.6 to 1.3.")
def tenths_line(c):
    kid(c)
    X = dnumline(c, 0, 2, "0.1", unit=4.0, label_every=10)
    hop(c, X(0), X(A), height=0.5, label="+" + dec(A))
    hop(c, X(A), X(A + B), height=0.5, label="+" + dec(B))
    dot(c, X(A + B), 0.0)
    c.label((X(A + B), -0.2), dec(A + B), pos="below", color="accent", gap=1.0)
