"""T3, Chapter 11, fig:anbv-titchmarsh. The sum of tau(p - 1) for p <= x, divided by x, for x from 10^2 to 10^6.

The program checks the sums 19069, 191593 and 1926814 for 10^4, 10^5 and 10^6."""

from math import log10

import numpy as np

from _anpt import primes
from mhb.figlib import FULL, figure

N = 10 ** 6
tau = np.zeros(N + 1, dtype=np.int64)
for d in range(1, N + 1):
    if d * d > N:
        break
    tau[d * d] += 1
    tau[d * (d + 1):: d] += 2
P = np.array(primes(N))
steps = np.zeros(N + 1, dtype=np.int64)
steps[P] = tau[P - 1]
S = np.cumsum(steps)
assert [int(S[10 ** k]) for k in (4, 5, 6)] == [19069, 191593, 1926814] and S[20] == 31
C = 1.9435964369
XS = sorted({round(10 ** (2 + i / 120)) for i in range(481)})
V = [float(S[x] / x) for x in XS]
print(min(V), max(V), V[0], V[-1])
assert 1.4 < min(V) and max(V) < 2.1
ALT = ("A solid curve for x from 100 to a million on a logarithmic axis. It jumps up and down between %.2f and %.2f for x up to 1000, "
       "becomes smooth and rises slowly to 1.927 at the right. The dashed horizontal line at 1.9436 lies a little above it."
       % (min(V), max(v for x, v in zip(XS, V) if x <= 1000)))


@figure("t3-anbv-titchmarsh", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def ratio(c):
    c.axes(2, 6, 1.4, 2.1, xlabel="x", ylabel="", xticks=[2, 3, 4, 5, 6], xticklabels=["10^{%d}" % k for k in range(2, 7)],
           yticks=[1.4, 1.6, 1.8, 2.0], yticklabels=["1.4", "1.6", "1.8", "2.0"], origin=(2, 1.4), over=0.03, zero="")
    c.curve([(2, C), (6, C)], color="series2", dash="dashed", width=1.0)
    c.curve([(log10(x), v) for x, v in zip(XS, V)], color="series1", width=1.0)
    c.label((5.5, C), "C = 1.9436", pos="above", size="small", color="series2")
