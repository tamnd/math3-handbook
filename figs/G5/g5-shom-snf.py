"""G5, Chapter 6, fig:shom-snf. The boundary matrix D_1 of the 7-vertex torus and its Smith normal form.

The torus has the triangles {i, i+1, i+3} and {i, i+2, i+3} modulo 7, as in fig:cw-triangulation. The rows of D_1 are
the vertices 0, ..., 6 and the columns the 21 edges [i, j] with i < j in lexicographic order; the column of [i, j] has
-1 in row i and +1 in row j. Left: D_1, with dark cells for +1 and light cells for -1. Right: its Smith normal form,
computed here by the row and column operations of alg:shom-snf. The program checks that each column has one -1 and one
+1, that the Smith form has six entries 1 on the diagonal, and that D_1 D_2 = 0 with r_2 = 13, so b_1 = 21 - 6 - 13 = 2.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

TRI = sorted({tuple(sorted({i, (i + 1) % 7, (i + 3) % 7})) for i in range(7)}
             | {tuple(sorted({i, (i + 2) % 7, (i + 3) % 7})) for i in range(7)})
EDG = sorted({e for t in TRI for e in itertools.combinations(t, 2)})
assert (len(TRI), len(EDG)) == (14, 21)
D1 = np.zeros((7, 21), int)
for k, (i, j) in enumerate(EDG):
    D1[i, k], D1[j, k] = -1, 1
D2 = np.zeros((21, 14), int)
for k, t in enumerate(TRI):
    for i in range(3):
        D2[EDG.index(t[:i] + t[i + 1:]), k] = (-1) ** i


def snf(m):
    """The Smith normal form of an integer matrix, by the steps of alg:shom-snf."""
    a = [list(map(int, r)) for r in m]
    R, C = len(a), len(a[0])
    for t in range(min(R, C)):
        while True:
            nz = [(abs(a[i][j]), i, j) for i in range(t, R) for j in range(t, C) if a[i][j]]
            if not nz:
                return np.array(a)
            _, pi, pj = min(nz)
            a[t], a[pi] = a[pi], a[t]
            for r in a:
                r[t], r[pj] = r[pj], r[t]
            done = True
            for i in range(t + 1, R):
                q = a[i][t] // a[t][t]
                a[i] = [x - q * y for x, y in zip(a[i], a[t])]
                done &= a[i][t] == 0
            for j in range(t + 1, C):
                q = a[t][j] // a[t][t]
                for r in a:
                    r[j] -= q * r[t]
                done &= a[t][j] == 0
            if not done:
                continue
            bad = [i for i in range(t + 1, R) for j in range(t + 1, C) if a[i][j] % a[t][t]]
            if not bad:
                break
            a[t] = [x + y for x, y in zip(a[t], a[bad[0]])]
        if a[t][t] < 0:
            a[t] = [-x for x in a[t]]
    return np.array(a)


S1 = snf(D1)
assert all(sorted(D1[:, k]) == [-1, 0, 0, 0, 0, 0, 1] for k in range(21))
assert list(np.diag(S1)) == [1] * 6 + [0] and np.count_nonzero(S1) == 6
assert not (D1 @ D2).any()
S2 = snf(D2)
r2 = np.count_nonzero(np.diag(S2))
assert r2 == 13 and set(np.diag(S2)[:13]) == {1}
assert 21 - 6 - r2 == 2 and 7 - 6 == 1 and 14 - r2 == 1

ALT = ("Two grids of 7 rows and 21 columns. In the left grid each column has one dark cell and one light cell, "
       "for the plus one and the minus one of an edge. In the right grid only the first six cells of the diagonal "
       "are dark, the entries 1 of the Smith normal form, and all other cells are empty.")


def grid(c, m, title):
    R, C = m.shape
    for i in range(R):
        for j in range(C):
            x, y = j, R - 1 - i
            if m[i, j]:
                k = 0.2 if m[i, j] > 0 else 0.7
                c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent", k=k)
    for i in range(R + 1):
        c.segment((0, i), (C, i), color="light", width=0.4)
    for j in range(C + 1):
        c.segment((j, 0), (j, R), color="light", width=0.4)
    c.polygon([(0, 0), (C, 0), (C, R), (0, R)], color="muted", width=0.6)
    c.label((C / 2, R), title, pos="above", size="footnotesize")
    c.view(-0.5, C + 0.5, -0.5, R + 2.0)


@figure("g5-shom-snf", size=(FULL * 0.95, 1.25), panels=2, alt=ALT)
def plot(a, b):
    grid(a, D1, "D_1")
    grid(b, S1, r"U D_1 V")
