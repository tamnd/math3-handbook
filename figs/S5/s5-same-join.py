"""S5, Chapter 5, fig:same-join. Three strips of the same length, each cut into 7 equal parts: (top) 2 parts shaded,
(middle) 3 parts hatched, (bottom) the 2 shaded parts and the 3 hatched parts together, 5 parts in all.

Method: all the parts are sevenths, so joining 2 parts and 3 parts gives 5 parts; the program checks
2/7 + 3/7 = 5/7.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N, A, B = 7, 2, 3
L, H = 6.5, 0.65
assert F(A, N) + F(B, N) == F(A + B, N)
ROWS = [(range(A), (), fr(A, N)), ((), range(A, A + B), fr(B, N)), (range(A), range(A, A + B), fr(A + B, N))]


@figure("s5-same-join", size=(FULL, 1.9), alt="Three strips of the same length, each cut into seven equal parts. The top strip has two parts shaded and is named two sevenths. The middle strip has three parts hatched and is named three sevenths. The bottom strip has the two shaded parts and the three hatched parts together and is named five sevenths.")
def join(c):
    kid(c)
    for row, (sh, ha, lab) in enumerate(ROWS):
        y = -row * 0.95 - (0.25 if row == 2 else 0)
        strip(c, N, set(sh), at=(0, y), length=L, h=H, hatched=set(ha))
        c.label((L + 0.35, y + H / 2), lab, pos="right", size="large")
