"""P4, Chapter 2, fig:cmc-excursions. A path of the reflected walk cut into its excursions from 0.

The walk steps up with the probability p = 0.4 and down with the probability 0.6, and stays at 0 when it cannot
step down. One path from 0, from numpy seed 3, runs until it has come back to 0 20000 times. Panel (a) draws its
first 120 steps and shades its excursions from 0 in turn. Panel (b) draws the frequencies of the lengths of the
20000 excursions against the law of the length: P(L = 1) = 1 - p, and P(L = 2j) = p C_{j-1} p^{j-1} (1 - p)^j for
j >= 1, with the Catalan number C_{j-1}, since the walk needs 2j - 1 steps to come down from 1 to 0. The program
checks that this law sums to 1 and has the mean 3, that each frequency is within 0.01 of its probability, and that
the mean length in the path is within 0.1 of 3.
"""

import math

import numpy as np

from _cmc import reflected
from mhb.figlib import FULL, figure

P, RUNS, SHOW, LMAX = 0.4, 20000, 120, 16
rng = np.random.default_rng(3)
X = reflected(rng, P, 70000)
ZEROS = np.flatnonzero(X == 0)
assert len(ZEROS) > RUNS
LENS = np.diff(ZEROS[:RUNS + 1])


def law(n):
    if n == 1:
        return 1 - P
    if n % 2:
        return 0.0
    j = n // 2
    log_c = math.lgamma(2 * j - 1) - math.lgamma(j) - math.lgamma(j + 1)
    return P * (1 - P) * math.exp(log_c + (j - 1) * math.log(P * (1 - P)))


TOTAL = sum(law(n) for n in range(1, 2001))
MEAN = sum(n * law(n) for n in range(1, 2001))
assert abs(TOTAL - 1) < 1e-9 and abs(MEAN - 3) < 1e-6
FREQ = {n: float((LENS == n).mean()) for n in range(1, LMAX + 1)}
assert all(abs(FREQ[n] - law(n)) < 0.01 for n in FREQ)
assert abs(LENS.mean() - 3) < 0.1
CUTS = [int(z) for z in ZEROS if z <= SHOW]

if __name__ == "__main__":
    print(f"mean length {LENS.mean():.4f}; largest gap {max(abs(FREQ[n] - law(n)) for n in FREQ):.4f}; "
          f"{len(CUTS) - 1} excursions end by step {SHOW}")

ALT = ("Two panels. (a) A path that starts at 0, rises in small bumps and falls back to 0 many times over 120 steps; "
       "the stretches between returns to 0 are shaded in turn. (b) Bars for the lengths 1, 2, 4, 6 and so on of "
       "20000 excursions, falling fast, with a dot on top of each bar at its probability.")


@figure("p4-cmc-excursions", size=(FULL, 2.2), panels=2, ratios=(1.6, 1), share=False, aspect="auto", alt=ALT)
def excursions(a, b):
    top = int(X[:SHOW + 1].max()) + 1
    a.axes(0, SHOW, 0, top, xlabel="n", ylabel="X_n", xticks=[40, 80, 120], yticks=list(range(2, top + 1, 2)),
           over=4, origin=(0, 0))
    for k, (s, e) in enumerate(zip(CUTS, CUTS[1:])):
        if k % 2 == 0:
            a.region([(s, 0), (e, 0), (e, top), (s, top)], color="series1", k=0.85)
    a.curve([(float(n), float(X[n])) for n in range(SHOW + 1)], color="series1", width=0.8)
    a.caption = r"excursions from $0$"
    b.axes(0, LMAX + 1, 0, 0.65, xlabel="n", ylabel="", xticks=[1, 4, 8, 12, 16], yticks=[0.2, 0.4, 0.6],
           over=0.05, origin=(0, 0))
    for n in range(1, LMAX + 1):
        if FREQ[n] > 0:
            b.region([(n - 0.4, 0), (n + 0.4, 0), (n + 0.4, FREQ[n]), (n - 0.4, FREQ[n])], color="series1",
                     edge="series1", width=0.3)
        if law(n) > 0:
            b.point((float(n), law(n)), color="series2", r=1.3)
    b.caption = r"$\mathbb{P}_0(L = n)$ and $20\,000$ lengths"
