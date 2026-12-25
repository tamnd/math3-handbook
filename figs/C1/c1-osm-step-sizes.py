"""C1, Chapter 10, fig:osm-step-sizes. The step sizes that the Dormand-Prince pair chooses on the Arenstorf orbit over
one period, with tol = 1e-6 and tol = 1e-10, as in fig:osm-arenstorf, plotted against t on a scale of powers of ten.
Hollow dots mark the rejected steps of the run with tol = 1e-6. The program checks that, leaving out the first five
steps and the last one, the largest step is more than 200 times the smallest in both runs, and that the run with
tol = 1e-10 has no rejected step."""

import math

import numpy as np

from _c1 import logaxes
from _osm import ARENSTORF_T, ARENSTORF_Y0, arenstorf, dopri
from mhb.figlib import WIDE, figure

RUNS = {}
for tol in (1e-6, 1e-10):
    ts, _, ev, rej = dopri(arenstorf, 0, ARENSTORF_T, ARENSTORF_Y0, tol, 1e-3 if tol > 1e-8 else 1e-4)
    hs = np.diff(ts)
    inner = hs[5:-1]
    RUNS[tol] = (ts, hs, ev, rej, inner.max() / inner.min())
    assert inner.max() / inner.min() > 200, (tol, inner.max() / inner.min())
assert not RUNS[1e-10][3], len(RUNS[1e-10][3])

ALT = (f"A plot of the step size against t from 0 to 17, on a scale of powers of ten from 10^-4 to 1. Two curves "
       f"of the same shape. The upper one, for the tolerance 10^-6, stays between 0.09 and 0.3, with shallow dips "
       f"near t = 1, 6, 11 and 16 where the orbit passes nearest the earth; the lower one, for 10^-10, stays between "
       f"0.014 and 0.05. At both ends, where the orbit is close to the moon, the steps fall steeply, to 10^-3 and "
       f"1.4 x 10^-4. The {len(RUNS[1e-6][3])} hollow dots of rejected steps of the upper run sit mostly just "
       f"before the shallow dips and on the final steep fall.")


@figure("c1-osm-step-sizes", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, 0, 17.5, -4, 0, xlabel="t", ylabel="h", xticks=[0, 5, 10, 15], yticks=[-4, -3, -2, -1, 0], xlog=False,
            xticklabels=["0", "5", "10", "15"], over=0.3)
    for i, tol in enumerate((1e-6, 1e-10)):
        ts, hs, _, rej, _ = RUNS[tol]
        col = f"series{i + 1}"
        c.polyline([(t, math.log10(h)) for t, h in zip(ts[:-2], hs[:-1])], color=col, width=0.9,
                   dash="solid" if i == 0 else "dashed")
        if i == 0:
            for t, h in rej:
                c.point((t, math.log10(h)), r=1.2, color=col, hollow=True)
    c.label((4, math.log10(RUNS[1e-6][1][40])), "\\text{tol} = 10^{-6}", pos="above", size="footnotesize",
            color="series1", gap=3)
    c.label((4, -1.6), "\\text{tol} = 10^{-10}", pos="below", size="footnotesize", color="series2", gap=3)
