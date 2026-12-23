"""P8, Chapter 5, fig:lsi-coupling. Two laws on the points 1 to 5 and a coupling with the least cost.

The cost of the pair (x, y) is |x - y|. The coupling joins the quantiles of the two laws. The program checks its
marginals, its cost 0.75, and that no coupling is cheaper: the cost is the sum of |F - G| over the distribution
functions, which is a lower bound by the 1-Lipschitz function with the slopes sign(G - F).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

NU = np.array([0.35, 0.25, 0.20, 0.10, 0.10])
MU = np.array([0.10, 0.25, 0.25, 0.25, 0.15])
assert math.isclose(NU.sum(), 1) and math.isclose(MU.sum(), 1)
PLAN = np.zeros((5, 5))
left, right = NU.copy(), MU.copy()
i = j = 0
while i < 5 and j < 5:
    m = min(left[i], right[j])
    PLAN[i, j] += m
    left[i] -= m
    right[j] -= m
    if left[i] < 1e-12:
        i += 1
    else:
        j += 1
assert np.allclose(PLAN.sum(axis=1), NU) and np.allclose(PLAN.sum(axis=0), MU)
D = np.abs(np.subtract.outer(np.arange(5), np.arange(5)))
COST = (PLAN * D).sum()
GAP = np.cumsum(NU) - np.cumsum(MU)
F = np.concatenate([[0], np.cumsum(-np.sign(GAP[:4]))])
assert math.isclose(COST, 0.75, abs_tol=1e-9) and math.isclose(np.abs(GAP).sum(), COST, abs_tol=1e-9), COST
assert np.all(np.abs(np.subtract.outer(F, F)) <= D) and math.isclose(F @ NU - F @ MU, COST, abs_tol=1e-9)

ALT = ("Two panels. (a) Pairs of bars at the points 1 to 5. The left bars, nu, fall from 0.35 to 0.1. The right bars, "
       "mu, are 0.1, then three times 0.25, then 0.15. (b) A grid with x and y from 1 to 5. Discs on or above the "
       "thin diagonal line show the mass that goes from x to y.")


@figure("p8-lsi-coupling", size=(FULL, 2.3), panels=2, share=False, aspect="auto", ratios=(1.35, 1), alt=ALT)
def coupling(a, b):
    a.axes(0.4, 5.7, 0, 0.4, xlabel="", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.1, 0.2, 0.3],
           yticklabels=["0.1", "0.2", "0.3"], origin=(0.4, 0), over=0.03)
    for k in range(5):
        for x, h, col in ((k + 1 - 0.3, NU[k], "accent"), (k + 1, MU[k], "muted")):
            a.region([(x, 0), (x + 0.3, 0), (x + 0.3, h), (x, h)], color=col)
    b.axes(0.4, 5.6, 0.4, 5.6, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3, 4, 5],
           origin=(0.4, 0.4), over=0.03)
    b.segment((0.5, 0.5), (5.5, 5.5), color="muted", width=0.5)
    for x in range(5):
        for y in range(5):
            if PLAN[x, y] > 1e-9:
                b.point((x + 1, y + 1), color="accent", r=15 * math.sqrt(PLAN[x, y]))
    a.caption = r"the masses of $\nu$ and $\mu$"
    b.caption = "a coupling"
