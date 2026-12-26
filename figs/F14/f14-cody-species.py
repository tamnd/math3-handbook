"""F14, Chapter 8, fig:cody-species. The 24 permutations of four points, sorted by the set of their fixed points.

The program lists the permutations and counts the rows 1*9, 4*2, 6*1, 4*0 and 1*1.
"""

from itertools import permutations
from math import comb

from mhb.figlib import FULL, figure

N = 4
DER = [sum(all(p[i] != i for i in range(n)) for p in permutations(range(n))) for n in range(N + 1)]
ROWS = {k: sorted((p for p in permutations(range(N)) if sum(p[i] == i for i in range(N)) == k),
                  key=lambda p: ([i for i in range(N) if p[i] == i], sum(p[p[i]] == i for i in range(N)), p))
        for k in range(N + 1)}
assert DER == [1, 0, 1, 2, 9]
assert [len(ROWS[k]) for k in range(N + 1)] == [comb(N, k) * DER[N - k] for k in range(N + 1)] == [9, 8, 6, 0, 1]

ALT = ("Five rows of small pictures. Each picture has four points at the corners of a square, and arrows for one "
       "permutation. A fixed point is a filled dot, and a moved point is a hollow dot. The row for k = 0 has 9 "
       "pictures and the name 1 times 9. The row for k = 1 has 8 pictures, 4 times 2. The row for k = 2 has 6 "
       "pictures, 6 times 1. The row for k = 3 is empty, 4 times 0. The row for k = 4 has one picture with four "
       "filled dots and no arrow, 1 times 1.")
P = [(0.0, 0.56), (0.56, 0.56), (0.56, 0.0), (0.0, 0.0)]


@figure("f14-cody-species", size=(FULL, 3.4), alt=ALT)
def species(c):
    for k, row in ROWS.items():
        y = -1.02 * k
        c.label((-0.5, y + 0.28), rf"k = {k}\colon \quad {comb(N, k)} \cdot {DER[N - k]}", pos="left", size="small")
        for j, p in enumerate(row):
            x = 1.12 * j
            at = [(x + u, y + v) for u, v in P]
            for i in range(N):
                if p[i] == i:
                    c.point(at[i], color="accent", r=2.6)
                    continue
                c.point(at[i], hollow=True, r=1.7)
                (x0, y0), (x1, y1) = at[i], at[p[i]]
                L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
                dx, dy = (x1 - x0) / L, (y1 - y0) / L
                s = 0.055 if p[p[i]] == i else 0.0          # the two arrows of an exchange lie side by side
                a, b = (x0 + 0.09 * dx - s * dy, y0 + 0.09 * dy + s * dx), (x1 - 0.09 * dx - s * dy, y1 - 0.09 * dy + s * dx)
                c.arrow(a, b, width=0.8)
