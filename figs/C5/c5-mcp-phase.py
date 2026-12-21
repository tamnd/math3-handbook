"""C5, Chapter 12, fig:mcp-phase. Simulated recoveries: for each rank r from 1 to 6 and each fraction f from 0.1 to
0.9, five 30 by 30 matrices A B^T of rank r (seed 1000 r + t, t = 0, ..., 4) with the entries observed by the mask
of seed 2000 r + t at the fraction f. Soft-impute runs along the penalties lam_max 0.5^j, j = 1, ..., 20, with at
most 200 steps at each, and a run succeeds when the relative error of the whole matrix is below 10^-3. The cells
show the fraction of successes, and the dashed curve is the fraction r(2n - r)/n^2 that equals the number of degrees
of freedom. The program checks the counts of rank 1 and rank 6."""

import numpy as np

from _mcp import lam_max, low_rank, mask, rel, soft_impute
from mhb.figlib import FULL, figure, tint

N, T = 30, 5
RANKS = range(1, 7)
FRACS = [k / 10 for k in range(1, 10)]
OK = np.zeros((len(RANKS), len(FRACS)), int)
for a, r in enumerate(RANKS):
    for b, f in enumerate(FRACS):
        for t in range(T):
            A = low_rank(1000 * r + t, N, N, r)
            M = mask(2000 * r + t, (N, N), f)
            top, Z = lam_max(A, M), None
            for j in range(1, 21):
                Z, _, _ = soft_impute(A, M, top * 0.5 ** j, Z, tol=1e-12, maxit=200)
            OK[a, b] += rel(Z, A, np.ones((N, N), bool)) < 1e-3
assert list(OK[0]) == [0, 0, 2, 2, 5, 5, 5, 5, 5]
assert list(OK[5]) == [0, 0, 0, 0, 0, 0, 1, 3, 5]
assert OK[0, 4] == 5 > OK[0, 3] and OK[5, 8] == 5 > OK[5, 7]


def dof(r):
    return r * (2 * N - r) / N ** 2


ALT = ("A grid of cells, the fraction observed from 0.1 to 0.9 across and the rank from 1 to 6 up. Dark cells, where "
       "all five matrices are recovered, fill the right side, and blank cells, with no recovery, the left. The "
       "border between them moves right as the rank grows, from 0.5 for rank 1 to 0.9 for rank 6. A dashed curve, "
       "the number of degrees of freedom, runs from about 0.03 to 0.39, to the left of the border.")
assert round(dof(0.5), 2) == 0.03 and round(dof(6.5), 2) == 0.39


@figure("c5-mcp-phase", size=(FULL, 2.5), aspect="auto", alt=ALT)
def phase(c):
    c.axes(0.05, 0.97, 0.5, 6.7, xlabel=r"\text{fraction observed}", ylabel="r", xticks=FRACS[::2],
           yticks=list(RANKS), origin=(0.05, 0.5), zero="", over=0.02)
    for a, r in enumerate(RANKS):
        for b, f in enumerate(FRACS):
            if OK[a, b]:
                c.polygon([(f - 0.05, r - 0.5), (f + 0.05, r - 0.5), (f + 0.05, r + 0.5), (f - 0.05, r + 0.5)],
                          fill=tint("accent", 1 - 0.8 * OK[a, b] / T), color=None)
            c.label((f, r), rf"{OK[a, b]}", pos="center", size="scriptsize",
                    color="white" if OK[a, b] >= 4 else "ink")
    rs = np.linspace(0.5, 6.5, 61)
    c.curve([(dof(r), r) for r in rs], color="ink", width=1.0, dash="dashed")
