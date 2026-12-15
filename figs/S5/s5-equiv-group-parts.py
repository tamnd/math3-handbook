"""S5, Chapter 3, fig:equiv-group-parts. Making a fraction simpler: a strip in 8 parts with 6 shaded; under it, the
same strip with the parts put together in pairs, so 3 of 4 parts are shaded. Braces show each pair.

Method: the pairs are parts 2i and 2i+1; the program checks that 6/8 = 3/4 and that 2 divides 6 and 8.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 7.0, 0.7
N, K, G = 8, 6, 2
assert N % G == 0 and K % G == 0 and F(K, N) == F(K // G, N // G)


@figure("s5-equiv-group-parts", size=(FULL, 2.6), alt="Two strips of the same length. The top strip has 8 equal parts with 6 shaded. Braces under it join the parts in pairs. The bottom strip has 4 equal parts with 3 shaded: each part is one pair.")
def group_parts(c):
    kid(c)
    yt, yb = 1.7, 0.0
    strip(c, N, shade=K, at=(0, yt), length=L, h=H)
    u = L / N
    for i in range(N // G):
        x0, x1 = i * G * u + 0.05, (i + 1) * G * u - 0.05
        c.brace((x1, yt - 0.08), (x0, yt - 0.08))
    strip(c, N // G, shade=K // G, at=(0, yb), length=L, h=H)
    c.label((L + 0.3, yt + H / 2), fr(K, N), pos="right")
    c.label((L + 0.3, yb + H / 2), fr(K // G, N // G), pos="right")
