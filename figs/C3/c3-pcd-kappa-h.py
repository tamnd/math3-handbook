"""C3, Chapter 13, fig:pcd-kappa-h. kappa(M^-1 A) for the 5-point matrix of the m by m grid, m = 7, 15, 31 and 63,
against 1/h = m + 1 on log scales, for M = I, IC(0), MIC and SSOR with the SOR optimum omega, from the dense
eigenvalues of C^-1 A C^-T with M = C C^T. The Go test TestKappa gets them from the Lanczos matrix of PCG. The
program checks the values at m = 63 (1659.4, 147.5, 19.58 and 16.20) and the ratios per halving of h: 3.24, 3.76 and
3.94 for IC(0), about 4 for M = I, and about 2 for MIC and SSOR."""

import math

import numpy as np

from _pcd import dense, factor_dense, grid, ilu, kappa, ssor_dense
from _spm import logaxes
from mhb.figlib import WIDE, figure

MS = (7, 15, 31, 63)
K = {"none": [], "IC(0)": [], "MIC": [], "SSOR": []}
for m in MS:
    A = grid(m)
    D = dense(A)
    K["none"].append(kappa(D, np.eye(m * m)))
    K["IC(0)"].append(kappa(D, factor_dense(*ilu(A))))
    K["MIC"].append(kappa(D, factor_dense(*ilu(A, modified=True))))
    K["SSOR"].append(kappa(D, ssor_dense(A, 2 / (1 + math.sin(math.pi / (m + 1))))))
assert [round(v[-1], 2) for v in K.values()] == [1659.38, 147.53, 19.58, 16.2]
assert [round(v, 3) for v in K["IC(0)"][:2]] == [3.074, 9.961] and round(K["IC(0)"][2], 2) == 37.48
assert [round(K["IC(0)"][i + 1] / K["IC(0)"][i], 2) for i in range(3)] == [3.24, 3.76, 3.94]
assert all(3.9 < K["none"][i + 1] / K["none"][i] < 4.1 for i in range(3))
assert all(1.8 < K[n][i + 1] / K[n][i] < 2.2 for n in ("MIC", "SSOR") for i in range(1, 3))

ALT = ("A log-log plot of the condition number against 1/h from 8 to 64 for four preconditioners. No "
       "preconditioner and IC(0) give lines of slope near 2, ending at 1659 and 147. MIC and SSOR give lines of slope 1, "
       "ending at 19.6 and 16.2.")


@figure("c3-pcd-kappa-h", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def kappa_h(c):
    logaxes(c, 0.8, 1.9, 0, 3.4, "1/h", r"\kappa", xticks=(), yticks=[0, 1, 2, 3], over=0.06)
    for m in MS:
        x = math.log10(m + 1)
        c.tick((x, 0), (0, 1))
        c.label((x, 0), str(m + 1), pos="below", size="footnotesize", gap=2.6)
    style = {"none": ("ink", "above left", 3), "IC(0)": ("muted", "above left", 3), "MIC": ("accent", "above left", 2),
             "SSOR": ("accent", "below right", 2)}
    for name, v in K.items():
        col, pos, at = style[name]
        pts = [(math.log10(m + 1), math.log10(k)) for m, k in zip(MS, v)]
        c.polyline(pts, color=col, width=1.0, dash="dashed" if name == "SSOR" else "solid")
        for p in pts:
            c.point(p, color=col, r=1.3)
        c.label(pts[at], name, pos=pos, size="footnotesize", color=col,
                math=False)
