"""C3, Chapter 3, fig:luc-growth-random. The mean growth factor of partial, rook and complete pivoting on random
matrices with independent standard normal entries.

For n = 10, 20, 50, 100, 200 and 500 the program draws 40, 40, 20, 20, 10 and 4 matrices with numpy's generator
default_rng(n), factors each with the three strategies of _luc.lu, and takes the means. It checks the means at
n = 10 and n = 500 (1.49 and 12.1, 1.17 and 6.88, 1.07 and 4.84) and the slopes 0.55, 0.46 and 0.39 of the lines
fitted to log10 of the means against log10 n."""

import math

import numpy as np

from _c3 import logaxes
from _luc import growth
from mhb.figlib import WIDE, figure

SAMPLES = ((10, 40), (20, 40), (50, 20), (100, 20), (200, 10), (500, 4))
STRATS = ("partial", "rook", "complete")
MEAN = {s: [] for s in STRATS}
for n, m in SAMPLES:
    rng = np.random.default_rng(n)
    g = {s: [] for s in STRATS}
    for _ in range(m):
        A = rng.standard_normal((n, n))
        for s in STRATS:
            g[s].append(growth(A, s))
    for s in STRATS:
        MEAN[s].append(float(np.mean(g[s])))
NS = [n for n, _ in SAMPLES]
FIT = {s: np.polyfit(np.log10(NS), np.log10(MEAN[s]), 1) for s in STRATS}
assert [round(MEAN[s][0], 2) for s in STRATS] == [1.49, 1.17, 1.07]
assert [round(MEAN[s][-1], 2) for s in STRATS] == [12.08, 6.88, 4.84]
assert [round(float(FIT[s][0]), 2) for s in STRATS] == [0.55, 0.46, 0.39]

ALT = ("A plot of the mean growth factor against n from 10 to 500, both on scales of powers of ten. Three rows of "
       "points rise along straight fitted lines: accent dots for partial pivoting from 1.49 to 12.1, grey circles "
       "for rook pivoting from 1.17 to 6.88, and black dots for complete pivoting from 1.07 to 4.84. The line of "
       "partial pivoting is the steepest and the line of complete pivoting the flattest.")

STYLE = {"partial": dict(r=1.7, color="accent"), "rook": dict(r=2.3, color="muted", hollow=True),
         "complete": dict(r=1.5, color="ink")}


@figure("c3-luc-growth-random", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def growth_random(c):
    logaxes(c, 0.9, 2.8, 0, 1.2, xlabel="n", ylabel=r"\rho_n", xticks=[1, 2], yticks=[0, 1], xticklabels=["10", "100"], yticklabels=["1", "10"], over=0.06,
            grid=False)
    for v in (20, 50, 200, 500):
        c.tick((math.log10(v), 0), (0, 1))
        c.label((math.log10(v), 0), str(v), pos="below", size="footnotesize", gap=2.6)
    for v in (2, 5):
        c.tick((0.9, math.log10(v)), (1, 0))
        c.label((0.9, math.log10(v)), str(v), pos="left", size="footnotesize", gap=2.6)
    for s in STRATS:
        a, b = FIT[s]
        col = STYLE[s]["color"]
        c.curve([(x, a * x + b) for x in (1.02, 2.75)], color=col, width=0.5)
        for n, m in zip(NS, MEAN[s]):
            c.point((math.log10(n), math.log10(m)), **STYLE[s])
        c.label((2.75, a * 2.75 + b), s, pos="right", math=False, size="footnotesize", color=col, gap=3)
