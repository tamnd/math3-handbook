"""C5, Chapter 12, fig:mcp-als. Alternating least squares on the centred digits with the entries hidden by the mask
of seed 12 at the fraction 1/2, at the third penalty lam_3 = 105.90 of the path, with k = 12, 16 and 20 columns,
each from the 20 starts V_0 of the standard normal numbers of the seeds 1 to 20. The curves are F(U_t, V_t) - f* on
a log scale, where f* is the value of soft-impute at lam_3, run along the path to the change 10^-13. The program
checks f* = 406745.80 and the rank 16 of the soft-impute solution, that F decreases at each step and stays above
f*, the gaps 362.7, 8.7e-5 and 8.0e-3 after 100 steps from the seed 1, and the ranges of the gaps after 100 steps
over the 20 starts: 362.70 to 362.75 for k = 12, 1.1e-7 to 2.9 for k = 16 and 3.6e-3 to 8.7e-3 for k = 20."""

import math

from _jll import Rng
from _mcp import als, centre, digits, grid, mask, soft_impute
from mhb.figlib import WIDE, figure

X, _ = digits()
M = mask(12, X.shape, 0.5)
_, Y = centre(X, M)
LAMS = grid(Y, M)
Z = None
for lam in LAMS[:3]:
    Z, _, RANK, OBJ = soft_impute(Y, M, lam, Z, tol=1e-13, maxit=3000, trace=True)
FSTAR = OBJ[-1]
assert round(LAMS[2], 2) == 105.90 and round(FSTAR, 2) == 406745.80 and RANK == 16
STEPS, STARTS = 100, 20
GAPS = {}
for k in (12, 16, 20):
    GAPS[k] = []
    for s in range(1, STARTS + 1):
        _, _, objs = als(Y, M, k, LAMS[2], Rng(s).normals(64 * k).reshape(64, k), STEPS)
        assert all(b <= a + 1e-9 for a, b in zip(objs, objs[1:]))
        GAPS[k].append([o - FSTAR for o in objs])
        assert all(g > 0 for g in GAPS[k][-1])
assert round(GAPS[12][0][-1], 1) == 362.7 and 8.6e-5 < GAPS[16][0][-1] < 8.8e-5 and 7.9e-3 < GAPS[20][0][-1] < 8.1e-3
END = {k: [g[-1] for g in GAPS[k]] for k in GAPS}
assert round(min(END[12]), 2) == 362.70 and round(max(END[12]), 2) == 362.75
assert 1.05e-7 < min(END[16]) < 1.15e-7 and round(max(END[16]), 1) == 2.9
assert 3.55e-3 < min(END[20]) < 3.65e-3 and 8.65e-3 < max(END[20]) < 8.75e-3
lg = math.log10

ALT = ("Sixty falling curves over the step from 1 to 100, twenty for each number of columns, with the gap to the "
       "optimal value of the convex problem on a log scale. All start near 10^5. The curves for 12 columns level off "
       "together at 363. The curves for 16 columns, the rank of the solution, spread out: most fall below 10^-2, and "
       "two stay on a plateau longer and end near 3 and 0.04. The curves for 20 columns stay together and end below "
       "10^-2.")


@figure("c5-mcp-als", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def descent(c):
    c.axes(0, 114, -7.5, 5.4, xlabel="t", ylabel=r"F - f^*", xticks=[1, 25, 50, 75, 100],
           yticks=[-6, -4, -2, 0, 2, 4], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1", "10^{2}", "10^{4}"],
           origin=(0, -7.5), zero="", over=0.3)
    style = ((12, "series1", "solid"), (16, "series2", "dashed"), (20, "series3", "dotted"))
    for k, colour, dash in style:
        for g in GAPS[k]:
            c.curve([(t + 1, lg(x)) for t, x in enumerate(g)], color=colour, dash=dash, width=0.5)
    c.label((101, 2.56), "k = 12", pos="right", color="series1", size="scriptsize")
    c.label((101, -4.5), "k = 16", pos="right", color="series2", size="scriptsize")
    c.label((101, -2.25), "k = 20", pos="right", color="series3", size="scriptsize")
