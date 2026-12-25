"""P6, Chapter 2, fig:itoi-riemann-error. The mean square error of the left sums for int_0^1 B dB.

For n = 2, 4, ..., 1024 equal steps, 20000 paths from numpy's default generator with the seed 6. By eq:itoi-left-identity
the error of the left sum is (1 - sum of the squared increments)/2, and the program averages its square. The line is the
exact value 1/(2n) of ex:itoi-bdb. The program checks that each estimate is within 5 standard errors of it.
"""

import math

import numpy as np
from mhb.figlib import figure

PATHS = 20000
RNG = np.random.default_rng(6)
NS = [2 ** k for k in range(1, 11)]
EST = []
for n in NS:
    q = np.zeros(PATHS)
    for start in range(0, PATHS, 2000):
        z = RNG.standard_normal((2000, n)) * math.sqrt(1 / n)
        q[start:start + 2000] = np.sum(z ** 2, axis=1)
    e2 = ((1 - q) / 2) ** 2
    m = float(e2.mean())
    se = float(e2.std(ddof=1)) / math.sqrt(PATHS)
    assert abs(m - 1 / (2 * n)) < 5 * se
    EST.append(m)

PTS = [(round(math.log2(n), 4), round(math.log10(m), 4)) for n, m in zip(NS, EST)]
assert all(abs(y + math.log10(2 * 2 ** x)) < 0.05 for x, y in PTS)

ALT = ("A plot on logarithmic axes. Ten dots for 2 to 1024 steps fall along a straight line, so the error "
       "halves each time the number of steps doubles, from about 0.25 down to about 0.0005; the line is the exact value 1 over 2n.")


@figure("p6-itoi-riemann-error", size=(3.2, 2.2), aspect="auto", alt=ALT)
def riemann_error(c):
    c.axes(0, 10.5, -3.6, 0, xlabel=r"\log_2 n", ylabel=r"\log_{10} \mathrm{MSE}", xticks=[1, 4, 7, 10],
           yticks=[-3, -2, -1], over=0.4, origin=(0, -3.6), zero="")
    c.path([(0.5, round(-math.log10(2 * 2 ** 0.5), 4)), (10.5, round(-math.log10(2 * 2 ** 10.5), 4))], color="series1",
           width=0.8)
    for p in PTS:
        c.point(p, color="series2", r=1.6)
