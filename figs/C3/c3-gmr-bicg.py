"""C3, Chapter 11, fig:gmr-bicg. BiCG, QMR, BiCGSTAB and full GMRES on the convection-diffusion matrix of the 20 by
20 grid with w = 20 (order 400) and b with all entries 0.05, as in the Go test TestLanczosFamily. The residual
norms are plotted against the number of products with A or A^T: two per step for BiCG, QMR and BiCGSTAB, one for
GMRES. For QMR the plot shows the true residual ||b - A x_k||. The program checks that GMRES
reaches 1e-6 after 46 products, BiCGSTAB after 76, and BiCG and QMR after 100 to 110; the last two counts depend on
the rounding of the linear algebra library. It also checks that the BiCG residual rises to more than 300 times
||b||, that the QMR residual never grows by more than a factor 3 in a step, and that it stays below sqrt(k + 1)
times the quasi-residual."""

import math

import numpy as np

from _arn import ylog_axes
from _gmr import bicg, bicgstab, convdiff, first_below, gmres, qmr, qmr_true
from mhb.figlib import WIDE, figure

A, AT = convdiff(20, 20)
B = np.full(400, 0.05)
RB, _ = bicg(A, AT, B, 200, 1e-10)
RS, _ = bicgstab(A, B, 200, 1e-10)
RQQ, _ = qmr(A, AT, B, 200, 1e-10)
RQ = qmr_true(A, AT, B, len(RQQ) - 1)
RG, _ = gmres(A, B, 400, 400, 1e-10)
assert first_below(RG, 1e-6) == 46 and 2 * first_below(RS, 1e-6) == 76
assert all(100 <= 2 * first_below(r, 1e-6) <= 110 for r in (RB, RQ))
assert 300 < RB.max() / RB[0] < 330
assert (RQ[1:] / RQ[:-1]).max() < 3
assert all(RQ[k] <= math.sqrt(k + 1) * RQQ[k] * (1 + 1e-8) for k in range(len(RQ)))

ALT = ("A plot on a log scale of the residual against the number of products with A or A^T, from 0 to 120. GMRES "
       "falls smoothly and reaches 10^{-6} after 46 products. BiCGSTAB first rises to about 10, then falls with "
       "jumps and reaches it after 76. BiCG jumps up and down by large factors, rising above 10^2 near the start, "
       "and reaches 10^{-6} after about 105. QMR follows the same trend as BiCG with far smaller jumps, and reaches it "
       "at about the same place.")


@figure("c3-gmr-bicg", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def bicg_fig(c):
    ylog_axes(c, 0, 122, -10, 3, "", "", [0, 20, 40, 60, 80, 100, 120], [-10, -8, -6, -4, -2, 0, 2], over=0.3)
    for h, per, col, dash, name, at, pos in ((RB, 2, "muted", "solid", "BiCG", (34, 2.5), "above"),
                                             (RQ, 2, "ink", "solid", "QMR", (50, 0), "above"),
                                             (RS, 2, "accent", "dashed", "BiCGSTAB", (79, -8.3), "right"),
                                             (RG, 1, "accent", "solid", "GMRES", (40, -6), "left")):
        h = h / h[0]
        pts = []
        for k, v in enumerate(h):
            if per * k > 120:
                break
            pts.append((per * k, math.log10(max(v, 1e-10))))
            if v <= 1e-10:
                break
        c.polyline(pts, color=col, width=0.9, dash=dash)
        c.label(at, name, pos=pos, size="footnotesize", color=col, math=False)
