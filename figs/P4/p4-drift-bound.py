"""P4, Chapter 3, fig:drift-bound. The simulated mean time to empty the queue against the exact value x/(1 - rho).

For rho = 0.5, 0.8 and 0.9 and for x = 5, 10, 20, 30, 40 the program runs the queue from x until it is empty, 2000
times, from numpy seed 13 (one generator, in this order), and draws the mean times as dots. The lines are
x/(1 - rho). The program checks that each mean is within four standard errors of the line, where the variance of the
time is x rho/(1 - rho)^3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

RUNS = 2000
RHO = [0.5, 0.8, 0.9]
XS = [5, 10, 20, 30, 40]
rng = np.random.default_rng(13)


def mean_time(rho, x0):
    x = np.full(RUNS, x0)
    total = 0
    while len(x):
        total += len(x)
        x = x - 1 + rng.poisson(rho, len(x))
        x = x[x > 0]
    return total / RUNS


MEAN = {(r, x): mean_time(r, x) for r in RHO for x in XS}
for (r, x), m in MEAN.items():
    assert abs(m - x / (1 - r)) < 4 * math.sqrt(x * r / (1 - r) ** 3 / RUNS)

if __name__ == "__main__":
    print({k: round(v, 1) for k, v in MEAN.items()})

ALT = ("Three lines through 0 with the slopes 2, 5 and 10, for rho = 0.5, 0.8 and 0.9, with five dots from the "
       "simulation close to each line.")


@figure("p4-drift-bound", size=(FULL, 2.2), aspect="auto", alt=ALT)
def bound(c):
    c.axes(0, 40, 0, 40, xlabel="x", ylabel=r"\mathbb{E}_x[\tau_0]", xticks=[10, 20, 30, 40],
           yticks=[10, 20, 30, 40],
           yticklabels=["100", "200", "300", "400"], over=4, origin=(0, 0))
    for r, col, pos in zip(RHO, ("series1", "series2", "series3"), ("above", "above left", "above left")):
        c.path([(0, 0), (40, 4 / (1 - r))], color=col, width=0.8)
        for x in XS:
            c.point((x, MEAN[r, x] / 10), color=col, r=1.6)
        c.label((33, 3.3 / (1 - r)), rf"\rho = {r}", pos=pos, color=col, size="footnotesize")
