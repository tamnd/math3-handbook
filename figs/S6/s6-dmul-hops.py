"""S6, Chapter 5, fig:dmul-hops. 4 x 0.3 as 4 hops of 0.3 on the number line from 0 to 1.5 in tenths; the hops end
at 1.2.

Method: dnumline() with a tick at each tenth; the hops run from k x 0.3 to (k + 1) x 0.3 for k = 0 to 3, as
Fractions, and the program checks 4 x 0.3 = 1.2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dnumline, dot, hop, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

N, H = 4, F("0.3")
assert dec(N * H) == "1.2"


@figure("s6-dmul-hops", size=(WIDE, 1.3), alt="A number line from 0 to 1.5 in tenths. Four hops of 0.3 go from 0 to 0.3, 0.6, 0.9 and 1.2.")
def hops(c):
    kid(c)
    X = dnumline(c, 0, F("1.5"), "0.1", unit=5.6, label_every=5, major="0.5")
    for k in range(N):
        hop(c, X(k * H), X((k + 1) * H), height=0.45, label="+" + dec(H), size="normalsize")
    dot(c, X(N * H), 0.0)
    c.label((X(N * H), -0.2), dec(N * H), pos="below", color="accent", gap=1.0)
