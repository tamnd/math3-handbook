"""N23, Chapter 13, fig:jkbn-bernstein. The Bernstein polynomials of |x - 1/2| on [0, 1] for n = 4, 16 and 64.

The program checks the errors at 1/2 against 2^(-n-1) binom(n, n/2) and against the numbers of the caption, and that no error on a grid is
larger.
"""

import math

from mhb.figlib import figure


def f(x):
    return abs(x - 0.5)


def B(n, x):
    b = [f(k / n) for k in range(n + 1)]
    for m in range(n, 0, -1):
        for k in range(m):
            b[k] = (1 - x) * b[k] + x * b[k + 1]
    return b[0]


for _n, _e in ((4, 0.1875), (16, 0.0982), (64, 0.0497)):
    _v = B(_n, 0.5)
    assert abs(_v - math.comb(_n, _n // 2) / 2 ** (_n + 1)) < 1e-14 and abs(_v - _e) < 5e-5
    assert all(-1e-14 <= B(_n, k / 50) - f(k / 50) <= _v + 1e-14 for k in range(51))

ALT = ("A thin line with a corner: it falls from one half at x = 0 to 0 at x = one half and rises to one half at x = 1. Three smooth "
       "curves lie above it and touch it at both ends. The dotted one is the highest, with 0.19 in the middle. The dashed one has 0.1 "
       "there, and the solid one has 0.05 and follows the line closely elsewhere.")


@figure("n23-jkbn-bernstein", size=(4.77, 2.7), aspect="auto", alt=ALT)
def bernstein(c):
    c.axes(0, 1.02, 0, 0.52, xlabel="x", ylabel="", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0.1, 0.2, 0.3, 0.4, 0.5], over=0.03,
           zero="", origin=(0, 0))
    c.path([(0, 0.5), (0.5, 0), (1, 0.5)], color="ink", width=0.5)
    c.function(lambda x: B(4, x), 0, 1, n=100, color="series3", width=1.1, dash="dotted")
    c.function(lambda x: B(16, x), 0, 1, n=100, color="series2", width=1.1, dash="dashed")
    c.function(lambda x: B(64, x), 0, 1, n=160, color="series1", width=1.3)
