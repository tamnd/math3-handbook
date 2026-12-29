"""P6, Chapter 12, fig:fkac-killing. The weights of the formula of Feynman and Kac for V(x) = x^2.

The paths of FeynmanKacMC of examples/P6/feynmankac with the seed 122: 10000 Brownian paths from 0 on [0, 1] with
1000 steps each, and the weights exp(-int_0^1 B_s^2 ds) by the trapezoid rule. (a) The first 20 paths, each in the
first series colour mixed with white, with the share of colour equal to its weight, and the faint ones drawn first.
(b) The histogram of the 10000 weights in bins of width 0.025, as a density, with the exact mean
(cosh sqrt 2)^{-1/2} = 0.6776 as a dashed line. The program checks the mean 0.6826 and the standard error 0.0024 of
ex:fkac-quadratic.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _fkac import bars, fk_paths

N, PATHS = 1000, 10000
FIRST, W = fk_paths(122, N, PATHS)
FIRST = FIRST[:20]
TIMES = np.linspace(0, 1, N + 1)
H = 1.0 / N
WEIGHTS = [math.exp(-0.5 * H * float((p[:-1] ** 2 + p[1:] ** 2).sum())) for p in FIRST]
EXACT = 1 / math.sqrt(math.cosh(math.sqrt(2)))
EDGES = np.linspace(0, 1, 41)
HEIGHTS = np.histogram(W, EDGES)[0] / (PATHS * 0.025)
SE = math.sqrt(((W * W).mean() - W.mean() ** 2) / PATHS)

assert abs(W.mean() - 0.6826) < 5e-5 and abs(SE - 0.0024) < 5e-5 and abs(EXACT - 0.6776) < 5e-5
assert np.allclose(WEIGHTS, W[:20])
assert 0.31 < min(WEIGHTS) and max(WEIGHTS) < 0.93 and W.max() < 1 and HEIGHTS.max() < 3.3
assert -2.2 < min(p.min() for p in FIRST) and max(p.max() for p in FIRST) < 1.6

ALT = ("Two panels. The first one shows 20 ragged paths from 0 over the times from 0 to 1, between about -2.1 and "
       "1.6. Paths that stay near 0 are drawn dark, and paths that wander far, down to about -2.1, are faint. The "
       "second one is a histogram of the weights from 0 to 1: it is low on the left and rises to a peak of about "
       "3.1 just below 1, and a dashed vertical line marks the mean 0.6776.")


@figure("p6-fkac-killing", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def killing(a, b):
    a.axes(0, 1, -2.2, 1.7, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-2, -1, 0, 1], over=0.06, zero="",
           origin=(0, -2.2))
    for i in sorted(range(20), key=lambda i: WEIGHTS[i]):
        pts = [(round(float(t), 4), round(float(x), 4)) for t, x in zip(TIMES[::4], FIRST[i][::4])]
        a.curve(pts, color=f"series1!{round(100 * WEIGHTS[i])}", width=0.5)
    b.axes(0, 1, 0, 3.4, xlabel="w", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3], over=0.06, zero="0")
    bars(b, EDGES, [round(float(y), 4) for y in HEIGHTS], color="series1")
    b.path([(round(EXACT, 4), 0), (round(EXACT, 4), 3.4)], color="ink", width=0.7, dash="dashed")
    b.label((round(EXACT, 4), 3.4), "0.6776", pos="left", size="footnotesize")
