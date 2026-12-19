"""A6, Chapter 11, fig:artw-blocks. A semisimple ring as block diagonal matrices, R = M_2(D_1) x D_2 x M_3(D_3).

The blocks have sizes 2, 1 and 3 on the diagonal of a 6 x 6 grid. The central idempotent e_i is the identity of
block i and 0 elsewhere. The program builds e_1, e_2, e_3 as 6 x 6 matrices and checks that they are idempotent,
pairwise orthogonal, sum to the identity, and commute with every block diagonal matrix of this shape.
"""

from itertools import product

from mhb.figlib import FULL, figure

SIZES = [2, 1, 3]
N = sum(SIZES)
START = [sum(SIZES[:i]) for i in range(len(SIZES))]


def block_of(k):
    return max(i for i in range(len(SIZES)) if START[i] <= k)


def mul(x, y):
    return [[sum(x[i][k] * y[k][j] for k in range(N)) for j in range(N)] for i in range(N)]


E = [[[int(i == j and block_of(i) == b) for j in range(N)] for i in range(N)] for b in range(len(SIZES))]
I = [[int(i == j) for j in range(N)] for i in range(N)]
assert all(mul(E[a], E[b]) == (E[a] if a == b else [[0] * N] * N) for a, b in product(range(3), repeat=2))
assert [[sum(E[b][i][j] for b in range(3)) for j in range(N)] for i in range(N)] == I
X = [[(3 * i + 5 * j + 1) % 7 if block_of(i) == block_of(j) else 0 for j in range(N)] for i in range(N)]
assert all(mul(e, X) == mul(X, e) for e in E)
assert sum(s * s for s in SIZES) == 14

ALT = ("A 6 by 6 grid. Three square blocks on the diagonal are shaded: a 2 by 2 block labelled M 2 of D 1, a 1 by 1 "
       "block labelled D 2, and a 3 by 3 block labelled M 3 of D 3. The other cells are blank and stand for 0. On the "
       "right, the identity of each block is named e 1, e 2, e 3.")

C = 0.42
COLS = ["series1", "series2", "series3"]
NAMES = [r"M_2(D_1)", r"D_2", r"M_3(D_3)"]


@figure("a6-artw-blocks", size=(FULL, 2.2), alt=ALT)
def blocks(c):
    for i, (s, x0) in enumerate(zip(SIZES, START)):
        c.region([(x0 * C, -x0 * C), ((x0 + s) * C, -x0 * C), ((x0 + s) * C, -(x0 + s) * C),
                  (x0 * C, -(x0 + s) * C)], color=COLS[i], k=0.8, edge=COLS[i])
        c.label(((x0 + s / 2) * C, -(x0 + s / 2) * C), NAMES[i], pos="center", size="scriptsize", color=COLS[i])
        c.label((N * C + 0.5, -(x0 + s / 2) * C), rf"e_{i + 1} = \text{{identity of block }} {i + 1}", pos="right",
                size="scriptsize", color=COLS[i])
    for k in range(N + 1):
        c.path([(k * C, 0), (k * C, -N * C)], color="light", width=0.3)
        c.path([(0, -k * C), (N * C, -k * C)], color="light", width=0.3)
