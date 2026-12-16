"""P2, Chapter 5, fig:cint-opening (index.md). One hundred 95 percent t intervals from simulated normal samples.

Each of 100 samples has size 10 from N(1.58, 1.23^2), drawn with numpy's default_rng(16). Each interval is
xbar +- t_{9,0.025} s / sqrt(10) with t_{9,0.025} = 2.2622. The program asserts that exactly 6 intervals miss the
true mean 1.58, the number the caption gives, and that all intervals lie inside the drawn range.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

MU, SIGMA, N, RUNS, SEED = 1.58, 1.23, 10, 100, 16
T9 = 2.2621571627409915

rng = np.random.default_rng(SEED)
X = rng.normal(MU, SIGMA, size=(RUNS, N))
M = X.mean(axis=1)
H = T9 * X.std(axis=1, ddof=1) / np.sqrt(N)
LO, HI = M - H, M + H
MISS = (LO > MU) | (HI < MU)
assert int(MISS.sum()) == 6
assert LO.min() > -1.5 and HI.max() < 4.5

ALT = ("One hundred short horizontal segments stacked from bottom to top, each a 95 percent interval from a simulated "
       "sample. A vertical line marks the true mean 1.58. Ninety-four segments cross the line. Six segments, drawn in "
       "the accent colour, lie wholly to one side of it.")


@figure("p2-cint-opening", size=(FULL, 3.0), aspect="auto", alt=ALT)
def opening(a):
    a.axes(-1.5, 4.5, 0, 101, xlabel="", ylabel="", xticks=[-1, 0, 1, 1.58, 3, 4],
           xticklabels=["-1", "0", "1", r"\mu", "3", "4"], yticks=(), origin=(-1.5, 0), zero="", over=0.15)
    a.segment((MU, 0), (MU, 101), color="ink", width=style.VECTOR)
    for i in range(RUNS):
        y = i + 1
        if MISS[i]:
            a.segment((LO[i], y), (HI[i], y), color="accent", width=style.CURVE)
        else:
            a.segment((LO[i], y), (HI[i], y), color="muted", width=style.CONSTR)
