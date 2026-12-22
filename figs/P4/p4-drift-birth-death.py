"""P4, Chapter 3, fig:drift-birth-death. Return fractions of the walk on {0, 1, 2, ...} with a small push outward.

The walk steps from 0 to 1, and from x >= 1 up with the probability min(1/2 + c/x, 3/4) and down otherwise. For each
of c = 0.1, 0.25 and 0.5 the program runs 20000 walks from 0 for 10^4 steps, from numpy seed 12 (one generator, in
this order of c), and draws the fraction that is back at 0 by time n against n on a log scale. The dashed line is
the return probability 2/5 for c = 0.5. The program computes it from the numbers rho_j = prod q_i/p_i as
1 - 1/(rho_0 + rho_1 + ...), and checks that rho_j = 2/(3 j (j + 1)) and that the simulated fraction is within 0.015
of 2/5 at n = 10^4. It also checks that for c = 0.25 the fraction 0.3 of the walks, rounded, is still away then, as
the text says.
"""

import math
from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure

RUNS, STEPS = 20000, 10000
CS = [0.1, 0.25, 0.5]
r = Fraction(1)
total = Fraction(1)
for j in range(1, 400):
    p = min(Fraction(1, 2) + Fraction(1, 2 * j), Fraction(3, 4))
    r *= (1 - p) / p
    assert r == Fraction(2, 3 * j * (j + 1))
    total += r
assert total == Fraction(5, 3) - Fraction(2, 3 * 400)

rng = np.random.default_rng(12)
BACK = {}
for c in CS:
    first = np.full(RUNS, STEPS + 1)
    x, idx = np.ones(RUNS), np.arange(RUNS)
    for n in range(2, STEPS + 1):
        up = rng.random(len(idx)) < np.minimum(0.5 + c / x, 0.75)
        x += np.where(up, 1, -1)
        home = x == 0
        if home.any():
            first[idx[home]] = n
            x, idx = x[~home], idx[~home]
    BACK[c] = np.sort(first)


def frac(c, n):
    return float(np.searchsorted(BACK[c], n, side="right")) / RUNS


LAST = {c: frac(c, STEPS) for c in CS}
if __name__ == "__main__":
    print(LAST)
assert abs(LAST[0.5] - 0.4) < 0.015
assert round(1 - LAST[0.25], 2) == 0.30

ALT = ("Three rising curves against n from 2 to 10000 on a log scale. The curve for c = 0.1 is the highest and still "
       "rises at the right end, the curve for c = 0.25 rises more slowly, and the curve for c = 0.5 settles just below "
       "the dashed level 0.4.")
NS = sorted({2 * round(v / 2) for v in np.logspace(math.log10(2), 4, 160)})


@figure("p4-drift-birth-death", size=(FULL, 2.2), aspect="auto", alt=ALT)
def birth_death(c):
    c.axes(0, 4, 0, 1, xlabel="n", ylabel="", xticks=[1, 2, 3, 4], xticklabels=["10", "10^2", "10^3", "10^4"],
           yticks=[0.5, 1], over=0.08, origin=(0, 0))
    c.path([(0, 0.4), (4, 0.4)], color="muted", width=0.5, dash="dashed")
    for v, col in zip(CS, ("series1", "series2", "series3")):
        c.curve([(math.log10(n), frac(v, n)) for n in NS], color=col, width=1.0)
    c.label((2.6, frac(0.1, 400)), r"c = 0.1", pos="above left", color="series1", size="footnotesize")
    c.label((3.5, frac(0.25, 3160)), r"c = 0.25", pos="below", color="series2", size="footnotesize")
    c.label((2.6, 0.37), r"c = 0.5", pos="below", color="series3", size="footnotesize")
