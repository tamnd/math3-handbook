"""C1, Chapter 5, fig:tgi-cost. The number of complex multiplications of the direct sum and of the FFT against N.

The direct sum needs N^2 products and the radix-2 FFT (N/2) log2 N. The program counts the products by twiddle
factors in its FFT for N = 2, ..., 2^12 and checks that the count is at most (N/2) log2 N (the factors equal to 1
are not counted), and that the ratio N^2/((N/2) log2 N) is 2N/log2 N, about 205 at N = 1024 and 2e5 at N = 2^21.
"""

import math

import numpy as np

from _c1 import logaxes
from _tgi import fft
from mhb.figlib import FULL, figure, style

for p in range(1, 13):
    n = 2 ** p
    cnt = []
    fft(np.ones(n), count=cnt)
    assert cnt[0] <= n // 2 * p and cnt[0] == n // 2 * p - (n - 1), (n, cnt[0])
P = list(range(1, 22))
DIRECT = [2.0 ** (2 * p) for p in P]
FAST = [2.0 ** (p - 1) * p for p in P]
assert abs(DIRECT[9] / FAST[9] - 204.8) < 1e-9 and abs(DIRECT[20] / FAST[20] - 2 ** 22 / 21) < 1e-6

ALT = ("A plot against N from 2 to about 2 million on scales of powers of ten. The black line of slope 2 for the "
       "direct sum, N^2, rises to 4 times 10^12. The accent line for the FFT, (N/2) log2 N, rises with slope "
       "a little above 1 to about 2 times 10^7. At N = 1024 the two are 10^6 and 5120.")


@figure("c1-tgi-cost", size=(FULL, 2.2), aspect="auto", alt=ALT)
def cost(c):
    logaxes(c, 0, 7, 0, 13, xlabel="N", ylabel="", xticks=[0, 1, 2, 3, 4, 5, 6, 7], yticks=[0, 3, 6, 9, 12], over=0.4)
    xs = [p * math.log10(2) for p in P]
    c.polyline([(x, math.log10(v)) for x, v in zip(xs, DIRECT)], color="ink", width=style.CURVE)
    c.polyline([(x, math.log10(v)) for x, v in zip(xs, FAST)], color="accent", width=style.CURVE)
    for x, d, f in zip(xs, DIRECT, FAST):
        c.point((x, math.log10(d)), r=1.3)
        c.point((x, math.log10(f)), r=1.3, color="accent")
    c.label((4.5, 9), r"N^2", pos="above left", size="footnotesize", gap=3)
    c.label((5.5, math.log10(2 ** (5.5 / math.log10(2) - 1) * 5.5 / math.log10(2))), r"\tfrac{N}{2} \log_2 N",
            pos="below right", size="footnotesize", color="accent", gap=3)
