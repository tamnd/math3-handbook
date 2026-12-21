"""C5, Chapter 5, fig:clf-bayes. The Bayes classifier of two Gaussian classes on the line: the priors 0.7 and 0.3,
the means 0 and 2 and the variance 1. The curves are 0.7 f_0 and 0.3 f_1; they cross at the Bayes boundary
x = 1 + log(7/3) / 2 = 1.4236, and the area under the smaller of the two is the Bayes error 0.0541 + 0.0847 = 0.1387.
The ticks are 200 simulated pairs (seed 20260501): for each, a uniform number below 0.3 gives class 1, and then a
standard normal number plus twice the class gives X. There are 42 of class 1, and the Bayes classifier misplaces 22.
The program checks these numbers."""

import math

import numpy as np

from _clf import BAYES_SEED, Rng
from mhb.figlib import WIDE, figure


def phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def f0(x):
    return 0.7 * np.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def f1(x):
    return 0.3 * np.exp(-(x - 2) ** 2 / 2) / math.sqrt(2 * math.pi)


B = 1 + math.log(7 / 3) / 2
assert round(B, 4) == 1.4236 and abs(f0(B) - f1(B)) < 1e-15
R0, R1 = 0.7 * (1 - phi(B)), 0.3 * phi(B - 2)
assert (round(R0, 4), round(R1, 4), round(R0 + R1, 4)) == (0.0541, 0.0847, 0.1387)
rng, PAIRS = Rng(BAYES_SEED), []
for _ in range(200):
    y = 1 if rng.float() < 0.3 else 0
    PAIRS.append((rng.normal() + 2 * y, y))
assert sum(y for _, y in PAIRS) == 42
assert sum((x > B) != (y == 1) for x, y in PAIRS) == 22
assert all(-3.6 < x < 5.6 for x, _ in PAIRS)

ALT = ("Two bell curves on a line from -3.5 to 5.5: a tall one centred at 0 and a lower one centred at 2. They cross "
       "at a dashed vertical line at 1.4236. The area under the lower of the two curves at each point is shaded, a "
       "thin region on both sides of the line. Below the axis, short ticks mark 158 points of class 0; above it, "
       "ticks mark 42 points of class 1.")


@figure("c5-clf-bayes", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def bayes(c):
    c.axes(-3.6, 5.6, -0.07, 0.3, xlabel="x", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3, 4, 5], yticks=[0.1, 0.2],
           over=0.3, zero="")
    xs = np.linspace(-3.6, 5.6, 400)
    low = np.minimum(f0(xs), f1(xs))
    c.region(list(zip(xs, low)) + [(5.6, 0), (-3.6, 0)], color="series3", k=0.5)
    c.curve(list(zip(xs, f0(xs))), color="series1")
    c.curve(list(zip(xs, f1(xs))), color="series2")
    c.path([(B, -0.07), (B, 0.3)], color="ink", width=0.7, dash="dashed")
    for x, y in PAIRS:
        if y == 1:
            c.segment((x, 0.008), (x, 0.03), color="series2", width=0.4)
        else:
            c.segment((x, -0.045), (x, -0.065), color="series1", width=0.4)
    c.label((-0.9, f0(-0.9)), r"0.7 f_0", pos="above left", color="series1", size="footnotesize")
    c.label((3.0, f1(3.0)), r"0.3 f_1", pos="above right", color="series2", size="footnotesize")
    c.label((B, 0.3), r"x = 1.4236", pos="right", size="footnotesize")
