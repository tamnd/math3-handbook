"""P1, Chapter 11, fig:clt-cdf. Distribution functions of standardized coin sums, against Phi.

S_n is the sum of n independent signs, each +1 or -1 with probability 1/2, so S_n = 2B - n with B binomial(n, 1/2),
the mean 0 and the variance n. The distribution function of Z_n = S_n / sqrt(n) is a staircase with jumps at the points
(2k - n) / sqrt(n). The program draws it for n = 4, 16, 64 with Phi (dashed). It checks the largest distances to Phi
that the caption quotes: 0.1875, 0.098 and 0.050. Each one is half the jump at 0, P(S_n = 0) / 2.
"""

import math

from mhb.figlib import FULL, figure, style

NS = (4, 16, 64)


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


STEPS = {}
for n, want in zip(NS, (0.1875, 0.098, 0.050)):
    pm = [math.comb(n, k) / 2 ** n for k in range(n + 1)]
    pts, d, F = [(-3.0, 0.0)], 0.0, 0.0
    for k in range(n + 1):
        z = (2 * k - n) / math.sqrt(n)
        d = max(d, abs(F - Phi(z)))
        if abs(z) <= 3:
            pts.append((z, F))
        F += pm[k]
        d = max(d, abs(F - Phi(z)))
        if abs(z) <= 3:
            pts.append((z, F))
    pts.append((3.0, F if (n - 0) / math.sqrt(n) <= 3 else pts[-1][1]))
    STEPS[n] = pts
    assert abs(d - want) < 1e-3 and abs(d - pm[n // 2] / 2) < 1e-12

ALT = ("One panel with three staircases rising from 0 to 1 for z from -3 to 3, with 5, 17 and 65 steps, and a "
       "dashed smooth S shaped curve. Each staircase crosses the S curve at its steps; the one with the most steps "
       "stays closest to the curve.")


@figure("p1-clt-cdf", size=(FULL, 2.2), aspect="auto", alt=ALT)
def cdf(a):
    a.axes(-3, 3, 0, 1.05, xlabel="z", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[0.5, 1], origin=(-3, 0),
           zero="", over=0.06)
    for i, n in enumerate(NS):
        a.path(STEPS[n], color=f"series{i + 1}", width=style.VECTOR)
    a.function(Phi, -3, 3, color="ink", width=style.CONSTR, dash="dashed")
    for i, n in enumerate(NS):
        a.label((-2.6, 0.92 - 0.11 * i), f"n = {n}", pos="right", size="scriptsize", color=f"series{i + 1}")
    a.label((1.5, Phi(1.5)), r"\Phi", pos="below right", size="footnotesize")
