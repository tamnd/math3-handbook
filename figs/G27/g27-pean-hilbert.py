"""G27, Chapter 1, fig:pean-hilbert. The polygons of centres of the Hilbert curve for n = 1, 2, 3, 4.

The program builds the four similarities w_0, ..., w_3 of Section 1.2 and the centres S_w(1/2, 1/2) of the cells of the
words of length n, in the order of the words as numbers in base 4. It checks that each cell of side 2^-n comes once,
that consecutive cells share an edge, that the first cell is at the lower left corner and the last one at the lower
right corner, and the orders for n = 1 and n = 2 that @ex:pean-hilbert-steps gives.
"""

import itertools
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

H = Fr(1, 2)
W = [lambda x, y: (y / 2, x / 2),
     lambda x, y: (x / 2, y / 2 + H),
     lambda x, y: (x / 2 + H, y / 2 + H),
     lambda x, y: (1 - y / 2, H - x / 2)]


def cells(n):
    out = []
    for word in itertools.product(range(4), repeat=n):
        p = (H, H)
        for i in reversed(word):
            p = W[i](*p)
        out.append((int(p[0] * 2 ** n), int(p[1] * 2 ** n)))
    return out


C = {n: cells(n) for n in (1, 2, 3, 4)}
assert C[1] == [(0, 0), (0, 1), (1, 1), (1, 0)]
assert C[2] == [(0, 0), (1, 0), (1, 1), (0, 1), (0, 2), (0, 3), (1, 3), (1, 2),
                (2, 2), (2, 3), (3, 3), (3, 2), (3, 1), (2, 1), (2, 0), (3, 0)]
for n, s in C.items():
    assert len(set(s)) == 4 ** n
    assert all(abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1 for p, q in zip(s, s[1:]))
    assert s[0] == (0, 0) and s[-1] == (2 ** n - 1, 0)

ALT = ("Four unit squares side by side, with grey grids of 2 by 2, 4 by 4, 8 by 8 and 16 by 16 cells. In each a "
       "polygon joins the centres of the cells. It starts at the lower left cell and ends at the lower right cell. The "
       "first is a cup upside down; each next one is made of four smaller copies of the one before, two of them turned.")


@figure("g27-pean-hilbert", size=(FULL * 0.95, 1.4), panels=4, alt=ALT)
def plot(*panels):
    for n, c in zip((1, 2, 3, 4), panels):
        h = 2.0 ** -n
        c.grid(0, 1, 0, 1, step=h, color="light")
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5)
        c.curve([((i + 0.5) * h, (j + 0.5) * h) for i, j in C[n]], width=1.0 if n < 4 else 0.7)
        c.label((0.5, -0.02), f"n = {n}", pos="below", size="footnotesize")
        c.view(-0.04, 1.04, -0.22, 1.04)
