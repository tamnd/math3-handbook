"""P3, Chapter 10, fig:mart-ruin. Gambler's ruin with fair and unfair coins.

A player starts with i units, wins 1 with probability p and loses 1 with probability q = 1 - p, and stops at 0 or
at N = 20. Panel (a) draws the ruin probability r_i for p = 0.5, 0.49, 0.45 from the formulas of optional stopping,
and dots from 2000 simulated games for each even i (numpy seed 2). Panel (b) draws the mean duration in the same
way. The program checks that the simulated values are within 0.05 of r_i and within 10% of the mean duration.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 20
PS = [0.5, 0.49, 0.45]


def ruin(i, p):
    if p == 0.5:
        return 1 - i / N
    rho = (1 - p) / p
    return (rho ** i - rho ** N) / (1 - rho ** N)


def duration(i, p):
    if p == 0.5:
        return i * (N - i)
    return (N * (1 - ruin(i, p)) - i) / (2 * p - 1)


rng = np.random.default_rng(2)


def simulate(i, p, runs=2000):
    s = np.full(runs, i)
    steps = np.zeros(runs)
    alive = (s > 0) & (s < N)
    while alive.any():
        up = rng.uniform(size=runs) < p
        s = np.where(alive, s + np.where(up, 1, -1), s)
        steps += alive
        alive = (s > 0) & (s < N)
    return float((s == 0).mean()), float(steps.mean())


SIM = {p: {i: simulate(i, p) for i in range(2, N, 2)} for p in PS}
for p in PS:
    for i, (r, d) in SIM[p].items():
        assert abs(r - ruin(i, p)) < 0.05 and abs(d - duration(i, p)) < 0.1 * duration(i, p)

ALT = ("Two panels. (a) Three curves of the ruin probability falling from 1 at i = 0 to 0 at i = 20: a straight "
       "line for the fair coin and two curves that stay higher for the unfair coins, with simulated dots on them. "
       "(b) Three hump-shaped curves of the mean duration, the highest a parabola with the top 100 at i = 10.")

SER = ["series1", "series2", "series3"]


@figure("p3-mart-ruin", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def ruinfig(a, b):
    a.axes(0, N, 0, 1, xlabel="i", ylabel="", xticks=[5, 10, 15, 20], yticks=[0.5, 1], over=0.05)
    b.axes(0, N, 0, 1.1, xlabel="i", ylabel="", xticks=[5, 10, 15, 20], yticks=[0.5, 1],
           yticklabels=["50", "100"], over=0.05)
    for p, col in zip(PS, SER):
        a.curve([(i / 4, ruin(i / 4, p)) for i in range(4 * N + 1)], color=col, width=0.9)
        b.curve([(i / 4, duration(i / 4, p) / 100) for i in range(4 * N + 1)], color=col, width=0.9)
        for i, (r, d) in SIM[p].items():
            a.point((i, r), color=col, r=1.4)
            b.point((i, d / 100), color=col, r=1.4)
    a.label((6, ruin(6, 0.5)), "p = 0.5", pos="below left", size="footnotesize", color="series1")
    a.label((16, ruin(16, 0.45)), "p = 0.45", pos="above right", size="footnotesize", color="series3")
    b.label((10, 1.0), "p = 0.5", pos="above", size="footnotesize", color="series1")
    b.label((15, duration(15, 0.45) / 100), "p = 0.45", pos="above right", size="footnotesize", color="series3")
    a.caption = r"the ruin probability $r_i$"
    b.caption = r"the mean duration"
