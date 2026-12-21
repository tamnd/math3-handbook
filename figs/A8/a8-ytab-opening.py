"""A8, Chapter 9, fig:ytab-opening. The five standard Young tableaux of shape (3, 2).

The program lists the fillings of the diagram of (3, 2) with 1, ..., 5 whose rows and columns increase, by brute
force over all 120 fillings. It checks that there are five, that the hook length formula 5!/(4 3 1 2 1) gives 5, that 1
sits in the box (1, 1) of each, and that 5 sits in a box that ends both its row and its column.
"""

import itertools
from math import factorial, prod

from mhb.figlib import FULL, figure, tint

LAM = (3, 2)
CELLS = [(i, j) for i, r in enumerate(LAM) for j in range(r)]


def standard(lam):
    cells = [(i, j) for i, r in enumerate(lam) for j in range(r)]
    out = []
    for p in itertools.permutations(range(1, len(cells) + 1)):
        val = dict(zip(cells, p))
        if all(val[(i, j)] < val[(i, j + 1)] for (i, j) in cells if (i, j + 1) in val) and \
                all(val[(i, j)] < val[(i + 1, j)] for (i, j) in cells if (i + 1, j) in val):
            out.append(val)
    return out


def hook(lam, i, j):
    conj = [sum(1 for r in lam if r > c) for c in range(lam[0])]
    return lam[i] - j + conj[j] - i - 1


TABS = sorted(standard(LAM), key=lambda v: [v[c] for c in CELLS])
N = sum(LAM)
assert len(TABS) == 5 == factorial(N) // prod(hook(LAM, i, j) for i, j in CELLS)
assert all(v[(0, 0)] == 1 for v in TABS)
CORNERS = {(i, j) for i, j in CELLS if (i, j + 1) not in CELLS and (i + 1, j) not in CELLS}
assert all(next(c for c in CELLS if v[c] == N) in CORNERS for v in TABS)

ALT = ("Five small diagrams with three boxes in the top row and two boxes in the bottom row, filled with the numbers 1 "
       "to 5. The rows read 1 2 3 over 4 5, 1 2 4 over 3 5, 1 2 5 over 3 4, 1 3 4 over 2 5, and 1 3 5 over 2 4. The "
       "box that holds 5 is tinted in each.")


@figure("a8-ytab-opening", size=(FULL, 1.1), alt=ALT)
def opening(c):
    b, gap = 0.5, 2.1
    for k, val in enumerate(TABS):
        x0 = k * gap
        for (i, j) in CELLS:
            x, y = x0 + j * b, -i * b
            fill = tint("accent", 0.75) if val[(i, j)] == N else None
            c.polygon([(x, y), (x + b, y), (x + b, y - b), (x, y - b)], fill=fill, color="ink", width=0.6)
            c.label((x + b / 2, y - b / 2), str(val[(i, j)]), pos="center", size="small")
