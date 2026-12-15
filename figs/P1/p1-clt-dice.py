"""P1, Chapter 11, fig:clt-dice. The law of the sum of n dice, standardized, against the normal density.

For n = 1, 2, 5, 20 the program convolves the law of one die n times. The sum S_n has the mean 3.5 n and the standard
deviation s_n = sqrt(35 n / 12). Each value k is drawn at z = (k - 3.5 n) / s_n as a bar of height s_n P(S_n = k),
so that the bars carry the area 1 like a density (the values are 1 / s_n apart). The curve is the standard normal
density. The program checks the largest gaps between the bar heights and the curve that the caption quotes:
0.148, 0.033, 0.0125 and 0.0032, falling with n.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

NS = (1, 2, 5, 20)


def law(n):
    p = np.array([1.0])
    for _ in range(n):
        p = np.convolve(p, np.ones(6) / 6)
    return np.arange(n, 6 * n + 1), p


def phi(z):
    return math.exp(-z * z / 2) / math.sqrt(2 * math.pi)


BARS = {}
for n, want in zip(NS, (0.148, 0.033, 0.0125, 0.0032)):
    k, p = law(n)
    s = math.sqrt(35 * n / 12)
    z = (k - 3.5 * n) / s
    h = s * p
    BARS[n] = list(zip(z, h))
    assert abs(p.sum() - 1) < 1e-12
    gap = max(abs(hh - phi(zz)) for zz, hh in BARS[n])
    assert abs(gap - want) < 0.05 * want, (n, gap)

ALT = ("Four small panels, for 1, 2, 5 and 20 dice. Each shows vertical bars for the probabilities of the "
       "standardized sum and a bell curve. For one die the six bars are equal and do not fit the curve; for two "
       "dice they form a tent; for 5 and 20 dice their tops follow the bell curve closely.")


@figure("p1-clt-dice", size=(FULL, 1.55), panels=4, share=False, aspect="auto", alt=ALT)
def dice(*panels):
    for c, n in zip(panels, NS):
        c.axes(-3.2, 3.2, 0, 0.5, xlabel="z", ylabel="", xticks=[-2, 0, 2], yticks=[0.4] if n == 1 else [],
               origin=(-3.2, 0), zero="", over=0.03)
        width = 2.2 if n < 20 else 1.0
        for z, h in BARS[n]:
            if abs(z) <= 3.2:
                c.segment((z, 0), (z, h), color="muted", width=width)
        c.function(phi, -3.2, 3.2, color="accent", width=style.VECTOR)
        c.caption = rf"$n = {n}$"
