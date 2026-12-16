"""C1, Chapter 7, fig:dls-flops. The time of the Go function Factor (LU with partial pivoting) against n.

The times were measured once on one x86-64 machine (the best of three runs on random normal
matrices) with a test that calls linsys.Factor; times cannot be recomputed here, so they are data. The program fits
a line to log t against log n and checks that its slope is between 2.7 and 3.3, the n^3 growth of the operation
count 2n^3/3 of prop:dls-flops."""

import math

from _c1 import logaxes
from mhb.figlib import WIDE, figure

T = [(50, 0.0001287), (71, 0.0003627), (100, 0.0008396), (141, 0.002098), (200, 0.008552), (283, 0.02166),
     (400, 0.04233), (566, 0.145), (800, 0.5256), (1131, 1.59), (1600, 5.001)]
X = [math.log10(n) for n, _ in T]
Y = [math.log10(t) for _, t in T]
mx, my = sum(X) / len(X), sum(Y) / len(Y)
SLOPE = sum((x - mx) * (y - my) for x, y in zip(X, Y)) / sum((x - mx) ** 2 for x in X)
assert 2.7 < SLOPE < 3.3, SLOPE
for n, t in T:
    assert 4e8 < 2 * n ** 3 / 3 / t < 1.1e9, (n, 2 * n ** 3 / 3 / t)

ALT = ("A plot of the time in seconds against n, both on scales of powers of ten, n from 50 to 1600. Eleven dots "
       "rise along a dashed line of slope 3, from about 10^-4 seconds at n = 50 to 5 seconds at n = 1600.")


@figure("c1-dls-flops", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def flops(c):
    logaxes(c, 1.5, 3.4, -4.5, 1, xlabel="n", ylabel="t", xticks=[2, 3], yticks=[-4, -3, -2, -1, 0, 1],
            over=0.08)
    x0, x1 = 1.65, 3.25
    y0 = my + 3 * (x0 - mx)
    c.curve([(x0, y0), (x1, y0 + 3 * (x1 - x0))], color="ink", width=0.6, dash="dashed")
    for x, y in zip(X, Y):
        c.point((x, y), color="accent", r=1.8)
    c.label((2.9, my + 3 * (2.9 - mx)), "slope 3", pos="above left", math=False, size="footnotesize", gap=4)
