"""C3, Chapter 3, fig:luc-refinement. Refinement with LU in single precision and residuals in double precision
on matrices of order 100 with kappa_2 = 1e2, 1e6 and 1e10.

The curves are the relative errors ||x_k - x||_inf / ||x||_inf that TestRefine of examples/C3/lu prints, copied
below as GO. The program checks the claims of the caption on them: the first two runs reach the error of LU in
double precision on the same systems (1.7e-15 and 6.7e-12, also from TestRefine) at steps 2 and 3, and the third
starts above 1 and is still above 1 at step 10. It then repeats the experiment with its own random matrices,
built the same way with numpy's generator default_rng(1) and _luc.refine, and checks the same pattern: the first
two runs are below 1e-14 and 1e-10 by step 3, and the third run is not below 1e-2 at any step."""

import math

import numpy as np

from _c3 import U, logaxes
from _luc import refine, test_matrix
from mhb.figlib import WIDE, figure

GO = {
    2: [9.2e-07, 1.6e-12, 9.7e-16, 6.4e-16, 7.5e-16, 9.8e-16, 6e-16, 9e-16, 1.1e-15, 1.1e-15, 1.1e-15],
    6: [0.0011, 2e-07, 3.8e-11, 5.8e-12, 4.8e-12, 3.2e-12, 6.5e-12, 6.1e-12, 5.2e-12, 4.1e-12, 7.4e-12],
    10: [46, 41, 25, 30, 14, 11, 11, 8.7, 6.2, 4.9, 3.6],
}
DOUBLE = {2: 1.7e-15, 6: 6.7e-12}
assert GO[2][1] > DOUBLE[2] >= GO[2][2] and max(GO[2][2:]) < 1e-14
assert GO[6][2] > DOUBLE[6] >= GO[6][3] and max(GO[6][3:]) < 1e-11
assert min(GO[10]) > 1

rng = np.random.default_rng(1)
OWN = {}
for k in (2, 6, 10):
    A = test_matrix(100, 10.0 ** k, rng)
    x = rng.standard_normal(100)
    OWN[k] = refine(A, A @ x, x, 10)
assert max(OWN[2][3:]) < 1e-14 and max(OWN[6][3:]) < 1e-10 and min(OWN[10]) > 1e-2

ALT = ("A plot of the relative error against the step k from 0 to 10, on a scale of powers of ten from 10 to the "
       "-17 to 10 squared. The accent curve for kappa = 10 squared falls from 10 to the -6 to about 10 to the -15 "
       "at step 2 and stays there. The black curve for kappa = 10 to the 6 falls from 10 to the -3 to about 10 to "
       "the -11.5 at step 3 and stays there. The grey curve for kappa = 10 to the 10 starts at 46 and falls slowly "
       "to 3.6, above 1. A dashed line marks the unit roundoff u.")


@figure("c3-luc-refinement", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def refinement(c):
    logaxes(c, 0, 10.4, -17, 2.5, xlabel="k", xticks=[0, 2, 4, 6, 8, 10], xlog=False,
            yticks=[-16, -12, -8, -4, 0], ylabel=r"\text{error}", over=0.3)
    c.curve([(0, math.log10(U)), (10.4, math.log10(U))], color="ink", width=0.5, dash="dashed")
    c.label((0.2, math.log10(U)), "u", pos="above right", size="footnotesize", gap=3)
    for k, col, lab, pos in ((2, "accent", r"\kappa_2 = 10^{2}", "above left"),
                             (6, "ink", r"\kappa_2 = 10^{6}", "above left"),
                             (10, "muted", r"\kappa_2 = 10^{10}", "below left")):
        pts = [(i, math.log10(e)) for i, e in enumerate(GO[k])]
        c.polyline(pts, color=col, width=0.9)
        for p in pts:
            c.point(p, r=1.4, color=col)
        c.label(pts[-1], lab, pos=pos, size="footnotesize", color=col, gap=5)
