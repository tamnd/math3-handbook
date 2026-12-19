"""C3, Chapter 12, fig:cgm-opening. CG from x_0 = 0 on the 5-point system of the m by m grid for m = 15, 31 and 63,
with the right side from the generator of examples/C3/cg, as in the Go test TestModel. The curves are
||e_k||_A/||e_0||_A, and the dashed lines are the bounds 2/(sigma^k + sigma^-k) with kappa = cot^2(pi h/2). The
program checks that each curve stays under its bound until it reaches 1e-11, that it falls below 1e-6 at step 42,
83 and 166, and that 2 sigma^k falls below 1e-6 at step 74, 148 and 296."""

import math

import numpy as np

from _arn import grid_op, lcg, ylog_axes
from _cgm import bound, cg, first_below, model_kappa, model_solve
from mhb.figlib import WIDE, figure

RUNS = {}
for m in (15, 31, 63):
    b = lcg(m * m)
    err = cg(grid_op(m), b, 200, model_solve(m, b))[0]
    RUNS[m] = err / err[0]
KAPPA = {m: model_kappa(m) for m in RUNS}
assert [round(KAPPA[m], 1) for m in RUNS] == [103.1, 414.3, 1659.4]
for m, h in RUNS.items():
    assert all(v <= bound(KAPPA[m], k) for k, v in enumerate(h) if v > 1e-11)
assert [first_below(RUNS[m], 1e-6) for m in RUNS] == [42, 83, 166]
SIG = {m: (math.sqrt(KAPPA[m]) - 1) / (math.sqrt(KAPPA[m]) + 1) for m in RUNS}
assert [math.ceil(math.log(2e6) / math.log(1 / SIG[m])) for m in RUNS] == [74, 148, 296]

ALT = ("A plot on a log scale of the energy norm of the error of CG against the step k from 0 to 200, for grids "
       "of 15, 31 and 63 points a side. Each curve lies under a dashed straight bound line of its own. The curves "
       "fall below 10^{-6} at steps 42, 83 and 166, and they bend down while the bound lines stay straight.")


@figure("c3-cgm-opening", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def opening(c):
    ylog_axes(c, 0, 202, -12, 0.3, "k", "", [0, 50, 100, 150, 200], [-12, -9, -6, -3, 0], over=0.3)
    for m, col, at, pos in ((15, "accent", 30, "below left"), (31, "muted", 110, "above right"),
                            (63, "ink", 180, "above right")):
        h = RUNS[m]
        c.polyline([(k, math.log10(v)) for k, v in enumerate(h) if v > 1e-12], color=col, width=1.0)
        top = max(k for k in range(201) if bound(KAPPA[m], k) > 1e-12)
        c.polyline([(k, math.log10(bound(KAPPA[m], k))) for k in range(top + 1)], color=col, width=0.6,
                   dash="dashed")
        c.label((at, math.log10(h[at])), rf"m = {m}", pos=pos, size="footnotesize", color=col)
