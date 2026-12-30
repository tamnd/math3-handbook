"""D9, Chapter 9, fig:gsip-tail. The Fourier weights W^k[Maj_101] at the odd levels k = 1, 3, ..., 101 (blue dots)
and the weights (1 - gamma)^(2k) W^k of T_{1-gamma} Maj_101 for gamma = 0.1 (orange dots), on a logarithmic scale.

All weights are exact: hat Maj_n(S) for |S| = k is 2^-n times the sum over j minus signs in S and m minus signs
outside S of C(k, j) C(n - k, m) (-1)^j sgn(n - 2(j + m)), and W^k = C(n, k) hat Maj_n(k)^2. The program checks
that the weights sum to 1, that W^1 = 0.6398 to four places, that the even levels are 0, and that the noisy
weights fall below 10^-11 at the top level, while W^101 = 0.0063.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style

N = 101
GAMMA = 0.1


def coef(k):
    s = 0
    for j in range(k + 1):
        for m in range(N - k + 1):
            t = math.comb(k, j) * math.comb(N - k, m) * (-1) ** j
            s += t if N - 2 * (j + m) > 0 else -t
    return Fraction(s, 2 ** N)


W = {k: coef(k) ** 2 * math.comb(N, k) for k in range(0, N + 1)}
assert sum(W.values()) == 1
assert all(W[k] == 0 for k in range(0, N + 1, 2))
assert abs(float(W[1]) - 0.6398) < 5e-5 and abs(float(W[N]) - 0.0063) < 5e-5
NOISY = {k: float(W[k]) * (1 - GAMMA) ** (2 * k) for k in range(1, N + 1, 2)}
assert NOISY[N] < 1e-11 and max(math.log10(float(W[k])) for k in NOISY) < 0
assert min(math.log10(v) for v in NOISY.values()) > -12

ALT = ("Two rows of dots over the odd levels from 1 to 101, on a logarithmic scale from 10 to the -12 up to 1. "
       "The upper row, the weights of the majority of 101 bits, falls from about 0.64 at level 1 to about 0.0015 "
       "near level 77 and then rises to about 0.006 at level 101. The lower row, the weights after the noise, falls "
       "to about 3 times 10 to the -12 at level 99 and rises a little at level 101.")


@figure("d9-gsip-tail", size=(4.2, 2.4), aspect="auto", alt=ALT)
def draw(c):
    ticks = [-12, -9, -6, -3, 0]
    c.axes(0, 104, -12, 0, xlabel="k", ylabel="", xticks=[1, 21, 41, 61, 81, 101], yticks=ticks,
           yticklabels=["10^{%d}" % t if t else "1" for t in ticks], over=0.3, origin=(0, -12), zero="")
    for k in NOISY:
        c.point((k, math.log10(float(W[k]))), color="series1", r=1.5)
        c.point((k, math.log10(NOISY[k])), color="series2", r=1.5)
    c.label((58, -2.4), r"W^k[\mathrm{Maj}_{101}]", pos="above", color="series1", size="footnotesize")
    c.label((40, -6.9), r"(0.9)^{2k} \, W^k", pos="below left", color="series2", size="footnotesize")
