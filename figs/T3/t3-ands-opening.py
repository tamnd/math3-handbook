"""T3, Chapter 1, fig:ands-opening. The number of divisors of n up to 200, the mean of 41 values, and log x + 2 gamma.

The program checks the sum 1098, the values at 180 and 181, and the distance of the mean from the dashed curve."""

import math

from _ands import GAMMA, tau
from mhb.figlib import FULL, figure

N, W = 200, 20
T = [0] + [tau(n) for n in range(1, N + W + 1)]
assert sum(T[1:N + 1]) == 1098 and T[180] == 18 and T[181] == 2
MEAN = [(n, sum(T[n - W:n + W + 1]) / (2 * W + 1)) for n in range(W + 1, N + 1)]
assert all(abs(m - math.log(n) - 2 * GAMMA) < 0.5 for n, m in MEAN)
ALT = ("Dots for the number of divisors of n from 1 to 200. Many dots lie at 2, the primes, and the others jump up to 18 "
       "at n = 180. A solid line, the mean of 41 neighboring values, rises slowly from about 4.3 to about 6.5. A dashed "
       "curve, log x plus twice Euler's constant, runs close to it.")


@figure("t3-ands-opening", size=(FULL, 2.5), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, N, 0, 18, xlabel="n", ylabel=r"\tau(n)", xticks=range(0, N + 1, 50), yticks=range(0, 19, 6), over=1.0,
           zero="0")
    for n in range(1, N + 1):
        c.point((n, T[n]), color="muted", r=1.0)
    c.curve([(x, math.log(x) + 2 * GAMMA) for x in range(1, N + 1)], color="ink", width=1.0, dash="dashed")
    c.curve(MEAN, color="accent", width=1.4)
