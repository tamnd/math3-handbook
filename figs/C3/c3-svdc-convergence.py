"""C3, Chapter 5, fig:svdc-convergence. The Golub-Reinsch iteration on the 10 by 8 matrix whose entries are lcg(80, 3)
row by row: after each implicit QR step, the size of the last superdiagonal entry of the active block.

The program bidiagonalizes the matrix and runs the mirror of svd.GolubReinsch. It checks the numbers in the text:
16 steps for the 8 singular values, the active blocks end at f_7, f_7, f_7, f_6, ..., the first three values of
|f_7| are about 2e-3, 2e-8 and below 1e-22, and the singular values agree with LAPACK to a relative 1e-14. The Go
test TestConvergence checks the same steps and blocks."""

import math

import numpy as np

from _c3 import logaxes
from _svdc import EPS, bidiagonalize, golub_reinsch, lcg
from mhb.figlib import WIDE, figure

A = lcg(80, 3).reshape(10, 8)
D, E = bidiagonalize(A)
S, LAST, BLOCK = golub_reinsch(D, E)
assert len(LAST) == 16 and BLOCK == [7, 7, 7, 6, 6, 6, 5, 5, 5, 5, 4, 4, 3, 2, 2, 1]
assert 1.5e-3 < LAST[0] < 2.5e-3 and 1.5e-8 < LAST[1] < 2.5e-8 and LAST[2] < 1e-22
assert np.max(np.abs(S - np.linalg.svd(A, compute_uv=False)) / S) < 1e-14
assert 0.1 < abs(E[6]) < 1

RUNS = []
for k, b in enumerate(BLOCK):
    if not RUNS or RUNS[-1][0] != b:
        RUNS.append((b, []))
    RUNS[-1][1].append(k + 1)

ALT = ("A log plot of the size of the last superdiagonal entry of the active block against the step number from "
       "1 to 16, from 1 down to 10 to the -32. The steps fall into runs, one for each entry f7, f6, down to f1, "
       "separated by thin vertical lines. In each run the value drops steeply, from about 10 to the -3 to 10 "
       "to the -8 to below 10 to the -22 in the first run, and crosses the dashed line at the machine epsilon, "
       "where the entry is set to zero.")


@figure("c3-svdc-convergence", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def convergence(c):
    logaxes(c, 0, 17, -33, 0.5, xlabel=r"\text{step}", ylabel=r"\lvert f_{\mathrm{last}} \rvert",
            xticks=[1, 4, 8, 12, 16], yticks=[-32, -24, -16, -8, 0], xlog=False,
            xticklabels=["1", "4", "8", "12", "16"])
    t = math.log10(EPS)
    c.polyline([(0, t), (17, t)], color="ink", width=0.6, dash="dashed")
    c.label((16.9, t), r"\varepsilon_{\mathrm{mach}}", pos="above left", size="footnotesize", gap=2)
    for r, (b, steps) in enumerate(RUNS):
        pts = [(k, math.log10(LAST[k - 1])) for k in steps]
        if r > 0:
            x = steps[0] - 0.5
            c.polyline([(x, -33), (x, 0.5)], color="muted", width=0.4)
        if len(pts) > 1:
            c.polyline(pts, color="accent", width=0.9)
        for p in pts:
            c.point(p, r=1.5, color="accent")
        c.label(((steps[0] + steps[-1]) / 2, 0.2), f"f_{b}", pos="below", size="scriptsize", gap=2)
