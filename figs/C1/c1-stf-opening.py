"""C1, Chapter 12, fig:stf-opening. The equation y' = -lam (y - cos t) - sin t, y(0) = 1, has the solution y = cos t
for every lam. The program solves it on [0, 10] with the Dormand-Prince pair and with the Radau IIA method of order 5,
both with step size control at the tolerance 1e-6, for lam = 1, 10, ..., 10^4, and counts the accepted steps. It
checks that both end within 2e-6 of cos 10, that the Dormand-Prince count is at least 2 lam for lam >= 100 (the step
stays near the stability limit 3.3 / lam), and that Radau never needs more than 30 steps."""

import math

import numpy as np

from _c1 import logaxes
from _osm import dopri
from _stf import radau
from mhb.figlib import WIDE, figure

LAMS = [1, 10, 100, 1000, 10000]
DP, RA = [], []
for lam in LAMS:
    f = lambda t, y, lam=lam: np.array([-lam * (y[0] - math.cos(t)) - math.sin(t)])
    jac = lambda t, y, lam=lam: np.array([[-float(lam)]])
    ts, ys, ev, rej = dopri(f, 0, 10, np.array([1.0]), 1e-6, 0.01)
    assert abs(ys[-1][0] - math.cos(10)) < 2e-6
    DP.append(len(ts) - 1)
    ts, ys, hs, ev, rej = radau(f, jac, 0, 10, [1.0], 1e-6, 1e-6, 0.01)
    assert abs(ys[-1][0] - math.cos(10)) < 2e-6
    RA.append(len(hs))
for lam, n in zip(LAMS, DP):
    if lam >= 100:
        assert n >= 2 * lam, (lam, n)
assert max(RA) <= 30, RA

ALT = ("A plot of the number of steps against lambda from 1 to 10^4, both on scales of powers of ten. The "
       f"Dormand-Prince line rises from {DP[0]} steps at lambda = 1 to {DP[-1]} at lambda = 10^4, close to a "
       f"straight line of slope 1 after lambda = 100. The Radau IIA line stays between {min(RA)} and {max(RA)} "
       "steps.")


@figure("c1-stf-opening", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, 0, 4, 0, 5, xlabel="\\lambda", ylabel="\\text{steps}", xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 2, 3, 4, 5],
            over=0.1)
    for i, (name, v) in enumerate((("Dormand-Prince", DP), ("Radau IIA", RA))):
        col = f"series{i + 1}"
        pts = [(math.log10(l), math.log10(n)) for l, n in zip(LAMS, v)]
        c.polyline(pts, color=col, width=1.0)
        for q in pts:
            c.point(q, r=1.1, color=col)
        c.label(pts[2], f"\\text{{{name}}}", pos="above left" if i == 0 else "above", size="footnotesize",
                color=col, gap=4)
