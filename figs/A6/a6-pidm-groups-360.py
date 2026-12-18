"""A6, Chapter 4, fig:pidm-groups-360. The six abelian groups of order 360 = 2^3 3^2 5.

For each pair of a partition of 3 (for the prime 2) and a partition of 2 (for the prime 3), the k-th column holds
the prime powers 2^(k-th part of the first) and 3^(k-th part of the second), and the first column also holds 5. The
program checks that the column products, read from the smallest, are the invariant factor lists of
prop:pidm-count-360, that each list divides down and multiplies to 360, and, by brute force over the group
Z/d_1 + ... + Z/d_t, that the numbers of elements of order 2 and of order 3 are the pairs given there.
"""

from itertools import product
from math import gcd, prod

from mhb.figlib import FULL, figure

P2 = [(3,), (2, 1), (1, 1, 1)]
P3 = [(2,), (1, 1)]
GROUPS = [(a, b) for a in P2 for b in P3]


def columns(a, b):
    cols = []
    for k in range(max(len(a), len(b))):
        col = []
        if k < len(a):
            col.append((2, 2 ** a[k]))
        if k < len(b):
            col.append((3, 3 ** b[k]))
        if k == 0:
            col.append((5, 5))
        cols.append(col)
    return cols


def factors(a, b):
    return sorted(prod(q for _, q in col) for col in columns(a, b))


def count_order(ds, p):
    n = 0
    for x in product(*[range(d) for d in ds]):
        if any(x) and all((p * xi) % d == 0 for xi, d in zip(x, ds)):
            n += 1
    return n


LISTS = [[360], [3, 120], [2, 180], [6, 60], [2, 2, 90], [2, 6, 30]]
COUNTS = [(1, 2), (1, 8), (3, 2), (3, 8), (7, 2), (7, 8)]
assert [factors(a, b) for a, b in GROUPS] == LISTS
for ds, (c2, c3), (a, b) in zip(LISTS, COUNTS, GROUPS):
    assert prod(ds) == 360 and all(ds[i + 1] % ds[i] == 0 for i in range(len(ds) - 1))
    assert (count_order(ds, 2), count_order(ds, 3)) == (c2, c3) == (2 ** len(a) - 1, 3 ** len(b) - 1)
assert len(set(COUNTS)) == 6 and gcd(*LISTS[0]) == 360

ALT = ("Six blocks in a row, one for each abelian group of order 360. Each block is made of columns of boxes; a box "
       "holds a power of 2 in the top row, a power of 3 in the middle row, or 5 in the bottom row of the first column. The column "
       "products are written under the columns: 360; then 120 and 3; then 180 and 2; then 60 and 6; then 90, 2 and "
       "2; then 30, 6 and 2. Under each block are the numbers of elements of order 2 and of order 3: 1 and 2; 1 and 8; "
       "3 and 2; 3 and 8; 7 and 2; 7 and 8.")

B = 1.0
COLOR = {2: "series1", 3: "series2", 5: "series3"}
ROW = {2: 0, 3: 1, 5: 2}


@figure("a6-pidm-groups-360", size=(FULL, 1.9), alt=ALT)
def groups(c):
    for p, i in ROW.items():
        c.label((-0.3, -(i + 0.5) * B), f"p = {p}", pos="left", size="scriptsize", color=COLOR[p])
    x = 0.0
    for (a, b), (c2, c3) in zip(GROUPS, COUNTS):
        cols = columns(a, b)
        for k, col in enumerate(cols):
            for p, q in col:
                x0, y0 = x + k * B, -(ROW[p] + 1) * B
                c.region([(x0, y0), (x0 + B, y0), (x0 + B, y0 + B), (x0, y0 + B)], color=COLOR[p])
                c.path([(x0, y0), (x0 + B, y0), (x0 + B, y0 + B), (x0, y0 + B)], closed=True, color="muted",
                       width=0.4)
                c.label((x0 + B / 2, y0 + B / 2), str(q), pos="center", size="scriptsize", gap=0)
            c.label((x + k * B + B / 2, -3 * B - 0.35), str(prod(q for _, q in col)), pos="center",
                    size="scriptsize", gap=0)
        w = len(cols) * B
        c.label((x + w / 2, -3 * B - 1.05), f"{c2},\\ {c3}", pos="center", size="scriptsize", gap=0, color="muted")
        x += w + 0.9
