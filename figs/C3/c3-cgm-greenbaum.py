"""C3, Chapter 12, fig:cgm-greenbaum. The eigenvalues of the Lanczos matrix J_120 built from the coefficients of 120
steps of CG in floating point on the diagonal matrix of Strakos of order 48 (as in fig:cgm-finite). (a) For each
eigenvalue lambda_i of A, the number of eigenvalues of J_120 within 1e-8 of it. (b) The positions of the copies of
lambda_48 = 100, as the differences theta - 100 in units of 1e-13. The program checks that each lambda_i has at least
one copy, that the first 24 have one copy each, that the counts do not decrease with i and rise to 7 at i = 47 and 48, that 11 of the 120 eigenvalues of
J_120 are farther than 1e-8 from each lambda_i, and that the 7 copies of 100 lie within 3e-13 of it."""

import math

import numpy as np

from _cgm import cg, lanczos_from_cg, strakos
from mhb.figlib import WIDE, figure

D = strakos()
B = np.ones(48) / math.sqrt(48)
_, ALPHA, RR = cg(lambda x: D * x, B, 120)
TH = np.linalg.eigvalsh(lanczos_from_cg(ALPHA, RR))
DIST = np.abs(TH[:, None] - D[None, :])
NEAR, GAP = DIST.argmin(1), DIST.min(1)
COUNT = [int(((NEAR == i) & (GAP < 1e-8)).sum()) for i in range(48)]
assert len(TH) == 120 and COUNT[:24] == [1] * 24 and COUNT[24] == 2 and COUNT[-2:] == [7, 7]
assert all(COUNT[i] <= COUNT[i + 1] for i in range(47)) and int((GAP >= 1e-8).sum()) == 11
TOP = sorted((TH[(NEAR == 47) & (GAP < 1e-8)] - 100) / 1e-13)
assert len(TOP) == 7 and max(abs(t) for t in TOP) < 3

ALT = ("Two panels. (a) Bars over the index i from 1 to 48 give the number of eigenvalues of J_120 next to each "
       "eigenvalue of A. The count is 1 for the first 24, then 2, 3, 4, 5 and 6, and 7 for the last two. (b) Seven "
       "short stems, two of them at the same place, on a line marked in units of 10^{-13} about the eigenvalue 100, "
       "all between -1 and 3.")


@figure("c3-cgm-greenbaum", size=(WIDE, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def greenbaum(a, b):
    a.axes(0, 49, 0, 7.5, xlabel="i", ylabel="", xticks=[1, 12, 24, 36, 48], yticks=[0, 1, 3, 5, 7], grid=True,
           over=0.6)
    for i, n in enumerate(COUNT):
        a.segment((i + 1, 0), (i + 1, n), color="accent", width=1.6)
    a.caption = r"copies of each $\lambda_i$"
    b.axes(-1.5, 3.5, 0, 1, xlabel="", ylabel="", xticks=[-1, 0, 1, 2, 3], yticks=(), grid=False, over=0.2)
    for t in TOP:
        b.segment((t, 0), (t, 0.6), color="accent", width=1.0)
    b.caption = r"$\theta - 100$ in units of $10^{-13}$"
