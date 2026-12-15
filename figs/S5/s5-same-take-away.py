"""S5, Chapter 5, fig:same-take-away. A bar of chocolate in 8 equal pieces. 7 pieces are left; Kim eats 3 of them
(hatched), and 4 pieces stay (shaded). The last piece was eaten before and is white.

Method: the pieces are eighths; the program checks 7/8 - 3/8 = 4/8.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N, HAVE, EAT = 8, 7, 3
L, H = 7.5, 0.8
assert F(HAVE, N) - F(EAT, N) == F(HAVE - EAT, N)


@figure("s5-same-take-away", size=(FULL, 1.3), alt="A bar cut into eight equal pieces. The first four pieces are shaded and marked left. The next three pieces are hatched and marked eaten. The last piece is white.")
def take_away(c):
    kid(c)
    xs = strip(c, N, HAVE - EAT, at=(0, 0), length=L, h=H, hatched=set(range(HAVE - EAT, HAVE)))
    c.brace((xs[HAVE - EAT], -0.1), (xs[0], -0.1), "left", math=False)
    c.brace((xs[HAVE], -0.1), (xs[HAVE - EAT], -0.1), "eaten", math=False)
