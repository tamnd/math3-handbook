"""C3, Chapter 11, fig:gmr-restart. GMRES(m) for m = 5, 10, 20 and full GMRES on the convection-diffusion matrix
of the 30 by 30 grid with w = 5 (order 900) and b with all entries 1/30, as in the Go test TestRestart. The
program checks the products with A that each needs to reduce the residual by 1e-6: 244, 189, 127 and 77."""

import math

import numpy as np

from _arn import ylog_axes
from _gmr import convdiff, first_below, gmres
from mhb.figlib import WIDE, figure

A, _ = convdiff(30, 5)
B = np.full(900, 1 / 30)
MS = (5, 10, 20, 600)
RES = {m: gmres(A, B, m, 600, 1e-8)[0] for m in MS}
assert [first_below(RES[m], 1e-6) for m in MS] == [244, 189, 127, 77]

ALT = ("A plot on a log scale of the residual against the number of products with A, from 0 to 260, for four "
       "methods on a convection-diffusion matrix of order 900. Full GMRES reaches 10^{-6} after 77 products, "
       "GMRES(20) after 127, GMRES(10) after 189 and GMRES(5) after 244; the restarted curves bend at each "
       "restart, and the smaller m, the slower the descent.")


@figure("c3-gmr-restart", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def restart(c):
    ylog_axes(c, 0, 265, -8, 0.4, "", "", [0, 50, 100, 150, 200, 250], [-8, -6, -4, -2, 0], over=0.3)
    for m, col, name in ((5, "muted", "m = 5"), (10, "ink", "m = 10"), (20, "accent", "m = 20"),
                         (600, "ink", r"\text{full}")):
        h = RES[m] / RES[m][0]
        pts = [(k, math.log10(v)) for k, v in enumerate(h) if k <= 262]
        c.polyline(pts, color=col, width=0.9, dash="dashed" if m == 10 else "solid")
        if m == 5:
            c.label((205, -3.3), name, pos="right", size="footnotesize", color=col)
        else:
            c.label((first_below(h, 10 ** -5.5) + 5, -5.5), name, pos="right", size="footnotesize", color=col)
