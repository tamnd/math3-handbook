"""S5, Chapter 5, fig:same-practice-line. Two number lines from 0 to 2 in fifths for exercises: (a) a dot at 3/5 and
a hop to the right that ends at 7/5; (b) a dot at 9/5 and a hop to the left that ends at 4/5.

Method: hop (a) is 4/5 long and hop (b) is 5/5 = 1 long; the program checks 3/5 + 4/5 = 7/5 and 9/5 - 5/5 = 4/5.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, hop, kid, numline  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

HOPS = [(F(3, 5), F(7, 5)), (F(9, 5), F(4, 5))]
assert F(3, 5) + F(4, 5) == F(7, 5) and F(9, 5) - F(5, 5) == F(4, 5)


@figure("s5-same-practice-line", size=(FULL, 3.0), panels=2, cols=1, alt="Two number lines from 0 to 2 with a tick at each fifth. On line a, a dot at three fifths and a hop to the right that ends at seven fifths. On line b, a dot at nine fifths and a hop to the left that ends at four fifths.")
def practice_line(a, b):
    for k, (s, e) in zip((a, b), HOPS):
        kid(k)
        X = numline(k, 0, 2, 5, unit=5.5)
        hop(k, X(s), X(e), height=0.6 if e > s else 1.25)
        dot(k, X(s))
        dot(k, X(e), hollow=True)
        k.caption = ""
