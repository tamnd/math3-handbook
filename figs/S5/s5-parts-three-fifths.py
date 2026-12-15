"""S5, Chapter 1, fig:parts-three-fifths. A strip cut into 5 equal parts with 3 parts shaded. The shaded parts are
counted 1, 2, 3; a brace over them says "3 parts", and a brace under the whole strip says "5 equal parts".

Method: the strip is cut at k/5 of its length; the counts are the numerator 3 and the denominator 5 of 3/5.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

N, K = 5, 3
L, H = 6.0, 0.8


@figure("s5-parts-three-fifths", size=(WIDE, 1.55), alt="A strip cut into five equal parts. The first three parts are shaded and numbered 1, 2 and 3. A brace over them reads 3 parts; a brace under the whole strip reads 5 equal parts.")
def three_fifths(c):
    kid(c)
    labels = [str(i + 1) for i in range(K)] + [None] * (N - K)
    xs = strip(c, N, K, length=L, h=H, labels=labels)
    c.brace((xs[0], H + 0.1), (xs[K], H + 0.1), "3 parts", math=False)
    c.brace((xs[N], -0.1), (xs[0], -0.1), "5 equal parts", math=False)
