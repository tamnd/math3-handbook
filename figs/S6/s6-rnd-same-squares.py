"""S6, Chapter 3, fig:rnd-same-squares. Two squares of the same size, each one whole. (a) The square is cut into 10
columns, and 3 columns are shaded: 3 tenths, 0.3. (b) The square is cut into 100 cells, and 30 cells are shaded: 30
hundredths, 0.30. The shaded parts are the same.

Method: (a) is square() with 1 row and 10 columns, (b) is hundred_square() with 30 cells; both shaded parts are
3/10 of the square, checked with Fractions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import cells, dec, hundred_square, kid, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TENTHS, HUNDREDTHS = 3, 30
assert F(TENTHS, 10) == F(HUNDREDTHS, 100)
W = 2.8


@figure("s6-rnd-same-squares", size=(WIDE, 2.0), alt="Two equal squares. The first is cut into 10 columns with 3 columns shaded, labelled 0.3. The second is cut into 100 cells with 30 cells shaded, labelled 0.30. The shaded parts are the same.")
def same_squares(c):
    kid(c)
    square(c, 1, 10, shade=cells(range(1), range(TENTHS)), at=(0, 0), w=W)
    hundred_square(c, HUNDREDTHS, at=(4.6, 0), w=W)
    c.label((W / 2, W + 0.05), dec(F(TENTHS, 10)), pos="above")
    c.label((4.6 + W / 2, W + 0.05), dec(F(HUNDREDTHS, 100), 2), pos="above")
    c.text((W / 2, -0.1), "(a)", pos="below", size="normalsize")
    c.text((4.6 + W / 2, -0.1), "(b)", pos="below", size="normalsize")
