"""S5, Chapter 6, fig:common-not-two-fifths. The number line from 0 to 1 with a tick at each sixth. A hop of 1/2 from
0 and a hop of 1/3 after it land at 5/6. Under the line, a dot at 2/5 sits to the left of 1/2.

Method: the hops are computed from Fractions; the program checks that 1/2 + 1/3 = 5/6 and 2/5 < 1/2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B, BEN = F(1, 2), F(1, 3), F(2, 5)
assert A + B == F(5, 6) and BEN < A


@figure("s5-common-not-two-fifths", size=(FULL, 1.7), alt="A number line from 0 to 1 marked in sixths. A hop of one half from 0, then a hop of one third, land at five sixths. A dot at two fifths is to the left of one half.")
def not_two_fifths(c):
    kid(c)
    X = numline(c, 0, 1, 6, unit=8.0, below="frac")
    hop(c, X(0), X(A), height=0.55, label=fr(A))
    hop(c, X(A), X(A + B), height=0.55, label=fr(B))
    c.point((X(BEN), 0), color="ink", r=2.6)
    c.label((X(BEN), -0.25), fr(BEN), pos="below", gap=1.0, color="accent")
    c.segment((X(BEN), -0.05), (X(BEN), -0.25), color="accent", width=0.6)
