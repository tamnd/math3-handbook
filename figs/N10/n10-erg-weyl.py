"""N10, Chapter 11, fig:erg-weyl. The star discrepancy D*_N of three equidistributed sequences against N.

The sequences are n alpha mod 1 and n^2 alpha mod 1 with alpha = (sqrt 5 - 1)/2, and sqrt n mod 1, for
n = 1, ..., N, with N from 10 to 10^5 (13 values, 10^(k/3) rounded). The points n^2 alpha mod 1 are computed
exactly from the 60 decimal digits of alpha (from an integer square root), the points sqrt n mod 1 from math.isqrt
and a floating square root. D*_N comes from sorting (alg:erg-discrepancy). Both axes are logarithmic; the dashed
lines have the slopes -1 and -1/2. The program checks that the sorting formula agrees with the definition for
N = 10 and 100; that for n alpha, N D*_N / log N stays below 0.5; that sqrt N D*_N stays between 0.8 and 1.1
for sqrt n and between 0.4 and 1 for n^2 alpha; and the values 0.0000301, 0.0016006 and 0.00316 of D*_N at
N = 10^5 for the three sequences. The dashed lines are 1/N and 1/sqrt N.
"""

import math

from mhb.figlib import WIDE, figure, style

from ergkit import GOLDEN, discrepancy
from n10tick import halo_ticks

NMAX = 100000
D = 60
A = (math.isqrt(5 * 10 ** (2 * D)) - 10 ** D) // 2           # floor(alpha 10^D), up to 1
assert abs(A / 10 ** D - GOLDEN) < 1e-15
LIN = [((n * A) % 10 ** D) / 10 ** D for n in range(1, NMAX + 1)]
SQ = [((n * n * A) % 10 ** D) / 10 ** D for n in range(1, NMAX + 1)]
RT = [math.sqrt(n) - math.isqrt(n) for n in range(1, NMAX + 1)]
NS = [round(10 ** (k / 3)) for k in range(3, 16)]
assert NS[0] == 10 and NS[-1] == NMAX


def brute(xs):
    n, d = len(xs), 0.0
    for t in xs:
        d = max(d, abs(sum(x < t for x in xs) / n - t), abs(sum(x <= t for x in xs) / n - t))
    return d


for xs in (LIN, SQ, RT):
    for n in (10, 100):
        assert abs(discrepancy(xs[:n]) - brute(xs[:n])) < 1e-12
DL = [discrepancy(LIN[:n]) for n in NS]
DS = [discrepancy(SQ[:n]) for n in NS]
DR = [discrepancy(RT[:n]) for n in NS]
assert all(n * d / math.log(n) < 0.5 for n, d in zip(NS, DL))
assert all(0.8 < math.sqrt(n) * d < 1.1 for n, d in zip(NS, DR))
assert all(0.4 < math.sqrt(n) * d < 1 for n, d in zip(NS, DS))
assert [round(d, 7) for d in (DL[-1], DS[-1], DR[-1])] == [3.01e-05, 0.0016006, 0.00316]

ALT = ("Three rows of points on logarithmic axes, the discrepancy against N from 10 to 10 to the 5. The points for "
       "n alpha in the accent fall fastest, a little above a dashed line of slope minus 1. The points for "
       "n squared alpha, hollow, and for the square root of n, small and black, fall more slowly, on and below a "
       "dashed line of slope minus one half.")


@figure("n10-erg-weyl", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def weyl(c):
    c.view(0.55, 5.95, -5.45, 0.2)
    c.axes(1, 5, -5, -0.2, xlabel="N", ylabel=r"D^*_N", xticks=[1, 2, 3, 4, 5],
           xticklabels=["10", "10^2", "10^3", "10^4", "10^5"], yticks=[-5, -4, -3, -2, -1],
           yticklabels=["10^{-5}", "10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}"], origin=(1, -5), zero="", over=0.3)
    lx = [math.log10(n) for n in NS]
    c.segment((1, -1), (5, -5), color="muted", dash="dashed", width=style.CTRL)
    c.segment((1, -0.5), (5, -2.5), color="muted", dash="dashed", width=style.CTRL)
    for ds, col, hollow, r in ((DL, "accent", False, 1.8), (DS, "ink", True, 1.8), (DR, "ink", False, 1.3)):
        for x, d in zip(lx, ds):
            c.point((x, math.log10(d)), color=col, hollow=hollow, r=r)
    c.label((5.05, math.log10(DL[-1])), r"n\alpha", pos="right", size="small", color="accent")
    c.label((5.05, math.log10(DS[-1]) - 0.3), r"n^2\alpha", pos="right", size="small")
    c.label((5.05, math.log10(DR[-1]) + 0.3), r"\sqrt{n}", pos="right", size="small")
    halo_ticks(c)
