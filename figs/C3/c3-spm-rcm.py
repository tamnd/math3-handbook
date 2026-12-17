"""C3, Chapter 8, fig:spm-rcm. The 5-point matrix of the 10 by 10 grid in a random order and in the reverse
Cuthill-McKee order, with the patterns of their Cholesky factors.

The random order is the permutation of numpy's generator with the seed 1. The program finds the factors by
elimination on the graph and checks them against numpy's Cholesky factors. In the random order the bandwidth is 94
and L has 1,275 nonzeros. The reverse Cuthill-McKee order, started at a vertex of least degree (a corner of the
grid), has bandwidth 10 and an envelope of 705 entries; L has 805 = 705 + 100 nonzeros, so the fill fills the
envelope and nothing else."""

import numpy as np

from _spm import bandwidth, eliminate, envelope, five_point, grid_graph, lower, permute, rcm, spy
from mhb.figlib import FULL, figure

K = 10
N = K * K
G = grid_graph(K)
A = five_point(K)
PERM = [int(v) for v in np.random.default_rng(1).permutation(N)]
PG = permute(G, PERM)
R = rcm(PG)
ORDER = [PERM[r] for r in R]
RG = permute(G, ORDER)
assert RG == permute(PG, R)


def factor(order, pg):
    ent = eliminate(pg)
    L = np.linalg.cholesky(A[np.ix_(order, order)])
    assert ent == {(i, j) for i in range(N) for j in range(i + 1) if L[i, j] != 0}
    full = {(i, j) for i in pg for j in pg[i]} | {(i, i) for i in range(N)}
    return full, ent, ent - lower(pg)


A1, L1, F1 = factor(PERM, PG)
A2, L2, F2 = factor(ORDER, RG)
assert bandwidth(PG) == 94 and len(L1) == 1275
ENV = envelope(RG)
assert bandwidth(RG) == 10 and len(ENV) == 705 and len(L2) == 805
assert L2 == ENV | {(i, i) for i in range(N)}

ALT = ("Four square spy plots. The first shows the matrix in a random order, with nonzeros scattered over the whole "
       "square; the second its factor L, with many accent fill entries spread over the lower triangle, 1275 "
       "entries. The third shows the matrix after the reverse Cuthill-McKee order: the nonzeros lie in a band "
       "of width 10 along the diagonal. The fourth shows its factor, a band of 805 entries.")


@figure("c3-spm-rcm", size=(FULL, 1.7), panels=4, alt=ALT)
def rcm_fig(a, b, c, d):
    spy(a, A1, N, size=N)
    a.caption = "$A$, random order"
    spy(b, L1, N, size=N, mark=F1)
    b.caption = f"$L$: {len(L1)}"
    spy(c, A2, N, size=N)
    c.caption = "$A$, RCM order"
    spy(d, L2, N, size=N, mark=F2)
    d.caption = f"$L$: {len(L2)}"
