"""S5, Chapter 4, fig:cmp-missing-piece. Two strips of the same length: (top) 5 of 6 equal parts shaded, (bottom) 7
of 8 equal parts shaded. The missing piece of each strip (1/6 and 1/8) is hatched.

Method: 5/6 = 1 - 1/6 and 7/8 = 1 - 1/8; the program checks 1/8 < 1/6, so 7/8 > 5/6.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 6.5, 0.7
assert F(5, 6) == 1 - F(1, 6) and F(7, 8) == 1 - F(1, 8) and F(1, 8) < F(1, 6) and F(7, 8) > F(5, 6)


@figure("s5-cmp-missing-piece", size=(FULL, 1.35), alt="Two strips of the same length. The top strip has five of six equal parts shaded and the last part hatched. The bottom strip has seven of eight equal parts shaded and the last part hatched. The hatched piece of the bottom strip is smaller.")
def missing_piece(c):
    kid(c)
    for row, n in enumerate((6, 8)):
        y = -row * 1.0
        strip(c, n, n - 1, at=(0, y), length=L, h=H, hatched={n - 1})
        c.label((L + 0.35, y + H / 2), fr(n - 1, n), pos="right", size="large")
