"""A3, Chapter 9, fig:jh-refinement-grid. Schreier's refinement of two series of Z/60, as a grid of factors.

The series are Z/60 > <6> > {0} (orders 60, 10, 1) and Z/60 > <4> > <20> > {0} (orders 60, 15, 3, 1). The cell in
row i and column j holds the factor H_(i,j) / H_(i,j+1) of the refined first series, where
H_(i,j) = H_(i+1) + (H_i ∩ K_j). The Zassenhaus lemma says that it is isomorphic to the factor K_(j,i) / K_(j,i+1) of
the refined second series. The program computes both refinements with sets and checks that the factors in each
cell have the same order (in a cyclic group, the same order means isomorphic).
"""

from mhb.figlib import FULL, figure

N = 60


def sub(k):
    return frozenset(k * i % N for i in range(N))


def add(h, k):
    return frozenset((a + b) % N for a in h for b in k)


H = [sub(1), sub(6), sub(0)]
K = [sub(1), sub(4), sub(20), sub(0)]
assert [len(x) for x in H] == [60, 10, 1] and [len(x) for x in K] == [60, 15, 3, 1]
m, n = len(H) - 1, len(K) - 1
HH = [[add(H[i + 1], H[i] & K[j]) for j in range(n + 1)] for i in range(m)]
KK = [[add(K[j + 1], K[j] & H[i]) for i in range(m + 1)] for j in range(n)]
FH = [[len(HH[i][j]) // len(HH[i][j + 1]) for j in range(n)] for i in range(m)]
FK = [[len(KK[j][i]) // len(KK[j][i + 1]) for i in range(m)] for j in range(n)]
assert FH == [[2, 1, 3], [2, 5, 1]]
assert all(FH[i][j] == FK[j][i] for i in range(m) for j in range(n))

ROWS = [r"\mathbb{Z}/60 \supseteq \langle 6\rangle", r"\langle 6\rangle \supseteq \{0\}"]
COLS = [r"\mathbb{Z}/60 \supseteq \langle 4\rangle", r"\langle 4\rangle \supseteq \langle 20\rangle",
        r"\langle 20\rangle \supseteq \{0\}"]

ALT = ("A grid of two rows and three columns. The rows are the steps Z/60 to <6> and <6> to {0} of the first "
       "series, and the columns are the steps Z/60 to <4>, <4> to <20> and <20> to {0} of the second. The cells hold "
       "the matched factors: Z/2, trivial, Z/3 in the first row, and Z/2, Z/5, trivial in the second. The trivial "
       "cells are pale.")

W, HT = 1.5, 0.7


@figure("a3-jh-refinement-grid", size=(FULL, 1.9), alt=ALT)
def grid(c):
    x0 = 2.2
    for i in range(m):
        for j in range(n):
            x, y = x0 + W * j, -HT * i
            f = FH[i][j]
            c.region([(x, y), (x + W, y), (x + W, y - HT), (x, y - HT)],
                     color="muted" if f == 1 else "series1", k=0.88 if f == 1 else 0.72, edge="ink", width=0.5)
            c.label((x + W / 2, y - HT / 2), r"\{0\}" if f == 1 else rf"\mathbb{{Z}}/{f}", pos="center",
                    size="footnotesize", color="muted" if f == 1 else "ink")
    for i, r in enumerate(ROWS):
        c.label((x0, -HT * i - HT / 2), r, pos="left", size="scriptsize")
    for j, col in enumerate(COLS):
        c.label((x0 + W * j + W / 2, 0), col, pos="above", size="scriptsize")
