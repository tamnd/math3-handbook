"""G1, Chapter 8, fig:fil-subnet. A subnet of a sequence that is not a subsequence.

(a) The sequence x_n = (-1)^n (1 + 1/n) for n = 1, ..., 12; it has no limit, since its even terms are above 1 and
its odd terms are below -1. (b) The subnet y_t = x_{2 floor(t)} for real t >= 1, a step function with the value
1 + 1/(2n) on [n, n + 1). The map phi(t) = 2 floor(t) has phi(t) >= n for t >= n, so it is cofinal in the sense of
def:fil-subnet, and |y_t - 1| <= 1/(2 floor(t)) tends to 0; the dashed line is the limit 1. The program checks these
facts on a grid of t, and checks that y_t is a term x_m of the sequence with m = phi(t).
"""

import math

from mhb.figlib import FULL, figure

N = 12
T1 = 6.0


def x(n):
    return (-1) ** n * (1 + 1 / n)


def phi(t):
    return 2 * math.floor(t)


def y(t):
    return x(phi(t))


for k in range(100, 1000):
    t = k / 100
    assert phi(t) >= math.floor(t) and abs(y(t) - 1) <= 1 / (2 * math.floor(t)) + 1e-12
    assert y(t) == 1 + 1 / (2 * math.floor(t))
assert all(x(n) > 1 for n in range(2, N + 1, 2)) and all(x(n) < -1 for n in range(1, N + 1, 2))
ALT = ("Two graphs. (a) Dots of a sequence against n from 1 to 12: the dots alternate between values above 1 that "
       "fall toward 1 and values below minus 1 that rise toward minus 1. (b) A step function of a real variable t "
       "from 1 to 6: each step is a horizontal piece at the height of an even term of the sequence, so the steps "
       "come down toward the dashed line at height 1.")


@figure("g1-fil-subnet", size=(FULL, 2.0), panels=2, aspect="auto", alt=ALT)
def subnet(a, b):
    a.axes(0, N + 1.2, -2.1, 2.1, xlabel="n", ylabel="x_n", xticks=[1, 4, 8, 12], yticks=[-1, 1])
    for n in range(1, N + 1):
        a.point((n, x(n)), r=1.3, color="accent")
    for v in (1, -1):
        a.segment((0, v), (N + 0.5, v), color="muted", width=0.5, dash="dashed")
    b.axes(0, T1 + 0.5, -2.1, 2.1, xlabel="t", ylabel="y_t", xticks=[1, 2, 3, 4, 5, 6], yticks=[-1, 1])
    b.segment((0, 1), (T1 + 0.5, 1), color="ink", width=0.6, dash="dashed")
    for n in range(1, int(T1) + 1):
        v = y(n)
        end = min(n + 1, T1 + 0.4)
        b.curve([(n, v), (end, v)])
        b.point((n, v), r=1.3, color="accent")
        if n + 1 <= T1 + 0.4:
            b.point((n + 1, v), r=1.3, color="accent", hollow=True)
