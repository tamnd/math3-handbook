"""P4, Chapter 1, fig:kext-exchangeable. Simulated runs of Polya's urn and the law of the limit fraction.

numpy seed 5. The urn starts with one red and one black ball, and each draw adds a ball of the colour drawn. 5000 runs
of 2000 draws run side by side. Panel (a) draws the fraction of red balls after each draw for the first ten runs.
Panel (b) draws a histogram of the fraction after 2000 draws over the 5000 runs, with ten bins, against the uniform
density 1. The program checks that each bin is within 0.15 of 1 and that the Kolmogorov distance of the 5000
fractions from the uniform law is below 0.03.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(5)
RUNS, DRAWS, SHOW = 5000, 2000, 10
red = np.ones(RUNS)
TRACE = np.empty((SHOW, DRAWS + 1))
TRACE[:, 0] = 0.5
for n in range(DRAWS):
    red += rng.random(RUNS) < red / (n + 2)
    TRACE[:, n + 1] = red[:SHOW] / (n + 3)
FINAL = red / (DRAWS + 2)
H, _ = np.histogram(FINAL, bins=10, range=(0, 1))
DENS = H / (RUNS * 0.1)
xs = np.sort(FINAL)
KS = max(np.max(np.arange(1, RUNS + 1) / RUNS - xs), np.max(xs - np.arange(RUNS) / RUNS))
assert np.all(np.abs(DENS - 1) < 0.15)
assert KS < 0.03
assert TRACE.shape == (10, 2001)

ALT = ("Two panels. (a) Ten jagged curves that start at one half, swing widely over the first draws, and then "
       "level off, each at its own height between 0 and 1. (b) A histogram of ten bars of nearly equal height "
       "near 1, with a flat line at 1.")


@figure("p4-kext-exchangeable", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def exchangeable(a, b):
    a.axes(0, 2.05, 0, 1.05, xlabel="n", ylabel="", xticks=[1, 2], xticklabels=["1000", "2000"], yticks=[0.5, 1],
           over=0.06)
    idx = np.unique(np.concatenate([np.arange(0, 100), np.arange(100, DRAWS + 1, 10)]))
    for i in range(SHOW):
        a.curve(list(zip((idx / 1000).tolist(), TRACE[i, idx].tolist())), color="accent", width=0.6)
    a.caption = r"ten runs of $2000$ draws"
    b.axes(0, 1.05, 0, 1.4, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.04)
    for k, d in enumerate(DENS):
        lo, hi = k / 10, (k + 1) / 10
        b.region([(lo, 0), (hi, 0), (hi, float(d)), (lo, float(d))], color="accent", edge="accent", width=0.3)
    b.segment((0, 1), (1, 1), color="ink", width=0.8, dash="dashed")
    b.caption = r"the fraction after $2000$ draws, $5000$ runs"
