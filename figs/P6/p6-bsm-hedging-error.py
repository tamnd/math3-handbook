"""P6, Chapter 11, fig:bsm-hedging-error. The error of a hedge at n dates.

Histograms of the error V_T - (S_T - K)^+ of the delta hedge of the call of Section 11.1, rebalanced at n = 12, 52
and 252 dates, over 10000 paths under P with mu = 0.1, from SplitMix64 with the seeds 1102, 1103 and 1104, as in
HedgeErrors of examples/P6/blackscholes. The bins have the width 0.25 on [-6, 6]; the 59 errors outside this range for
n = 12 and the 2 for n = 52 are left out. The program checks the means and the standard deviations of Section 11.6.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bsm import bars, hedge

NS = (12, 52, 252)
SDS = (1.8652, 0.9270, 0.4392)
MEANS = (-0.0032, -0.0111, 0.0012)
EDGES = np.linspace(-6, 6, 49)
ERRORS = []
for i, n in enumerate(NS):
    _, value, price = hedge(1102 + i, 10000, n)
    ERRORS.append(value[:, -1] - price[:, -1])
HEIGHTS = [np.histogram(e, EDGES)[0] / (len(e) * 0.25) for e in ERRORS]

for e, sd, mean in zip(ERRORS, SDS, MEANS):
    assert abs(e.std(ddof=1) - sd) < 5e-4 and abs(e.mean() - mean) < 5e-4
assert [int((np.abs(e) > 6).sum()) for e in ERRORS] == [59, 2, 0]
assert max(h.max() for h in HEIGHTS) < 1.2

ALT = ("Three panels of histograms, (a) for 12, (b) for 52 and (c) for 252 dates, with the same horizontal axis "
       "from -6 to 6. All three are centred at 0. The first one is wide and low, reaching about 0.27; the second one "
       "is narrower and higher, at about 0.54; the third one is a tall narrow spike near 0, reaching just above 1. "
       "The 59 errors of panel (a) and the 2 errors of panel (b) that lie outside -6 to 6 are not drawn.")


@figure("p6-bsm-hedging-error", size=(FULL, 1.9), panels=3, share=True, aspect="auto", alt=ALT)
def errors(*panels):
    for c, h in zip(panels, HEIGHTS):
        c.axes(-6, 6, 0, 1.2, xlabel="", ylabel="", xticks=[-6, -3, 0, 3, 6], yticks=[0.5, 1], over=0.3,
               origin=(-6, 0), zero="")
        bars(c, EDGES, [round(float(y), 4) for y in h], color="series1")
