"""P1, Chapter 11, fig:clt-confidence-interval. Fifty confidence intervals for the mean of a die.

Each of 50 runs rolls a fair die 50 times (numpy's default generator, seed 1812) and forms the interval
mean +- 1.96 s / sqrt(50), where s is the sample standard deviation. The true mean is 3.5. The program checks that
3 of the 50 intervals miss 3.5 (runs 21, 28 and 29, counted from 1), as the caption says, and that all the intervals lie
in [2.4, 4.6].
"""

import numpy as np

from mhb.figlib import FULL, figure, style

RUNS, N, MU = 50, 50, 3.5
X = np.random.default_rng(1812).integers(1, 7, size=(RUNS, N))
MEAN = X.mean(1)
HALF = 1.96 * X.std(1, ddof=1) / np.sqrt(N)
MISS = np.abs(MEAN - MU) > HALF
assert (np.where(MISS)[0] + 1).tolist() == [21, 28, 29]
assert (MEAN - HALF).min() > 2.4 and (MEAN + HALF).max() < 4.6

ALT = ("Fifty short horizontal segments stacked from bottom to top, each with a dot at its centre, around a vertical "
       "line at 3.5. Forty seven of them cross the line and are grey; three do not and are drawn in the accent "
       "colour.")


@figure("p1-confidence-interval", size=(FULL, 2.6), aspect="auto", alt=ALT)
def confidence(a):
    a.axes(2.4, 4.6, 0, RUNS + 1, xlabel=r"\text{mean}", ylabel="", xticks=[3, 3.5, 4], yticks=[], origin=(2.4, 0),
           zero="", over=0.08)
    a.segment((MU, 0), (MU, RUNS + 0.5), color="ink", width=style.CONSTR)
    for r in range(RUNS):
        c = "accent" if MISS[r] else "muted"
        w = style.VECTOR if MISS[r] else style.CONSTR
        a.segment((MEAN[r] - HALF[r], r + 1), (MEAN[r] + HALF[r], r + 1), color=c, width=w)
        a.point((MEAN[r], r + 1), color=c, r=0.9)
    a.label((MU, RUNS + 0.5), r"\mu = 3.5", pos="above", size="scriptsize")
