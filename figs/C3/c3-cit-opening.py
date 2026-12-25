"""C3, Chapter 9, fig:cit-opening. The relative residuals of Jacobi, Gauss-Seidel, SOR with the best omega and
Chebyshev acceleration of Jacobi on the 5-point matrix of the 31 by 31 grid, with b the vector of ones and x0 = 0.

The program runs the four methods to the relative residual 1e-6 and checks the counts of steps against those of
examples/C3/classical: 2825, 1414, 94 and 147."""

import math

from _cit import history, optimal_omega
from _spm import logaxes
from mhb.figlib import WIDE, figure

M = 31
H = {k: history(M, k) for k in ("jacobi", "gs", "sor", "cheb")}
STEPS = {k: len(v) - 1 for k, v in H.items()}
assert STEPS == {"jacobi": 2825, "gs": 1414, "sor": 94, "cheb": 147}, STEPS
assert round(optimal_omega(math.cos(math.pi / 32)), 4) == 1.8215

ALT = ("A plot on log scales of the relative residual against the step, from step 1 to 3000 and from 1 down to 10 to "
       "the -6. All four curves start near 1. The curve of SOR with the best omega falls first and reaches 10 to the "
       "-6 at step 94, Chebyshev acceleration at step 147, Gauss-Seidel at step 1414 and Jacobi at step 2825. The "
       "curves of Jacobi and Gauss-Seidel are still at about 0.5 and 0.3 after a hundred steps.")

NAMES = {"jacobi": r"\text{Jacobi}", "gs": r"\text{Gauss-Seidel}", "sor": r"\text{SOR}", "cheb": r"\text{Chebyshev}"}
COLS = {"jacobi": "series1", "gs": "series2", "sor": "series3", "cheb": "series4"}


@figure("c3-cit-opening", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def opening(c):
    logaxes(c, 0, 3.6, -6.3, 0.2, xlabel="k", ylabel=r"\lVert r_k \rVert / \lVert b \rVert", xticks=[0, 1, 2, 3],
            yticks=[-6, -4, -2, 0])
    for key, hist in H.items():
        pts = [(math.log10(k), math.log10(r)) for k, r in enumerate(hist) if k >= 1]
        step = max(1, len(pts) // 300)
        c.polyline(pts[::step] + [pts[-1]], color=COLS[key], width=0.9)
        c.point(pts[-1], r=1.6, color=COLS[key])
        lev, side = {"sor": (-4, "left"), "cheb": (-4, "right"), "gs": (-5.2, "left"), "jacobi": (-1.5, "right")}[key]
        at = next(p for p in pts if p[1] <= lev)
        c.label(at, NAMES[key] + f"\\ {STEPS[key]}", pos=side, size="footnotesize", color=COLS[key], gap=4)
