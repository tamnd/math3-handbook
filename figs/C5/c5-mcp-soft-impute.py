"""C5, Chapter 12, fig:mcp-soft-impute. The objective f(Z_k) - f* of soft-impute from Z_0 = 0 at the seventh
penalty lam_7 = lam_max 0.7^7 of the path, for the centred digits with the entries hidden by the mask of seed 12 at
the fraction 1/2, on a log scale. Here f* is the value after 400 steps and a further run to the change 10^-16. The
program checks lam_7 = 25.43, f(Z_1) = 152889.3, f* = 142162.45, the rank 48 of the limit, that f decreases at each
step and that the gap is below 10^-2 after 100 steps."""

import math

import numpy as np

from _mcp import centre, digits, grid, mask, soft_impute
from mhb.figlib import WIDE, figure

X, _ = digits()
M = mask(12, X.shape, 0.5)
_, Y = centre(X, M)
LAM = grid(Y, M)[6]
STEPS = 150
Z, _, K, OBJ = soft_impute(Y, M, LAM, None, tol=0, maxit=400, trace=True)
_, _, _, MORE = soft_impute(Y, M, LAM, Z, tol=1e-16, maxit=6000, trace=True)
FSTAR = min(OBJ + MORE)
assert round(LAM, 2) == 25.43 and round(OBJ[0], 1) == 152889.3 and round(FSTAR, 2) == 142162.45 and K == 48
assert all(b <= a + 1e-9 for a, b in zip(OBJ, OBJ[1:]))
GAP = [o - FSTAR for o in OBJ[:STEPS]]
assert GAP[99] < 1e-2 and all(g > 0 for g in GAP)
lg = math.log10

ALT = ("A falling curve over the step from 1 to 150, with the gap to the optimal value on a log scale from 10^-6 to "
       "10^5 up. It starts near 10^4, falls almost along a straight line on the log scale, passes 10^-2 before step "
       "100 and is below 10^-6 at step 150.")


@figure("c5-mcp-soft-impute", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def descent(c):
    c.axes(0, 155, -6.3, 5, xlabel="k", ylabel=r"f(Z_k) - f^*", xticks=[1, 50, 100, 150],
           yticks=[-6, -4, -2, 0, 2, 4], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1", "10^{2}", "10^{4}"],
           origin=(0, -6.3), zero="", over=0.3)
    c.curve([(k + 1, lg(g)) for k, g in enumerate(GAP)], color="accent")
