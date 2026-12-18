"""C3, Chapter 3, fig:luc-wilkinson-solve. The solution of W_n x = b with x = (1, ..., 1), computed by partial
pivoting in double precision, for n = 50 and n = 60.

b = W_n x is exact in double precision. The solve of _luc.solve sums in the order of Factors.Solve of
examples/C3/lu, so it gives the numbers of TestWilkinsonSolve. The program checks that for n = 50 every entry is
1, that for n = 60 the entries 54 to 59 are 0 and the others are 1, and that complete pivoting gives 1 in every
entry for both orders."""

import numpy as np

from _luc import lu, solve, wilkinson
from mhb.figlib import WIDE, figure

X = {}
for n in (50, 60):
    A = wilkinson(n)
    b = A @ np.ones(n)
    F, p, q, _ = lu(A, "partial")
    X[n] = solve(F, p, q, b)
    Fc, pc, qc, _ = lu(A, "complete")
    assert np.all(solve(Fc, pc, qc, b) == 1.0)
assert np.all(X[50] == 1.0)
assert [i + 1 for i in range(60) if X[60][i] != 1.0] == list(range(54, 60))
assert np.all(X[60][53:59] == 0.0)

ALT = ("A plot of the entries of the computed solution against the index i from 1 to 60. The grey circles for "
       "n = 50 all lie at height 1. The accent dots for n = 60 lie at height 1 except the six dots at i = 54 to "
       "59, which lie at 0.")


@figure("c3-luc-wilkinson-solve", size=(WIDE, 1.7), aspect="auto", alt=ALT)
def wilkinson_solve(c):
    c.axes(0, 62, 0, 1.15, xlabel="i", ylabel=r"\hat{x}_i", xticks=[1, 10, 20, 30, 40, 50, 54, 60],
           yticks=[0, 0.5, 1], xticklabels=["1", "10", "20", "30", "40", "50", "54", "60"],
           yticklabels=["0", "0.5", "1"], origin=(0, 0), zero="", grid=True, over=1.2)
    for i, v in enumerate(X[50], start=1):
        c.point((i, v), r=2.4, color="muted", hollow=True)
    for i, v in enumerate(X[60], start=1):
        c.point((i, v), r=1.3, color="accent")
    c.label((25, 1), "n = 50 and n = 60", pos="above", math=False, size="footnotesize", gap=5)
    c.label((56.5, 0), "n = 60", pos="above", math=False, size="footnotesize", color="accent", gap=5)
