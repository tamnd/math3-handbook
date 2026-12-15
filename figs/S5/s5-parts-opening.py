"""S5, Chapter 1, fig:parts-opening. Two square cakes, each cut into 4 pieces: (a) Ben's cuts, at 1/8, 3/8 and 3/4
of the width, give pieces of different sizes; (b) Lan's cuts, at 1/4, 1/2 and 3/4, give 4 equal pieces.

Method: the cuts are fractions of the side; the program computes the width of each piece and checks that Lan's
pieces are equal and Ben's are not.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, rect, SHADE  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SIDE = 3.0
BEN = [F(1, 8), F(3, 8), F(3, 4)]
LAN = [F(1, 4), F(1, 2), F(3, 4)]


def widths(cuts):
    pos = [F(0)] + cuts + [F(1)]
    return [pos[i + 1] - pos[i] for i in range(len(pos) - 1)]


assert len(set(widths(LAN))) == 1 and len(set(widths(BEN))) > 1


def cake(c, cuts):
    kid(c)
    pos = [F(0)] + cuts + [F(1)]
    for i in range(len(pos) - 1):
        x0, x1 = float(pos[i]) * SIDE, float(pos[i + 1]) * SIDE
        rect(c, x0, 0, x1, SIDE, fill=SHADE if i == 0 else "white")
    rect(c, 0, 0, SIDE, SIDE, fill=None, width=1.2)


@figure("s5-parts-opening", size=(FULL, 2.3), panels=2, alt="Two square cakes cut into four pieces each. In the first the pieces have different widths; in the second all four pieces have the same width.")
def parts_opening(a, b):
    cake(a, BEN)
    a.caption = "Ben's cuts"
    cake(b, LAN)
    b.caption = "Lan's cuts"
