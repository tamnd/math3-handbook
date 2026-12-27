"""P4, Chapter 1, fig:kext-opening. Simulated fair tosses and Gaussian random walks on the times 1 to 50.

numpy seed 1. Panel (a) draws 50 fair tosses as points at the heights 0 and 1, with the running fraction of heads.
Panel (b) draws five paths of the walk S_n = Z_1 + ... + Z_n with independent standard normal steps, with the
curves +2 sqrt(n) and -2 sqrt(n). The program checks the sizes, that the running fraction is the mean of the tosses
so far, and that the paths stay inside +-3 sqrt(n) on these times.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(1)
N, PATHS = 50, 5
TOSS = rng.integers(0, 2, N)
FRAC = np.cumsum(TOSS) / np.arange(1, N + 1)
WALK = np.cumsum(rng.standard_normal((PATHS, N)), axis=1)
T = np.arange(1, N + 1)
assert TOSS.shape == (50,) and WALK.shape == (5, 50)
assert all(abs(FRAC[k] - TOSS[: k + 1].mean()) < 1e-12 for k in range(N))
assert np.all(np.abs(WALK) <= 3 * np.sqrt(T))

ALT = ("Two panels over the times 1 to 50. (a) Points at the heights 0 and 1 for the tosses, and a curve for the "
       "fraction of heads that wanders near one half. (b) Five wiggly paths of a random walk that spread out, and "
       "two dashed curves plus and minus 2 times the root of n. Four paths stay between the curves, and the fifth "
       "goes a little below the lower one near the end.")

SER = ["series1", "series2", "series3", "series4", "series5"]


@figure("p4-kext-opening", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 53, -0.12, 1.12, xlabel="n", ylabel="", xticks=[10, 20, 30, 40, 50], yticks=[0, 0.5, 1], over=0.06,
           origin=(0, -0.12), zero="")
    for n, x in zip(T, TOSS):
        a.point((float(n), float(x)), color="series1", r=1.1)
    a.curve(list(zip(T.tolist(), FRAC.tolist())), color="series2", width=0.9)
    a.caption = r"tosses and the fraction of heads"
    m = float(3 * np.sqrt(N))
    b.axes(0, 53, -m, m, xlabel="n", ylabel="", xticks=[10, 20, 30, 40, 50], yticks=[-15, 0, 15], over=1.5,
           origin=(0, -m), zero="")
    b.segment((0, 0), (N, 0), color="light", width=0.4)
    for i in range(PATHS):
        b.curve(list(zip(T.tolist(), WALK[i].tolist())), color=SER[i], width=0.7)
    for s in (1, -1):
        b.curve([(float(x), s * 2 * float(np.sqrt(x))) for x in np.linspace(0, N, 101)], color="muted", width=0.6,
                dash="dashed")
    b.label((N, 2 * np.sqrt(N)), r"2\sqrt{n}", pos="right", size="scriptsize")
    b.caption = r"five paths of $S_n$"
