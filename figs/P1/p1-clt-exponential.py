"""P1, Chapter 11, fig:clt-exponential. Standardized sums of exponential variables, against the normal density.

The sum S_n of n independent exponential variables with the mean 1 has the gamma density x^(n-1) e^(-x) / (n-1)!
for x > 0, the mean n and the variance n. The standardized sum Z_n = (S_n - n) / sqrt(n) has the density
sqrt(n) g_n(n + sqrt(n) z). The program draws it for n = 1, 3, 10, 50 with the standard normal density (dashed).
It checks that the peak of Z_n is at z = -1 / sqrt(n), left of 0, and the largest gaps to the normal density that the
caption quotes: 0.161, 0.070 and 0.028 for n = 3, 10, 50 (for n = 1 the density jumps from 0 to 1 at z = -1).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

NS = (1, 3, 10, 50)


def dens(n, z):
    x = n + math.sqrt(n) * z
    if x <= 0:
        return 0.0
    return math.sqrt(n) * math.exp((n - 1) * math.log(x) - x - math.lgamma(n))


def phi(z):
    return math.exp(-z * z / 2) / math.sqrt(2 * math.pi)


ZS = np.linspace(-3, 4, 7001)
for n, want in zip(NS[1:], (0.161, 0.070, 0.028)):
    v = np.array([dens(n, z) for z in ZS])
    assert abs(ZS[np.argmax(v)] + 1 / math.sqrt(n)) < 2e-3
    gap = max(abs(a - phi(z)) for z, a in zip(ZS, v))
    assert abs(gap - want) < 1e-3, (n, gap)

ALT = ("One panel with four curves and a dashed bell curve, for z from -3 to 4. The curve for n = 1 jumps up to 1 "
       "at z = -1 and decays; the curves for n = 3, 10 and 50 are skewed humps with a long right tail that come "
       "closer to the bell curve as n grows.")


@figure("p1-clt-exponential", size=(FULL, 2.3), aspect="auto", alt=ALT)
def exponential(a):
    a.axes(-3, 4, 0, 1.05, xlabel="z", ylabel="", xticks=[-2, -1, 0, 1, 2, 3], yticks=[0.5, 1], origin=(-3, 0),
           zero="", over=0.06)
    a.function(phi, -3, 4, color="ink", width=style.CONSTR, dash="dashed")
    for i, n in enumerate(NS):
        z0 = -math.sqrt(n) + 1e-6 if n == 1 else -3
        if n == 1:
            a.segment((-1, 0), (-1, 1), color="series1", width=style.VECTOR)
        a.function(lambda z, n=n: dens(n, z), z0, 4, n=400, color=f"series{i + 1}", width=style.VECTOR)
    for i, n in enumerate(NS):
        a.label((2.4, 0.95 - 0.11 * i), f"n = {n}", pos="right", size="scriptsize", color=f"series{i + 1}")
    a.label((-2.0, phi(-2.0)), r"\varphi", pos="above left", size="footnotesize")
