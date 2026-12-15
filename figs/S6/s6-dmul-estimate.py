"""S6, Chapter 5, fig:dmul-estimate. A number line from 10 to 22: 3 x 4 = 12 and 4 x 5 = 20 are marked with hollow
dots, and the product 3.2 x 4.5 = 14.4 with a full dot between them.

Method: dnumline() with a tick at each whole number; the program checks 3 x 4 < 3.2 x 4.5 < 4 x 5 and that the
exact product is 14.4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = F("3.2"), F("4.5")
LO, HI = 3 * 4, 4 * 5
P = A * B
assert dec(P) == "14.4" and LO < P < HI


@figure("s6-dmul-estimate", size=(WIDE, 1.5), alt="A number line from 10 to 22. Hollow dots at 12 and 20 are marked 3 times 4 and 4 times 5. A full dot at 14.4 between them is marked 3.2 times 4.5.")
def estimate(c):
    kid(c)
    X = dnumline(c, 10, 22, "1", unit=0.62, label_every=2)
    for v, lab, hollow in [(LO, r"3 \times 4", True), (HI, r"4 \times 5", True), (P, dec(A) + r" \times " + dec(B), False)]:
        dot(c, X(v), 0.0, hollow=hollow)
        c.label((X(v), 0.3), lab, pos="above", color="accent", size="normalsize", gap=1.0)
