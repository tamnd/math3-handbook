"""C1, Chapter 7, fig:dls-laplacian-fill. The Cholesky factor of the 2D Laplacian for the natural order and for a
minimum degree order.

The matrix is the 5-point Laplacian on a 12 x 12 grid of interior points, n = 144, with 4 on the diagonal and -1
for each pair of neighbours. The minimum degree order eliminates at each step a vertex of smallest degree in the
current elimination graph (the lowest number on ties). The program finds the pattern of L by elimination on the
graph, checks it against the nonzero entries of numpy's Cholesky factor of the reordered matrix, and checks that
the minimum degree order gives fewer than two thirds of the entries of the natural order."""

import numpy as np

from mhb.figlib import WIDE, figure

M = 12
N = M * M


def neighbours(k):
    i, j = divmod(k, M)
    out = []
    for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        if 0 <= i + di < M and 0 <= j + dj < M:
            out.append((i + di) * M + j + dj)
    return out


A = 4 * np.eye(N)
for k in range(N):
    for l in neighbours(k):
        A[k, l] = -1
ADJ = {k: set(neighbours(k)) for k in range(N)}


def symbolic(order):
    """Eliminate the vertices in the given order; return the set of (row, col) of L in the new numbering."""
    pos = {v: i for i, v in enumerate(order)}
    adj = {k: set(s) for k, s in ADJ.items()}
    entries = set()
    for v in order:
        nb = adj.pop(v)
        for w in nb:
            entries.add((pos[w], pos[v]))
            adj[w].discard(v)
            adj[w] |= nb - {w}
    return entries | {(i, i) for i in range(N)}


def min_degree():
    adj = {k: set(s) for k, s in ADJ.items()}
    order = []
    while adj:
        v = min(adj, key=lambda k: (len(adj[k]), k))
        nb = adj.pop(v)
        for w in nb:
            adj[w].discard(v)
            adj[w] |= nb - {w}
        order.append(v)
    return order


RESULTS = {}
for name, order in (("natural", list(range(N))), ("md", min_degree())):
    ent = symbolic(order)
    L = np.linalg.cholesky(A[np.ix_(order, order)])
    num = {(i, j) for i in range(N) for j in range(i + 1) if abs(L[i, j]) > 1e-12}
    assert num == ent, name
    orig = {(i, j) for i in range(N) for j in range(i + 1) if A[order[i], order[j]] != 0}
    RESULTS[name] = (ent, orig)
NAT, MD = len(RESULTS["natural"][0]), len(RESULTS["md"][0])
assert MD < 2 * NAT / 3, (NAT, MD)
NNZ = len(RESULTS["natural"][1])

ALT = (f"Two square pictures of the lower triangle of a 144 by 144 Cholesky factor, as small squares. In (a), "
       f"the natural order, the squares fill a band of width 12 below the diagonal: {NAT} entries, most of them "
       f"accent squares of fill-in. In (b), the minimum degree order, there are {MD} entries in a scattered pattern "
       f"that is denser near the bottom right.")


def spy(c, ent, orig):
    """Each run of adjacent entries of a row with the same colour is one filled bar, to keep the file small."""
    c.polygon([(0, 0), (N, 0), (N, N), (0, N)], color="light", width=0.4)
    runs = []
    for i, j in sorted(ent):
        col = "ink" if (i, j) in orig else "accent"
        if runs and runs[-1][0] == i and runs[-1][2] == j - 1 and runs[-1][3] == col:
            runs[-1][2] = j
        else:
            runs.append([i, j, j, col])
    for i, a, b, col in runs:
        c.polygon([(a + 0.1, N - i - 0.9), (b + 0.9, N - i - 0.9), (b + 0.9, N - i - 0.1), (a + 0.1, N - i - 0.1)],
                  color=None, fill=col)


@figure("c1-dls-laplacian-fill", size=(WIDE, 2.2), panels=2, alt=ALT)
def fill(a, b):
    spy(a, *RESULTS["natural"])
    a.caption = f"natural order: {NAT} entries"
    spy(b, *RESULTS["md"])
    b.caption = f"minimum degree: {MD} entries"
