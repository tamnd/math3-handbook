"""S6, Chapter 11, fig:lgraph-steep. The line graph of Minh's bean plant with the growth of each week written on its
piece: the rise of a piece is the new height minus the old height. The steepest piece, from week 2 to week 3, has the
largest rise, 4.5 cm.

Method: the rises are computed from the heights as differences of Fractions; each is drawn as a dashed step (across,
then up) under its piece and labelled with dec(). Asserts check that the largest rise is the one in the text.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from s6_lgraph import frame, plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

WEEKS = list(range(7))
H = [F(0), F(3, 2), F(4), F(17, 2), F(12), F(27, 2), F(14)]
RISE = [H[i + 1] - H[i] for i in range(6)]
assert max(RISE) == F(9, 2) and RISE.index(max(RISE)) == 2 and sum(RISE) == H[-1]


@figure("s6-lgraph-steep", size=(WIDE, 3.0), alt="The line graph of the bean plant. Under each piece a dashed step shows the growth of that week: 1.5, 2.5, 4.5, 3.5, 1.5 and 0.5 centimetres. The piece from week 2 to week 3 is the steepest.")
def steep(c):
    kid(c, "normalsize")
    X, Y = frame(c, [str(w) for w in WEEKS], 0, 16, 1, label_every=2, w=6.0, h=2.7, xname="week",
                 yname="height in cm")
    plot(c, X, Y, H)
    for i, r in enumerate(RISE):
        x0, x1 = X(i), X(i + 1)
        c.segment((x0, Y(H[i])), (x1, Y(H[i])), color="muted", width=0.6, dash="dashed")
        c.segment((x1, Y(H[i])), (x1, Y(H[i + 1])), color="ink" if i == 2 else "muted", width=1.0 if i == 2 else 0.6,
                  dash="solid" if i == 2 else "dashed")
        c.label((x1 + 0.05, (Y(H[i]) + Y(H[i + 1])) / 2), "+" + dec(r), pos="right", size="footnotesize", gap=1.0)
