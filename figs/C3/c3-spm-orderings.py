"""C3, Chapter 8, fig:spm-orderings. The patterns of the Cholesky factor of the 5-point matrix of the 30 by 30 grid
in four orders.

The program builds the natural, reverse Cuthill-McKee, minimum degree and nested dissection orders with the rules
of examples/C3/sparse, finds the column counts of L from the elimination tree, and checks them against the
nonzeros of numpy's Cholesky factor of the reordered matrix. The picture draws each 5 by 5 block that holds a
nonzero as one square. The counts are 27,029 = k^3 + k - 1, 19,315, 10,351
and 13,699 for n = 900; the lower triangle of A has 2,640 entries."""

import numpy as np

from _spm import col_counts, eliminate, five_point, grid_graph, lower, min_degree, nested_dissection, permute, rcm, spy
from mhb.figlib import WIDE, figure

K = 30
N = K * K
G = grid_graph(K)
A = five_point(K)
ORDERS = [("natural", list(range(N))), ("reverse Cuthill-McKee", rcm(G)), ("minimum degree", min_degree(G)),
          ("nested dissection", nested_dissection(K)[0])]
DATA = []
for name, order in ORDERS:
    assert sorted(order) == list(range(N))
    pg = permute(G, order)
    ent = eliminate(pg)
    L = np.linalg.cholesky(A[np.ix_(order, order)])
    assert ent == {(i, j) for i in range(N) for j in range(i + 1) if L[i, j] != 0}, name
    assert sum(col_counts(pg)) == len(ent)
    DATA.append((name, ent, ent - lower(pg)))
COUNTS = [len(d[1]) for d in DATA]
assert COUNTS == [27029, 19315, 10351, 13699] and COUNTS[0] == K**3 + K - 1
assert len(lower(G)) == 2640

ALT = ("Four square spy plots of the lower triangle of L for the 30 by 30 grid, n = 900, each square a 5 by 5 block. Natural order: a full "
       "band along the diagonal, 27029 entries. Reverse Cuthill-McKee: a band that is narrow at both ends and wide "
       "in the middle, 19315 entries. Minimum degree: scattered entries with a dense block at the bottom right, "
       "10351 entries. Nested dissection: small blocks along the diagonal, stripes of rows for the separators and "
       "a dense triangle at the bottom right, 13699 entries.")

SHORT = ["natural", "RCM", "minimum degree", "nested dissection"]


@figure("c3-spm-orderings", size=(WIDE, 3.6), panels=4, cols=2, alt=ALT)
def orderings(*cs):
    for c, (name, ent, fill), short in zip(cs, DATA, SHORT):
        spy(c, ent, N, size=N, block=5)
        c.caption = f"{short}, {len(ent)}"
