"""C1, Chapter 8, fig:itm-preconditioning. Iteration counts of CG and of CG preconditioned by IC(0).

The model problem with f = 1 on m x m grids, m = 16, 32, 64, 128 (h = 1/(m + 1)). The program runs the Python
copies of the Go functions CG and PCG with the IC(0) factor to the relative residual 1e-8 and plots the number of
steps against h on log scales. It checks that the counts are within 3 of the counts of the Go programs (28, 59,
119, 239 for CG and 17, 29, 52, 100 for IC(0)), and that the slopes between the last two grids are between -1.1
and -0.85: both counts grow like 1/h, and IC(0) saves a factor between 1.6 and 2.5. The Jacobi preconditioner is
not drawn: the diagonal of the model problem is constant, so it changes nothing."""

import math

from _itm import apply, cg, ic0, ones
from mhb.figlib import WIDE, figure

MS = [16, 32, 64, 128]
GO = {"CG": [28, 59, 119, 239], "IC": [17, 29, 52, 100]}
STEPS = {"CG": [], "IC": []}
for m in MS:
    b = ones(m)
    A = lambda x, m=m: apply(x, m)  # noqa: E731
    STEPS["CG"].append(len(cg(A, b, 2000, tol=1e-8)[1]) - 1)
    STEPS["IC"].append(len(cg(A, b, 2000, tol=1e-8, M=ic0(m))[1]) - 1)
for k in STEPS:
    assert all(abs(a - g) <= 3 for a, g in zip(STEPS[k], GO[k])), (k, STEPS[k])
    hs = [1 / (m + 1) for m in MS]
    slope = math.log(STEPS[k][-1] / STEPS[k][-2]) / math.log(hs[-1] / hs[-2])
    assert -1.1 < slope < -0.85, (k, slope)
assert all(1.6 < a / b < 2.5 for a, b in zip(STEPS["CG"], STEPS["IC"]))

ALT = ("A plot on log scales of the number of steps to reach a residual of 10^-8 against the mesh width h, for "
       "h from about 1/129 to 1/17. Two nearly straight parallel lines of slope -1, with four points each: CG in "
       "black, from 28 steps at h = 1/17 to 239 steps at h = 1/129, and CG with the incomplete Cholesky "
       "preconditioner in the accent colour, from 17 to 100 steps.")


@figure("c1-itm-preconditioning", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def precond(c):
    c.axes(-2.25, -1.1, 1.0, 2.6, xlabel="h", ylabel="k", xticks=[math.log10(1 / (m + 1)) for m in MS],
           yticks=[1, 1.5, 2, 2.5], xticklabels=[f"1/{m + 1}" for m in MS],
           yticklabels=["10", "", "100", ""], origin=(-2.25, 1.0), zero="", grid=True, over=0.05)
    for k, col, name in (("CG", "ink", "CG"), ("IC", "accent", "IC(0) preconditioned CG")):
        pts = [(math.log10(1 / (m + 1)), math.log10(s)) for m, s in zip(MS, STEPS[k])]
        c.polyline(pts, color=col, width=0.9)
        for p, s in zip(pts, STEPS[k]):
            c.point(p, r=1.8, color=col)
            c.label(p, str(s), pos="above right" if k == "CG" else "below left", math=False, size="footnotesize",
                    color=col, gap=2)
        c.label(pts[1], name, pos="above left" if k == "CG" else "below left", math=False, size="footnotesize",
                color=col, gap=10 if k == "CG" else 14)
