"""P4, Chapter 3, fig:drift-zd. The fraction of simple random walks that are back at 0 by time n, for d = 1, 2, 3.

For each d the program runs 20000 walks on Z^d from 0 for 10^4 steps, from numpy seed 11 (one generator, d = 1, 2, 3
in this order), and finds the first time at which each walk is back at 0. It draws the fraction of the walks that
are back by time n against n on a log scale. The dashed line is the return probability 0.3405 of the walk on Z^3,
which P1 quotes. The program checks that the fraction for d = 3 at n = 10^4 is within 0.01 of it, and that
the three fractions round to the values 0.99, 0.74 and 0.34 of the caption.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

RUNS, STEPS = 20000, 10000
rng = np.random.default_rng(11)
BACK = {}
for d in (1, 2, 3):
    first = np.full(RUNS, STEPS + 1)
    x = np.zeros((RUNS, d), dtype=np.int32)
    idx = np.arange(RUNS)
    for n in range(1, STEPS + 1):
        k = len(idx)
        x[np.arange(k), rng.integers(0, d, k)] += 2 * rng.integers(0, 2, k) - 1
        if n % 2 == 0:
            home = ~x.any(axis=1)
            if home.any():
                first[idx[home]] = n
                x, idx = x[~home], idx[~home]
    BACK[d] = np.sort(first)


def frac(d, n):
    return float(np.searchsorted(BACK[d], n, side="right")) / RUNS


LAST = {d: frac(d, STEPS) for d in BACK}
if __name__ == "__main__":
    print(LAST)
assert abs(LAST[3] - 0.3405) < 0.01
assert [round(LAST[d], 2) for d in (1, 2, 3)] == [0.99, 0.74, 0.34]

ALT = ("Three rising curves against n from 2 to 10000 on a log scale. The curve for d = 1 comes near 1, the curve "
       "for d = 2 rises slowly to about 0.7 and is still rising, and the curve for d = 3 is flat at the dashed level "
       "0.34 from n = 1000 on.")
NS = sorted({2 * round(v / 2) for v in np.logspace(math.log10(2), 4, 160)})


@figure("p4-drift-zd", size=(FULL, 2.2), aspect="auto", alt=ALT)
def lattice(c):
    c.axes(0, 4, 0, 1, xlabel="n", ylabel="", xticks=[1, 2, 3, 4], xticklabels=["10", "10^2", "10^3", "10^4"],
           yticks=[0.5, 1], over=0.08, origin=(0, 0))
    c.path([(0, 0.3405), (4, 0.3405)], color="muted", width=0.5, dash="dashed")
    for d, col, y in ((1, "series1", 0.86), (2, "series2", 0.52), (3, "series3", 0.34)):
        c.curve([(math.log10(n), frac(d, n)) for n in NS], color=col, width=1.0)
    c.label((1.6, frac(1, 40)), r"d = 1", pos="above left", color="series1", size="footnotesize")
    c.label((2.6, frac(2, 400)), r"d = 2", pos="above left", color="series2", size="footnotesize")
    c.label((3.4, 0.34), r"d = 3", pos="below", color="series3", size="footnotesize")
