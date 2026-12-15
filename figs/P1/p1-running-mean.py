"""P1, Chapter 10, fig:lln-running-mean. The fraction of heads in four runs of 10000 tosses of a fair coin.

Each run is drawn with a fixed seed, and the fraction of heads in the first n tosses is plotted against log10 n. The
grey band is 1/2 +- 0.02. The program checks that each run ends inside the band, that each run is outside the band
at some n >= 10, and that after n = 5000 no run leaves the band.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

RUNS, N = 4, 10000
rng = np.random.default_rng(1713)
n = np.arange(1, N + 1)
FRAC = np.cumsum(rng.random((RUNS, N)) < 0.5, axis=1) / n
assert (np.abs(FRAC[:, -1] - 0.5) < 0.02).all()
assert (np.abs(FRAC[:, 9:] - 0.5) > 0.02).any(axis=1).all()
assert (np.abs(FRAC[:, 4999:] - 0.5) < 0.02).all()
IDX = np.unique(np.round(np.logspace(0, 4, 700)).astype(int)) - 1

ALT = ("Four wiggly curves against the logarithm of n from 1 to 10000, with values between 0 and 1. At the left "
       "they jump between 0 and 1. As n grows they enter a thin grey band around one half and stay in it.")


@figure("p1-running-mean", size=(FULL, 2.2), aspect="auto", alt=ALT)
def running_mean(a):
    a.axes(0, 4, 0, 1, xlabel=r"\log_{10} n", ylabel="", xticks=[0, 1, 2, 3, 4], yticks=[0.5, 1],
           xticklabels=["1", "10", "100", "1000", "10000"], origin=(0, 0), zero="", over=0.08)
    a.region([(0, 0.48), (4, 0.48), (4, 0.52), (0, 0.52)], color="muted", k=0.8)
    x = np.log10(IDX + 1)
    for r in range(RUNS):
        a.curve(list(zip(x, FRAC[r, IDX])), color=f"series{r + 1}", width=style.VECTOR)
    a.label((3, 0.85), r"\text{fraction of heads}", pos="center", size="footnotesize")
