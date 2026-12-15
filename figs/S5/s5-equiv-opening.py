"""S5, Chapter 3, fig:equiv-opening. Two chocolate bars of the same size. Lan cuts hers into 2 equal pieces and eats 1;
Ben cuts his into 4 equal pieces and eats 2. A dashed line shows that the eaten parts end at the same place.

Method: the bars have the same length; the program checks that 1/2 and 2/4 of that length are equal.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L = 7.0
LAN, BEN = F(1, 2), F(2, 4)
assert LAN == BEN and LAN * L == BEN * L


@figure("s5-equiv-opening", size=(FULL, 2.2), alt="Two chocolate bars of the same length, one over the other. The top bar, Lan's, is cut into 2 equal pieces with 1 shaded. The bottom bar, Ben's, is cut into 4 equal pieces with 2 shaded. A dashed line shows that both shaded parts end at the middle.")
def opening(c):
    kid(c)
    strip(c, 2, shade=1, at=(0, 1.3), length=L)
    strip(c, 4, shade=2, at=(0, 0), length=L)
    c.text((-0.2, 1.7), "Lan", pos="left")
    c.text((-0.2, 0.4), "Ben", pos="left")
    x = float(LAN) * L
    c.segment((x, -0.3), (x, 2.4), color="accent", width=0.9, dash="dashed")
