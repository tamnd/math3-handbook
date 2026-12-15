"""S5, Chapter 7, fig:mixed-to-improper. The mixed number 2 3/5: two whole strips and 3 fifths. Each whole is cut into
5 fifths, so the 2 wholes are 10 fifths, and with the 3 fifths there are 13 fifths: 2 3/5 = 13/5.

Method: the program counts 2 x 5 + 3 = 13 fifths and checks 2 + 3/5 = 13/5.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, mixed, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

W, N, R = 2, 5, 3
A = W * N + R
assert A == 13 and W + F(R, N) == F(A, N)
L, H, GAP = 2.2, 0.7, 0.2


@figure("s5-mixed-to-improper", size=(FULL, 1.9), alt="Three strips cut into fifths, side by side. The first two are fully shaded, and the third has 3 of its 5 fifths shaded. The shaded fifths are numbered 1 to 13.")
def to_improper(c):
    kid(c)
    k = 0
    for i in range(W + 1):
        x = i * (L + GAP)
        labels = []
        for j in range(N):
            if i < W or j < R:
                k += 1
                labels.append(str(k))
            else:
                labels.append("")
        strip(c, N, N if i < W else R, at=(x, 0), length=L, h=H, labels=labels, size="normalsize")
    assert k == A
    c.label(((W + 1) * (L + GAP) / 2, -0.25), mixed(F(A, N)) + "=" + fr(W * N, N) + "+" + fr(R, N) + "=" + fr(A, N),
            pos="below")
