"""C3, Chapter 13, fig:pcd-ilut. GMRES without restarts and with right preconditioning on the centered
convection-diffusion matrix of the 31 by 31 grid with w = 40 and b = (1, ..., 1), as in the Go test TestILUT. Each
point gives the fill ratio (nnz of L without its unit diagonal plus nnz of U, over nnz of A) and the steps to a
relative residual of 1e-8. The program checks the steps 15, 10 and 9 of ILU(k) for k = 0, 1 and 2, the steps 13,
13, 9, 6 and 4 of ILUT for tau = 3e-2, 1e-2, 3e-3, 1e-3 and 1e-4, and the 68 steps without a preconditioner."""

import numpy as np

from _pcd import convdiff, fgmres, first_below, ilu, lu_solve, matvec, nnz
from mhb.figlib import WIDE, figure

A = convdiff(31, 40)
MV, B = matvec(A), np.ones(len(A))


def run(L, U):
    f = lu_solve(L, U)
    h = fgmres(MV, B, lambda j, v: f(v), 1e-8, 400)[0]
    return round((nnz(L) + nnz(U)) / nnz(A), 3), first_below(h, 1e-8)


NONE = first_below(fgmres(MV, B, lambda j, v: v.copy(), 1e-8, 400)[0], 1e-8)
LEVELS = [run(*ilu(A, level=k)) for k in (0, 1, 2)]
TAUS = (3e-2, 1e-2, 3e-3, 1e-3, 1e-4)
ILUT = [run(*ilu(A, tol=t)) for t in TAUS]
assert NONE == 68
assert LEVELS == [(1.0, 15), (1.385, 10), (1.756, 9)]
assert ILUT == [(1.192, 13), (1.378, 13), (1.917, 9), (2.778, 6), (4.472, 4)]
assert run(*ilu(A, tol=0.1)) == (0.205, 68)

ALT = ("A plot of GMRES steps against the fill ratio from 1 to 4.5. Three points for ILU(k) go from 15 steps at "
       "ratio 1 to 9 at 1.76. Five points for ILUT go from 13 steps at ratio 1.19 to 4 at 4.47.")


@figure("c3-pcd-ilut", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def ilut(c):
    c.axes(0.8, 4.7, 0, 17.5, xlabel="", ylabel="", xticks=[1, 2, 3, 4], yticks=[0, 4, 8, 12, 16],
           origin=(0.8, 0), grid=True, over=0.15)
    c.label((4.85, 0), "fill ratio", pos="below left", size="footnotesize", math=False)
    c.label((0.8, 17.6), "steps", pos="right", size="footnotesize", math=False)
    c.polyline(LEVELS, color="ink", width=0.8)
    c.polyline(ILUT, color="accent", width=0.8, dash="dashed")
    for k, p in enumerate(LEVELS):
        c.point(p, color="ink", r=1.6)
        c.label(p, f"k = {k}", pos="right" if k == 0 else "below left", size="footnotesize")
    for t, p in zip(TAUS, ILUT):
        c.point(p, color="accent", r=1.6, hollow=True)
    for t, p in zip(TAUS, ILUT):
        if t in (3e-2, 1e-3, 1e-4):
            e = {3e-2: "-2", 1e-3: "-3", 1e-4: "-4"}[t]
            lab = r"\tau = 3 \cdot 10^{-2}" if t == 3e-2 else rf"\tau = 10^{{{e}}}"
            c.label(p, lab, pos="above right", size="footnotesize", color="accent")
