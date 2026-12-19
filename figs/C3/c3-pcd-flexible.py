"""C3, Chapter 13, fig:pcd-flexible. GMRES on the convection-diffusion matrix of fig:pcd-ilut (m = 31, w = 40, b = (1,
..., 1)) against the outer step: right preconditioned by ILU(0), and flexible GMRES whose preconditioner at each step
is 5 steps of GMRES from 0, with ILU(0) or with none, as in the Go test TestFlexible. The program checks that the
relative residual falls below 1e-8 at steps 15, 5 and 19, and that the true residuals of the results agree."""

import math

import numpy as np

from _arn import ylog_axes
from _pcd import convdiff, fgmres, first_below, ilu, lu_solve, matvec
from mhb.figlib import WIDE, figure

A = convdiff(31, 40)
MV, B = matvec(A), np.ones(len(A))
F = lu_solve(*ilu(A))


def inner(prec):
    return lambda j, v: fgmres(MV, v, prec, 0.0, 5)[1]


RUNS = {
    "ILU(0)": fgmres(MV, B, lambda j, v: F(v), 1e-8, 400),
    "inner ILU(0)": fgmres(MV, B, inner(lambda i, u: F(u)), 1e-8, 400),
    "inner none": fgmres(MV, B, inner(lambda i, u: u.copy()), 1e-8, 400),
}
assert [first_below(h, 1e-8) for h, _ in RUNS.values()] == [15, 5, 19]
assert all(np.linalg.norm(B - MV(x)) < 1e-7 * np.linalg.norm(B) for _, x in RUNS.values())

ALT = ("A plot on a log scale of the GMRES residual against the outer step from 0 to 20. GMRES with ILU(0) reaches "
       "10^{-8} at step 15. Flexible GMRES with five inner ILU(0) GMRES steps needs 5 outer steps, and with five "
       "plain inner steps it needs 19.")


@figure("c3-pcd-flexible", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def flexible(c):
    ylog_axes(c, 0, 20.5, -10, 0.3, "", "", [0, 5, 10, 15, 20], [-10, -8, -6, -4, -2, 0], over=0.3)
    c.label((20.8, -10), "outer step", pos="above left", size="footnotesize", math=False)
    style = {"ILU(0)": ("ink", "solid", 11, "below left", "GMRES, ILU(0)"),
             "inner ILU(0)": ("accent", "solid", 5, "right", "FGMRES, inner ILU(0)"),
             "inner none": ("muted", "dashed", 8, "above right", "FGMRES, inner none")}
    for name, (h, _) in RUNS.items():
        col, dash, at, pos, text = style[name]
        c.polyline([(k, math.log10(v)) for k, v in enumerate(h) if v > 1e-10], color=col, width=1.0, dash=dash)
        for k, v in enumerate(h):
            c.point((k, math.log10(v)), color=col, r=1.1)
        c.label((at, math.log10(h[at])), text, pos=pos, size="footnotesize", color=col, math=False)
