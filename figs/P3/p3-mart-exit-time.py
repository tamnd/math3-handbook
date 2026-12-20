"""P3, Chapter 10, fig:mart-exit-time. The mean time for a walk to leave an interval.

Panel (a): a fair walk with steps +-1 starts at i in {0, ..., 20} and stops at 0 or 20. The parabola is the mean
exit time i (20 - i) of Wald's second identity, and the dots are the means of 2000 simulated walks from each even i
(numpy seed 9). Panel (b): a walk with steps uniform on [-1, 1] starts at 0 and stops when it leaves (-a, 10 - a).
The band between ab/sigma^2 and (a + 1)(b + 1)/sigma^2, with sigma^2 = 1/3 and b = 10 - a, holds the mean exit
time, and the dots are the means of 2000 walks for a = 1, ..., 9. The program checks each dot against its band and
the dots of (a) within 8% of the parabola.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(9)
N = 20


def walk_exit(start, lo, hi, step, runs=2000):
    s = np.full(runs, float(start))
    n = np.zeros(runs)
    alive = (s > lo) & (s < hi)
    while alive.any():
        s = np.where(alive, s + step(runs), s)
        n += alive
        alive = (s > lo) & (s < hi)
    return float(n.mean())


SIMPLE = {i: walk_exit(i, 0, N, lambda r: rng.choice([-1.0, 1.0], size=r)) for i in range(2, N, 2)}
for i, m in SIMPLE.items():
    assert abs(m - i * (N - i)) < 0.08 * i * (N - i)
UNIF = {a: walk_exit(0, -a, 10 - a, lambda r: rng.uniform(-1, 1, size=r)) for a in range(1, 10)}
for a, m in UNIF.items():
    assert 3 * a * (10 - a) <= m <= 3 * (a + 1) * (11 - a)

ALT = ("Two panels. (a) A parabola over the interval from 0 to 20 with the top 100 in the middle, and dots on it. "
       "(b) A shaded band between two parabolas over a from 1 to 9, with dots inside the band, closer to its "
       "lower edge.")


@figure("p3-mart-exit-time", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def exit_time(a, b):
    a.axes(0, N, 0, 1.1, xlabel="i", ylabel="", xticks=[5, 10, 15, 20], yticks=[0.5, 1], yticklabels=["50", "100"],
           over=0.05)
    a.curve([(x / 4, (x / 4) * (N - x / 4) / 100) for x in range(4 * N + 1)], color="series1", width=0.9)
    for i, m in SIMPLE.items():
        a.point((i, m / 100), color="series2", r=1.5)
    a.label((15, 0.75), "i (20 - i)", pos="above right", size="footnotesize", color="series1")
    a.caption = r"steps $\pm 1$, the interval $(0, 20)$"
    xs = [1 + 8 * t / 80 for t in range(81)]
    lo = [(x, 3 * x * (10 - x) / 100) for x in xs]
    hi = [(x, 3 * (x + 1) * (11 - x) / 100) for x in xs]
    b.axes(0, 10, 0, 1.1, xlabel="a", ylabel="", xticks=[1, 5, 9], yticks=[0.5, 1], yticklabels=["50", "100"],
           over=0.05)
    b.region(lo + hi[::-1], color="series1")
    b.curve(lo, color="series1", width=0.6)
    b.curve(hi, color="series1", width=0.6)
    for x, m in UNIF.items():
        b.point((x, m / 100), color="series2", r=1.5)
    b.caption = r"steps uniform on $[-1, 1]$, the interval $(-a, 10 - a)$"
