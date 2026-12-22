"""N8, Chapter 8, fig:tdis-delta. Two partial sums of the Fourier series of the comb.

D_N(x) = sum over |k| <= N of e^(2 pi i k x) = 1 + 2 sum_{k=1}^N cos(2 pi k x) for N = 2 and N = 8 on [-1.5, 1.5].
The peaks at the integers have the heights 5 and 17. The program checks these, and that the integral of each sum over
one period is 1.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def dn(n, x):
    return 1 + 2 * sum(math.cos(2 * PI * k * x) for k in range(1, n + 1))


assert dn(2, 0) == 5 and dn(8, 0) == 17 and abs(dn(8, 1) - 17) < 1e-12
for n in (2, 8):
    assert abs(sum(dn(n, j / 100) for j in range(100)) / 100 - 1) < 1e-12
LOW = min(dn(8, x / 5000) for x in range(5000))
assert -4 < LOW < -3.5

ALT = ("Two curves of period 1 on the interval from -1.5 to 1.5. The dashed curve has peaks of height 5 at -1, 0 and 1. "
       "The solid curve has narrow peaks of height 17 there and small oscillations between them.")


@figure("n8-tdis-delta", size=(FULL * 0.9, 2.2), aspect="auto", alt=ALT)
def delta(c):
    c.axes(-1.6, 1.5, -4, 18, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[5, 17], over=0.12, origin=(-1.6, 0))
    c.function(lambda x: dn(8, x), -1.5, 1.5, n=1500, color="accent", width=1.1)
    c.function(lambda x: dn(2, x), -1.5, 1.5, n=400, color="ink", dash="dashed", width=1.0)
    c.label((1.03, 14), "N=8", pos="right", size="footnotesize", color="accent")
    c.label((1.1, 3.6), "N=2", pos="right", size="footnotesize")
