"""P3, Chapter 5, fig:wconv-slutsky. The t statistic of normal samples against the normal density.

For n = 5, 30 and 200, the program draws 20000 samples of n standard normal values with numpy's default generator
and the seed 3, and computes T = sqrt(n) * mean / s with the sample standard deviation s. The histogram of T over
[-4, 4] with bins of width 0.25 is drawn against the normal density (dashed). The program checks that the fraction
of |T| > 1.96 falls toward 0.05: above 0.1 for n = 5 and below 0.065 for n = 200.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

NS = (5, 30, 200)
REPS, W = 20000, 0.25
EDGES = np.arange(-4, 4 + W / 2, W)
rng = np.random.default_rng(3)
DATA = []
for n in NS:
    x = rng.standard_normal((REPS, n))
    t = math.sqrt(n) * x.mean(axis=1) / x.std(axis=1, ddof=1)
    DATA.append((np.histogram(t, bins=EDGES)[0] / (REPS * W), float(np.mean(np.abs(t) > 1.96))))
assert DATA[0][1] > 0.1 and DATA[2][1] < 0.065


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


ALT = ("Three histograms over -4 to 4 under a dashed bell curve. For n = 5 the histogram is lower in the middle and "
       "has heavier tails than the curve. For n = 30 and n = 200 it matches the curve closely.")


@figure("p3-wconv-slutsky", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def slutsky(*cs):
    for cv, n, (dens, frac) in zip(cs, NS, DATA):
        cv.axes(-4, 4, 0, 0.45, xlabel="t", ylabel="", xticks=[-2, 0, 2], yticks=[0.2, 0.4], origin=(-4, 0),
                over=0.5)
        pts = [(float(EDGES[0]), 0.0)]
        for i, h in enumerate(dens):
            pts += [(float(EDGES[i]), float(h)), (float(EDGES[i + 1]), float(h))]
        pts.append((float(EDGES[-1]), 0.0))
        cv.region(pts, color="accent")
        cv.path(pts, color="accent", width=0.5)
        cv.function(phi, -4, 4, color="ink", width=0.7, dash="dashed")
        cv.caption = rf"$n = {n}$, $\lvert T \rvert > 1.96$: ${frac:.3f}$"
