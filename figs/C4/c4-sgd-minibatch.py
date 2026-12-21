"""C4, Chapter 11, fig:sgd-minibatch. The error after one epoch of mini-batch SGD against the batch size b.

The data are MeanData(1000, 1) of examples/C4/stochastic, with abar = -0.0362309 and sigma^2 = 0.328754, and the
function is f(x) = (1/n) sum (1/2)(x - a_i)^2 with n = 1000. One epoch costs n gradients of the f_i, so it has n/b
steps with batches of size b. With the constant step alpha = 0.1 from x_0 = 3, the error after one epoch is exactly
E(x - abar)^2 = q e_0 + (alpha sigma^2/(b (2 - alpha))) (1 - q) with q = (1 - alpha)^(2n/b) and e_0 = 9.21870, for
batches drawn with replacement (prop:sgd-minibatch-variance). The first term, from the start, grows with b; the second,
from the noise, falls like 1/b. Over the divisors b of 1000 the error is least at b = 20, where it is 0.00110998; it is
0.0173028 at b = 1 and 7.46715 at b = 1000. Batches drawn without replacement multiply the second term by
(n - b)/(n - 1), which changes the error at b = 20 to 0.00109353. The program checks these numbers, and checks the
formula against the mean over 1000 runs (seeds 1 to 1000) within 10% at b = 1, 5, 20, 50 and 200."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

from _c4sgd import VRand, mean_data

A, ABAR, S2 = mean_data(1000, 1)
N, AL, E0 = 1000, 0.1, (3 - ABAR) ** 2
BS = [b for b in range(1, N + 1) if N % b == 0]


def parts(b, without=False):
    q = (1 - AL) ** (2 * N // b)
    v = S2 / b * ((N - b) / (N - 1) if without else 1)
    return q * E0, AL * v / (2 - AL) * (1 - q)


def total(b, without=False):
    return sum(parts(b, without))


def monte_carlo(b):
    v = VRand(range(1, 1001))
    x = np.full(1000, 3.0)
    for _ in range(N // b):
        g = np.zeros(1000)
        for _ in range(b):
            g += A[v.intn(N)]
        x = x - AL * (x - g / b)
    return float(np.mean((x - ABAR) ** 2))


MC = {b: monte_carlo(b) for b in (1, 5, 20, 50, 200)}
best = min(BS, key=total)
assert len(BS) == 16 and best == 20 and abs(total(20) - 0.00110998) < 1e-8
assert abs(total(1) - 0.0173028) < 1e-7 and abs(total(1000) - 7.46715) < 1e-5
assert abs(total(20, True) - 0.00109353) < 1e-8
for b, m in MC.items():
    assert abs(m / total(b) - 1) < 0.1

ALT = ("A plot of the error after one epoch against the batch size b from 1 to 1000, both on logarithmic scales, with "
       "dots at the 16 divisors of 1000. Two dashed curves show the parts: the part from the start rises steeply "
       "from far below 10^-6 to 7.5 at b = 1000, and the part from the noise falls from 0.017 to about 3 10^-6. The "
       "total follows the noise part up to b = 20, where it is least, 0.0011, and then follows the start part up. "
       "Five open circles, Monte Carlo means over 1000 runs, lie on the total.")


@figure("c4-sgd-minibatch", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def minibatch(c):
    Y0, Y1 = -6.0, 1.0
    c.view(-0.3, 3.7, Y0 - 1.0, Y1 + 0.6)
    c.axes(0, 3, Y0, Y1, xlabel="b", ylabel="", origin=(0, Y0), zero="", over=0.25,
           xticks=[0, 1, 2, 3], xticklabels=["1", "10", "100", "1000"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"])
    lb = [math.log10(b) for b in BS]
    start = [(x, math.log10(parts(b)[0])) for x, b in zip(lb, BS) if parts(b)[0] > 10**Y0]
    noise = [(x, math.log10(parts(b)[1])) for x, b in zip(lb, BS)]
    first = next(i for i, b in enumerate(BS) if parts(b)[0] > 10**Y0)
    if first > 0:
        b0, b1 = BS[first - 1], BS[first]
        y0, y1 = math.log10(parts(b0)[0]), math.log10(parts(b1)[0])
        t = (Y0 - y0) / (y1 - y0)
        start.insert(0, (lb[first - 1] + t * (lb[first] - lb[first - 1]), Y0))
    c.curve(start, color="series2", width=0.7, dash="dashed")
    c.curve(noise, color="series3", width=0.7, dash="dashed")
    c.curve([(x, math.log10(total(b))) for x, b in zip(lb, BS)], color="series1", width=1.1)
    for x, b in zip(lb, BS):
        c.point((x, math.log10(total(b))), color="series1", r=1.3)
    for b, m in MC.items():
        c.point((math.log10(b), math.log10(m)), color="ink", r=2.0, hollow=True)
    c.label((2.0, 0.6), r"\text{start}", pos="left", color="series2", size="footnotesize")
    c.label((2.3, math.log10(parts(200)[1])), r"\text{noise}", pos="below left", color="series3",
            size="footnotesize")
    c.label((math.log10(20), math.log10(total(20))), r"b = 20", pos="below left", color="series1", size="footnotesize")
