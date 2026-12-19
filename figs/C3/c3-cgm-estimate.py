"""C3, Chapter 12, fig:cgm-estimate. CG on the 5-point system of the 31 by 31 grid with the right side from the
generator, as in the Go test TestEstimate. The curves are the true energy norm of the error ||e_k||_A, computed with
the direct solution, and the estimate (alpha_k ||r_k||^2 + ... + alpha_{k+3} ||r_{k+3}||^2)^(1/2) with the delay
d = 4, both divided by ||e_0||_A. The program checks that the estimate never exceeds the error, and that the ratio of
the two stays between 0.59 and 1 while the error is above 1e-10."""

import math

import numpy as np

from _arn import grid_op, lcg, ylog_axes
from _cgm import cg, model_solve
from mhb.figlib import WIDE, figure

M, D = 31, 4
B = lcg(M * M)
ERR, ALPHA, RR = cg(grid_op(M), B, 120, model_solve(M, B))
EST = [math.sqrt(sum(ALPHA[j] * RR[j] for j in range(k, k + D))) for k in range(len(ALPHA) - D + 1)]
E0 = ERR[0]
KEEP = [k for k in range(len(EST)) if ERR[k] / E0 > 1e-10]
RATIO = [EST[k] / ERR[k] for k in KEEP]
assert all(r <= 1 + 1e-8 for r in RATIO) and 0.59 <= min(RATIO) < 0.6

ALT = ("A plot on a log scale of the energy norm of the error of CG and of its estimate with delay 4 against "
       "the step k from 0 to 110. The dashed estimate lies under the error curve, a little below it up to step "
       "40 and almost on it after that, down to 10^{-10}.")


@figure("c3-cgm-estimate", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def estimate(c):
    ylog_axes(c, 0, 111, -10, 0.3, "k", "", [0, 20, 40, 60, 80, 100], [-10, -8, -6, -4, -2, 0], over=0.3)
    c.polyline([(k, math.log10(ERR[k] / E0)) for k in KEEP], color="ink", width=1.0)
    c.polyline([(k, math.log10(EST[k] / E0)) for k in KEEP], color="accent", width=1.1, dash="dashed")
    c.label((60, math.log10(ERR[60] / E0)), r"\lVert e_k \rVert_A", pos="above right", size="footnotesize")
    c.label((40, math.log10(EST[40] / E0)), "estimate", pos="below left", size="footnotesize", color="accent",
            math=False)
