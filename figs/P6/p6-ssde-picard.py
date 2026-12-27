"""P6, Chapter 5, fig:ssde-picard. Picard's iteration for dX = X dB from 1 on one path.

The increments of TestPicard in examples/P6/sde: SplitMix64 with the seed 7 and the Box-Muller transform, 2000 steps on
[0, 1]. On the grid the iterate X^{n+1} at the point k is 1 + sum_{j < k} X^n_j dB_j (alg:ssde-picard), and the limit
is the scheme of Euler and Maruyama, the product of the factors 1 + dB_j. (a) The iterates X^0, ..., X^4 and the
limit. (b) The decimal logarithm of the largest distance between X^n and the limit for n = 0, ..., 12. The program
checks the distances 1.92, 0.0568, 7.7e-4 and 5.0e-6 that the Go test prints for n = 0, 4, 8 and 12.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import normals, thin

N = 2000
H = 1 / N
DB = math.sqrt(H) * normals(7, N)
T = np.linspace(0, 1, N + 1)
LIMIT = np.concatenate([[1.0], np.cumprod(1 + DB)])
ITER = [np.ones(N + 1)]
for _ in range(12):
    ITER.append(np.concatenate([[1.0], 1 + np.cumsum(ITER[-1][:-1] * DB)]))
GAP = [float(np.max(np.abs(x - LIMIT))) for x in ITER]

assert all(abs(ITER[n][k] - LIMIT[k]) < 1e-12 for n in range(13) for k in range(n + 1))
assert round(GAP[0], 2) == 1.92 and round(GAP[4], 4) == 0.0568
assert abs(GAP[8] - 7.7e-4) < 0.05e-4 and abs(GAP[12] - 5.0e-6) < 0.05e-6
assert all(GAP[n + 1] < GAP[n] for n in range(12))
LOGS = [(n, round(math.log10(g), 4)) for n, g in enumerate(GAP)]
assert -5.4 < LOGS[-1][1] < -5.2 and 0.2 < LOGS[0][1] < 0.4
assert 0.2 < LIMIT.min() and LIMIT.max() < 3.4 and 0.6 < LIMIT[-1] < 0.9 and 1.1 < ITER[1][-1] < 1.4

ALT = ("Two panels. The first one shows a flat line at 1, the iterate 0, and four thin ragged paths, the iterates 1 "
       "to 4, that follow a thick black ragged path, the limit, more and more closely. The limit starts at 1, peaks "
       "near 3 at about the time 0.8 and ends near 0.75, while the iterate 1 ends near 1.25. The second one shows "
       "thirteen dots for n from 0 to 12 that fall from about 0.3 to about -5.3, a little more steeply as n grows.")

COLORS = ("muted", "series1", "series2", "series3", "series4")


@figure("p6-ssde-picard", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def picard(a, b):
    a.axes(0, 1, 0, 3.4, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3], over=0.04)
    for x, color in zip(ITER[:5], COLORS):
        a.curve(thin(T, x, 250), color=color, width=0.5)
    a.curve(thin(T, LIMIT, 250), color="ink", width=0.9)
    b.axes(-0.5, 12.5, -6, 1, xlabel="n", ylabel="", xticks=[0, 4, 8, 12], yticks=[-6, -4, -2, 0], over=0.4,
           origin=(-0.5, -6), zero="")
    b.path([(-0.5, 0), (12.5, 0)], color="muted", width=0.3)
    for p in LOGS:
        b.point(p, color="series1", r=1.6)
