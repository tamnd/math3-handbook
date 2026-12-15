"""S12, Chapter 8, fig:irr-odd-square. A square of 7 by 7 dots, with k = 3: four blocks of 3 by 3 dots in the
corners, four strips of 3 dots between them, and one dot in the centre. Without the centre dot, the dots make pairs.

Method: the code sorts each dot (i, j), 0 <= i, j <= 6, into a block, a strip or the centre by comparing i and j
with k = 3, and checks the count 4 k^2 + 4 k + 1 = 49 = 7^2.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import LIGHT, MID  # noqa: E402

from mhb.figlib import figure  # noqa: E402

K = 3
N = 2 * K + 1
kinds = {"block": 0, "strip": 0, "centre": 0}
for i in range(N):
    for j in range(N):
        mid = (i == K) + (j == K)
        kinds[["block", "strip", "centre"][mid]] += 1
assert kinds == {"block": 4 * K * K, "strip": 4 * K, "centre": 1} and sum(kinds.values()) == N * N


def rect(c, x0, y0, x1, y1, fill):
    c.rounded_rect(x0, y0, x1, y1, 0.25, fill=fill, color="muted", width=0.5)


@figure("s12-irr-odd-square", size=(1.8, 1.8), alt="A square of 7 rows of 7 dots. Four shaded blocks of 3 by 3 dots fill the corners, four lighter strips of 3 dots lie between them, and one coloured dot is in the centre.")
def odd_square(c):
    lo, hi = -0.4, K - 0.6
    for x0 in (lo, K + 1 + lo):
        for y0 in (lo, K + 1 + lo):
            rect(c, x0, y0, x0 + hi - lo, y0 + hi - lo, LIGHT)
    for x0, y0, x1, y1 in ((K - 0.35, lo, K + 0.35, hi), (K - 0.35, K + 1 + lo, K + 0.35, N - 0.6),
                           (lo, K - 0.35, hi, K + 0.35), (K + 1 + lo, K - 0.35, N - 0.6, K + 0.35)):
        rect(c, x0, y0, x1, y1, MID)
    for i in range(N):
        for j in range(N):
            c.point((i, j), color="accent" if i == j == K else "ink", r=2.6 if i == j == K else 1.7)
