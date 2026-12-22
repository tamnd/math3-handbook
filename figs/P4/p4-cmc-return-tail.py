"""P4, Chapter 2, fig:cmc-return-tail. The tail of the return time of the simple random walk, on log scales.

The exact tail is P_0(tau_0^+ > 2n) = binom(2n, n) 4^{-n}, computed as a product. The program draws it for
n = 1, ..., 1000 against 2n on log scales, with the line 1/sqrt(pi n) of Stirling's formula. It runs 10^5
excursions of the walk from 0, from numpy seed 6, all at once and each cut after 2000 steps, and draws the fraction
of them that last longer than 2n for ten values of n. It checks the bounds 1/(2 sqrt n) <= u_n <= 1/sqrt(2n + 1),
that sqrt(pi n) u_n is within 0.13 of 1 for n >= 1, and that each fraction is within 0.005 of u_n.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M, RUNS = 1000, 100000
U = np.cumprod([1.0] + [(2 * k - 1) / (2 * k) for k in range(1, M + 1)])
NS = np.arange(1, M + 1)
assert np.all(U[1:] >= 1 / (2 * np.sqrt(NS))) and np.all(U[1:] <= 1 / np.sqrt(2 * NS + 1))
assert np.all(np.abs(np.sqrt(math.pi * NS) * U[1:] - 1) < 0.13)

rng = np.random.default_rng(6)
x = np.where(rng.random(RUNS) < 0.5, 1, -1)
alive = np.ones(RUNS, dtype=bool)
SURV = {1: 1.0}
for t in range(2, 2 * M + 1):
    x = x + np.where(rng.random(RUNS) < 0.5, 1, -1)
    alive &= x != 0
    if t % 2 == 0:
        SURV[t // 2] = float(alive.mean())
SHOW = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]
assert all(abs(SURV[n] - U[n]) < 0.005 for n in SHOW)

if __name__ == "__main__":
    print(f"u_1000 = {U[M]:.5f}, 1/u_1000 = {1 / U[M]:.2f}; "
          f"largest gap {max(abs(SURV[n] - U[n]) for n in SHOW):.4f}")

ALT = ("A falling straight line on log scales, from 0.5 at 2n = 2 down to about 0.018 at 2n = 2000, with dots from "
       "a simulation on it, and a dashed line of the same slope minus one half just above it.")


@figure("p4-cmc-return-tail", size=(FULL, 2.2), aspect="auto", alt=ALT)
def return_tail(c):
    lx = lambda n: math.log10(2 * n)
    c.axes(0, 3.5, -2, 0, xlabel="2n", ylabel="", xticks=[math.log10(v) for v in (2, 20, 200, 2000)],
           xticklabels=["2", "20", "200", "2000"], yticks=[-2, -1, 0], yticklabels=["0.01", "0.1", "1"],
           over=0.1, origin=(0, -2), zero="")
    c.curve([(lx(n), math.log10(U[n])) for n in range(1, M + 1)], color="series1", width=1.0)
    c.curve([(lx(n), math.log10(1 / math.sqrt(math.pi * n))) for n in range(1, M + 1)], color="series2",
            width=0.7, dash="dashed")
    for n in SHOW:
        c.point((lx(n), math.log10(SURV[n])), color="series1", r=1.5)
    c.label((lx(20), math.log10(U[20])), r"\binom{2n}{n} 4^{-n}", pos="below left", color="series1",
            size="footnotesize")
    c.label((lx(100), math.log10(1 / math.sqrt(math.pi * 100))), r"1 / \sqrt{\pi n}", pos="above right",
            color="series2", size="footnotesize")
