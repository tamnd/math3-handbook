"""P4, Chapter 2, fig:cmc-ergodic. Running averages of the reflected walk from five starts.

The reflected walk with p = 0.4 has the stationary law pi(k) = (1/3)(2/3)^k, so the mean of f(x) = x under pi is 2.
The program runs five paths of 10^5 steps from the states 0, 0, 10, 20 and 40, from numpy seed 8 (one generator for
the five paths, in this order), and draws the running averages (1/n) (X_0 + ... + X_{n-1}) against n on a log scale.
It checks that each average at n = 10^5 is within 0.15 of 2, and that the path from 40 still has an average above 20
at n = 100 and above 3 at n = 1000.
"""

import math

import numpy as np

from _cmc import reflected
from mhb.figlib import FULL, figure

P, STEPS = 0.4, 100000
STARTS = [0, 0, 10, 20, 40]
rng = np.random.default_rng(8)
AVG = []
for x0 in STARTS:
    x = reflected(rng, P, STEPS - 1, x0)
    AVG.append(np.cumsum(x) / np.arange(1, STEPS + 1))
assert all(abs(a[-1] - 2) < 0.15 for a in AVG)
assert AVG[4][999] > 3 and AVG[4][99] > 20

if __name__ == "__main__":
    print("averages at 10^5:", ", ".join(f"{a[-1]:.3f}" for a in AVG), f"; from 40 at 1000: {AVG[4][999]:.2f}")

ALT = ("Five wiggly curves against n from 10 to 100000 on a log scale. Two start near 1 and 2, the others near 7, 20 "
       "and 37. All five come together and settle at the dashed level 2 by the right end.")
NS = np.unique(np.round(np.logspace(1, 5, 400)).astype(int))


@figure("p4-cmc-ergodic", size=(FULL, 2.3), aspect="auto", alt=ALT)
def ergodic(c):
    c.axes(1, 5, 0, 44, xlabel="n", ylabel="", xticks=[1, 2, 3, 4, 5],
           xticklabels=["10", "10^2", "10^3", "10^4", "10^5"], yticks=[0, 10, 20, 30, 40], over=0.1, origin=(1, 0))
    c.path([(1, 2), (5, 2)], color="muted", width=0.5, dash="dashed")
    cols = ["series1", "series2", "series3", "series4", "series5"]
    for a, col in zip(AVG, cols):
        c.curve([(math.log10(n), float(a[n - 1])) for n in NS], color=col, width=0.7)
    c.label((5, 2), r"\pi(f) = 2", pos="above left", size="footnotesize")
