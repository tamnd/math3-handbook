"""D7, Chapter 11, fig:glim-cut-norm. The cut norm of the difference of two step functions with six blocks.

The program tries all 64 sets of columns; for each of them the best sets of rows are those with positive sums and those
with negative sums. So it finds the largest integral over all 64 * 64 pairs.
"""

import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(__file__))
from glimkit import Rand, frame, rect, shade  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

N = 6


def symmetric(seed):
    """A symmetric matrix with random values among 0, 0.1, ..., 1."""
    r = Rand(seed)
    m = [[0.0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1):
            m[i][j] = m[j][i] = int(r.float() * 11) / 10
    return m


W1, W2 = symmetric(3), symmetric(4)
U = [[round(10 * (x - y)) for x, y in zip(p, q, strict=True)] for p, q in zip(W1, W2, strict=True)]
BEST = (0, (), ())
for t in product((0, 1), repeat=N):
    cols = [j for j in range(N) if t[j]]
    sums = [sum(U[i][j] for j in cols) for i in range(N)]
    for sign in (1, -1):
        rows = [i for i in range(N) if sign * sums[i] > 0]
        value = sum(sums[i] for i in rows)
        if abs(value) > abs(BEST[0]):
            BEST = (value, rows, cols)
VALUE, S, T = BEST
ALL = max(abs(sum(U[i][j] for i in range(N) if s[i] for j in range(N) if t[j]))
          for s in product((0, 1), repeat=N) for t in product((0, 1), repeat=N))
assert ALL == abs(VALUE)

ALT = ("Three squares with six rows and six columns of cells. The first two have different shades of gray. The third "
       "one is the difference: red cells where the first is darker, blue cells where the second is darker. A dark "
       "frame marks the cells of the chosen rows and columns. Most of them have the same color.")


@figure("d7-glim-cut-norm", size=(FULL, 2.0), panels=3, alt=ALT)
def draw(a, b, c):
    shade(a, W1, 0, N, N)
    shade(b, W2, 0, N, N)
    top = max(abs(v) for row in U for v in row)
    for i in range(N):
        for j in range(N):
            if U[i][j]:
                c.region(rect(j, j + 1, N - i - 1, N - i), color="series5" if U[i][j] > 0 else "series1",
                         k=1 - 0.95 * abs(U[i][j]) / top)
    frame(c, 0, N, 0, N)
    for i in S:
        c.label((0, N - i - 0.5), "S", pos="left", size="footnotesize")
        for j in T:
            frame(c, j + 0.06, j + 0.94, N - i - 0.94, N - i - 0.06, width=style.CURVE)
    for j in T:
        c.label((j + 0.5, N), "T", pos="above", size="footnotesize")
