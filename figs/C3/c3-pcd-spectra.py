"""C3, Chapter 13, fig:pcd-spectra. The eigenvalues of the 5-point matrix A of the 15 by 15 grid and of M^-1 A for
the IC(0) factor M = L U, on a log scale. The program checks that the first lie in [0.0769, 7.923] with kappa =
103.1, that the second lie in [0.1202, 1.1976] with kappa = 9.96, and that 182 of the 225 exceed 0.9 and 218 lie in
(0.5, 1.5)."""

import math

import numpy as np

from _pcd import dense, grid, ilu
from _spm import pow10
from mhb.figlib import WIDE, figure

A = grid(15)
D = dense(A)
L, U = ilu(A)
EA = np.linalg.eigvalsh(D)
EM = np.sort(np.linalg.eigvals(np.linalg.solve((np.eye(225) + dense(L)) @ dense(U), D)).real)
assert [round(EA[0], 4), round(EA[-1], 3), round(EA[-1] / EA[0], 1)] == [0.0769, 7.923, 103.1]
assert [round(EM[0], 4), round(EM[-1], 4), round(EM[-1] / EM[0], 2)] == [0.1202, 1.1976, 9.96]
assert [int(np.sum(EM > 0.9)), int(np.sum((EM > 0.5) & (EM < 1.5)))] == [182, 218]

ALT = ("Two rows of short stems on a log scale from 0.05 to 10. The top row, for A, spreads its 225 eigenvalues "
       "from 0.077 to 7.9. The bottom row, for IC(0), runs from 0.12 to 1.2 and is dense near 1.")


@figure("c3-pcd-spectra", size=(WIDE, 1.5), aspect="auto", alt=ALT)
def spectra(c):
    x0, x1 = math.log10(0.05), 1.0
    for y, ev, name in ((1.4, EA, "A"), (0.2, EM, r"M^{-1} A")):
        c.path([(x0, y), (x1, y)], color="muted", width=0.4)
        for v in ev:
            c.segment((math.log10(v), y), (math.log10(v), y + 0.6), color="accent", width=0.3)
        c.label((x0, y + 0.3), name, pos="left", size="footnotesize")
    for k in (-1, 0, 1):
        c.tick((k, 0.2), (0, 1))
        c.label((k, 0.2), pow10(k), pos="below", size="footnotesize", gap=2.6)
