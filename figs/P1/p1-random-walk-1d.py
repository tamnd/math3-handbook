"""P1, Chapter 12, fig:random-walk-1d. Five paths of the simple random walk on the integers, 1000 steps each.

Each step is +1 or -1 with probability 1/2, from numpy's default generator with the seed 1921. The dashed curves are
+-2 sqrt(n): by the central limit theorem about 95% of the values S_n lie between them for large n. The program
checks the numbers of returns to 0 that the text quotes: 44, 0, 40, 28 and 4 for the five paths, with mean 23.2,
against the mean number of returns in 1000 steps, which is 24.3 (the sum of C(2m, m)/4^m for m = 1 to 500). The path
in series2 never returns: the chance of this in 1000 steps is C(1000, 500)/2^1000 = 0.0252.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

STEPS, PATHS = 1000, 5
RNG = np.random.default_rng(1921)
S = np.concatenate([np.zeros((PATHS, 1)), np.cumsum(RNG.choice([-1, 1], size=(PATHS, STEPS)), axis=1)], axis=1)
RETURNS = [(s[1:] == 0).sum() for s in S]
assert RETURNS == [44, 0, 40, 28, 4], RETURNS
MEAN = sum(math.comb(2 * m, m) / 4 ** m for m in range(1, STEPS // 2 + 1))
assert round(MEAN, 1) == 24.3 and round(math.comb(STEPS, STEPS // 2) / 2 ** STEPS, 4) == 0.0252
assert np.abs(S).max() < 3.5 * math.sqrt(STEPS)
COLORS = ["series1", "series2", "series3", "series4", "muted"]
ALT = ("Five jagged paths that start at 0 and wander up and down over 1000 steps, some of them crossing 0 several "
       "times. They stay mostly inside two dashed curves that open like a sideways parabola.")


@figure("p1-random-walk-1d", size=(FULL, 2.3), aspect="auto", alt=ALT)
def walk1d(c):
    Y = 90
    c.axes(0, STEPS + 20, -Y, Y, xlabel="n", ylabel="S_n", xticks=[0, 250, 500, 750, 1000],
           yticks=[-80, -40, 0, 40, 80], origin=(0, -Y), zero="", over=0.0)
    c.segment((0, 0), (STEPS, 0), color="light", width=style.GRID)
    for sgn in (1, -1):
        c.function(lambda n, s=sgn: s * 2 * math.sqrt(n), 0, STEPS, color="ink", width=style.CONSTR, dash="dashed")
    for s, col in zip(S, COLORS, strict=True):
        c.path([(n, float(v)) for n, v in enumerate(s)], color=col, width=style.CONSTR)
    c.label((STEPS, 2 * math.sqrt(STEPS)), r"2\sqrt{n}", pos="right", size="footnotesize")
