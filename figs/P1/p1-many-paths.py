"""P1, Chapter 10, fig:lln-many-paths. Forty runs of the fraction of heads of a fair coin, up to n = 2000.

Each run is drawn with a fixed seed. The grey curves are 1/2 +- 1/(2 sqrt(0.1 n)): by Chebyshev's inequality, as in
thm:weak-law with sigma^2 = 1/4, the fraction lies outside them with probability at most 0.1 for each n. The paths
are drawn from n = 25 on, and the window is [0.25, 0.75]. The program checks that no path leaves the window after
n = 25, and that at each of the times n = 100, 500, 1000, 2000 at most 4 of the 40 paths are outside the funnel.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

RUNS, N, N0 = 40, 2000, 25
rng = np.random.default_rng(1868)
n = np.arange(1, N + 1)
FRAC = np.cumsum(rng.random((RUNS, N)) < 0.5, axis=1) / n
assert (np.abs(FRAC[:, N0 - 1:] - 0.5) < 0.25).all()
for m in (100, 500, 1000, 2000):
    assert (np.abs(FRAC[:, m - 1] - 0.5) > 1 / (2 * math.sqrt(0.1 * m))).sum() <= 4
IDX = np.arange(N0 - 1, N, 4)
F0 = 100  # the funnel is drawn from n = 100, where its half width is 0.158

ALT = ("Forty thin curves against n from 0 to 2000, with values between 0.2 and 0.8. They start spread out and "
       "come together near one half as n grows. Two grey curves, one above and one below one half, form a funnel "
       "that narrows like one over the square root of n, and nearly all paths stay inside it.")


@figure("p1-many-paths", size=(FULL, 2.3), aspect="auto", alt=ALT)
def many_paths(a):
    a.axes(0, N, 0.25, 0.75, xlabel="n", ylabel="", xticks=[500, 1000, 1500, 2000], yticks=[0.3, 0.5, 0.7],
           origin=(0, 0.25), zero="", over=0.03)
    for r in range(RUNS):
        a.curve(list(zip(IDX + 1, FRAC[r, IDX])), color="accent", width=style.GRID)
    for s in (1, -1):
        a.function(lambda x, s=s: 0.5 + s / (2 * math.sqrt(0.1 * x)), F0, N, color="muted", width=style.VECTOR)
