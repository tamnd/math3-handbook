"""D9, Chapter 1, fig:wcub-butterfly. The three rounds of the fast transform on the values of Maj3, as a network with
four columns of eight entries. Checked: the columns are the rows of the table of the example in Section 1.7, and the
last column is 8 times the coefficients of Maj3, computed by brute force."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import product  # noqa: E402
from math import prod  # noqa: E402

N = 3


def point(m):
    """Bit j of m is 1 when x_{j+1} = -1."""
    return tuple(-1 if m >> j & 1 else 1 for j in range(N))


VALUES = [1 if sum(point(m)) > 0 else -1 for m in range(8)]
COLS = [VALUES]
for j in range(N):
    v = list(COLS[-1])
    for m in range(8):
        if not m >> j & 1:
            a, b = v[m], v[m | 1 << j]
            v[m], v[m | 1 << j] = a + b, a - b
    COLS.append(v)
assert COLS == [[1, 1, 1, -1, 1, -1, -1, -1], [2, 0, 0, 2, 0, 2, -2, 0], [2, 2, 2, -2, -2, 2, 2, 2],
                [0, 4, 4, 0, 4, 0, 0, -4]]
for s in range(8):
    assert COLS[-1][s] == sum(VALUES[m] * prod(point(m)[j] for j in range(N) if s >> j & 1) for m in range(8))

ALT = ("Four columns of eight numbers, joined by straight lines. Between two columns each number has a line straight "
       "across and a line that crosses to its partner, at distance 1, then 2, then 4 places. The first column "
       "holds 1, 1, 1, -1, 1, -1, -1, -1 and the last 0, 4, 4, 0, 4, 0, 0, -4.")

DX, DY, PAD = 2.0, 0.42, 0.32


def at(col, m):
    return (col * DX, -m * DY)


@figure("d9-wcub-butterfly", size=(FULL, 2.6), aspect="auto", alt=ALT)
def draw(c):
    for j in range(N):
        for m in range(8):
            for t in (m, m ^ 1 << j):
                (x0, y0), (x1, y1) = at(j, m), at(j + 1, t)
                c.segment((x0 + PAD, y0), (x1 - PAD, y1), color="muted", width=style.CTRL)
    for col, v in enumerate(COLS):
        for m, a in enumerate(v):
            c.label(at(col, m), str(a), pos="center", size="footnotesize")
    for m in range(8):
        c.label((-0.75, -m * DY), str(m), pos="center", size="scriptsize", color="muted")
