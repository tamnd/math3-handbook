"""C5, Chapter 8, fig:gmm-convergence. Simulated data: 200 points from N(0, 1) and 200 from N(Delta, 1), seed
20261221, for Delta = 4 and Delta = 1.5. EM with k = 2 from the weights 1/2, the means xbar - s and xbar + s and the
variances s^2, with s the sample standard deviation, runs until a step gains less than 10^-13. The panels show the
gap l* - l(theta_t) on a log scale against the step t, with l* the last value. The program checks the 50 and 3382
steps, the first steps 26 and 2288 with a gap below 10^-6, the rates 0.55 (steps 10 to 20) and 0.9986 (steps 100 to
200) by which the gap shrinks per step, and the weights and means of the two fits."""

import math

import numpy as np

from _gmm import FLOOR, em, sim1, start1
from mhb.figlib import FULL, figure

CASES = []
for gap, last, under, (a, b), rate, w, mu in [(4, 50, 26, (10, 20), 0.55, [0.485, 0.515], [0.05, 4.07]),
                                              (1.5, 3382, 2288, (100, 200), 0.9986, [0.769, 0.231], [0.45, 2.28])]:
    X = sim1(20261221, gap, 200)
    m, trace, steps = em(X, start1(X), 10000, FLOOR, 1e-13)
    assert steps == last
    best = trace[-1]
    gaps = [best - v for v in trace]
    assert next(t for t, d in enumerate(gaps) if d < 1e-6) == under
    assert round((gaps[b] / gaps[a]) ** (1 / (b - a)), 4 if gap < 2 else 2) == rate
    o = np.argsort(m.mu[:, 0])
    assert [round(v, 3) for v in m.w[o]] == w and [round(v, 2) for v in m.mu[o, 0]] == mu
    pts = [(t, math.log10(d)) for t, d in enumerate(gaps) if d > 0]
    assert all(-13 < y < 2.2 for _, y in pts)
    CASES.append((gap, pts, under, math.log10(gaps[under])))

ALT = ("Two plots of the gap to the final log-likelihood on a log scale against the step. Left, for two groups 4 "
       "apart: the gap falls along a straight line from about 100 to 10 to the minus 12 in 50 steps, and crosses the "
       "dotted level 10 to the minus 6 at step 26. Right, for two groups 1.5 apart: after a fall in the first "
       "step the gap stays near 0.2 for some hundred steps, then falls along a nearly flat straight line and "
       "crosses 10 to the minus 6 only at step 2288, of 3382.")


@figure("c5-gmm-convergence", size=(FULL, 2.1), panels=2, aspect="auto", share=False, alt=ALT)
def conv(a, b):
    # the steps are drawn in tens (left) and thousands (right), so that one overhang of the arrows suits both axes
    for c, (gap, pts, under, y), u, xt in zip((a, b), CASES, (10, 1000), ([10, 20, 30, 40, 50], [1000, 2000, 3000])):
        x1 = 5.2 if u == 10 else 3.5
        c.axes(0, x1, -13, 2.5, xlabel="t", ylabel=r"\ell^* - \ell", xticks=[x / u for x in xt],
               xticklabels=[str(x) for x in xt], yticks=[-12, -9, -6, -3, 0],
               yticklabels=["10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}", "1"], origin=(0, -13), zero="", over=0.3)
        c.segment((0, -6), (x1, -6), color="muted", width=0.5, dash="dotted")
        c.curve([(t / u, v) for t, v in pts])
        c.point((under / u, y), color="ink", hollow=True, r=2.0)
        c.caption = rf"$\Delta = {gap}$"
