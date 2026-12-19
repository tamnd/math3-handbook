"""C3, Chapter 13, fig:pcd-opening. Preconditioned CG from x_0 = 0 on the 5-point system of the 63 by 63 grid with
b = (1, ..., 1), as in the Go test TestOpening. The curves are ||r_k||/||b|| for no preconditioner, Jacobi, SSOR with
the SOR optimum omega = 2/(1 + sin(pi h)), IC(0) and MIC. The program checks that they fall below 1e-8 at steps 118,
118, 34, 51 and 36, and that the Jacobi curve is the CG curve, since the diagonal is constant."""

import math

import numpy as np

from _arn import ylog_axes
from _pcd import first_below, grid, ilu, jacobi, lu_solve, matvec, pcg, ssor
from mhb.figlib import WIDE, figure

M = 63
A = grid(M)
MV, B = matvec(A), np.ones(M * M)
OMEGA = 2 / (1 + math.sin(math.pi / (M + 1)))
PRECS = {
    "none": lambda r: r.copy(),
    "Jacobi": jacobi(A),
    "SSOR": ssor(A, OMEGA),
    "IC(0)": lu_solve(*ilu(A)),
    "MIC": lu_solve(*ilu(A, modified=True)),
}
RUNS = {name: pcg(MV, B, f, 1e-8, 2000)[0] for name, f in PRECS.items()}
assert round(OMEGA, 4) == 1.9065
assert [first_below(h, 1e-8) for h in RUNS.values()] == [118, 118, 34, 51, 36]
assert np.allclose(RUNS["none"], RUNS["Jacobi"], rtol=1e-8)

ALT = ("A plot on a log scale of the relative residual of preconditioned CG against the step k from 0 to 120 on "
       "the 63 by 63 grid. Plain CG and Jacobi give one curve, which reaches 10^{-8} at step 118. IC(0) reaches it "
       "at step 51, MIC at 36 and SSOR at 34.")


@figure("c3-pcd-opening", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def opening(c):
    ylog_axes(c, 0, 122, -8, 0.5, "k", "", [0, 20, 40, 60, 80, 100, 120], [-8, -6, -4, -2, 0], over=0.3)
    style = {"none": ("ink", 70, "above right"), "SSOR": ("accent", 22, "below left"),
             "IC(0)": ("muted", 40, "above right"), "MIC": ("accent", 30, "above right")}
    for name, (col, at, pos) in style.items():
        h = RUNS[name]
        c.polyline([(k, math.log10(v)) for k, v in enumerate(h)], color=col, width=1.0,
                   dash="dashed" if name == "MIC" else "solid")
        text = "CG, Jacobi" if name == "none" else name
        c.label((at, math.log10(h[at])), text, pos=pos, size="footnotesize", color=col, math=False)
