"""C1, Chapter 6, fig:qdr-gauss-vs-cc. Gauss-Legendre against Clenshaw-Curtis for three integrals over [-1, 1].

(a) e^x, (b) 1/(1 + 16 x^2), (c) |x|^3. Gauss uses N nodes and Clenshaw-Curtis the N = n + 1 Chebyshev points
cos(j pi/n), n even, so both use N values of f; N = 3, 5, ..., 65. The program checks that for e^x Gauss reaches
2e-15 by N = 7 and Clenshaw-Curtis by N = 13; that for 1/(1 + 16x^2) the two errors stay within a factor 5 of each
other down to 1e-10 (both fall like 1.28^-2N, the rate of the poles at +-i/4); and that for |x|^3 both fall like
N^-4 (N^4 times the error between 0.5 and 4 at N = 33 and N = 65).
"""

import math

from _c1 import logaxes
from _qdr import clenshaw_curtis, gauss
from mhb.figlib import FULL, figure, style

FS = [(math.exp, math.e - 1 / math.e), (lambda x: 1 / (1 + 16 * x * x), math.atan(4) / 2),
      (lambda x: abs(x) ** 3, 0.5)]
NS = list(range(3, 66, 2))
ERR = [{N: (abs(gauss(f, -1, 1, N) - I), abs(clenshaw_curtis(f, N - 1) - I)) for N in NS} for f, I in FS]
assert all(ERR[0][N][0] < 2e-15 for N in NS if N >= 7) and all(ERR[0][N][1] < 2e-15 for N in NS if N >= 13)
for N in NS:
    g, cc = ERR[1][N]
    if g > 1e-10:
        assert 0.2 < g / cc < 5, (N, g / cc)
RHO = 0.25 + math.sqrt(1 + 1 / 16)
assert 0.1 < ERR[1][41][0] * RHO ** 82 < 10
for N in (33, 65):
    assert all(0.5 < N ** 4 * e < 4 for e in ERR[2][N]), (N, ERR[2][N])


def y(v):
    return max(math.log10(v), -16) if v > 0 else -16


ALT = ("Three panels of the error against the number of points N, from 0 to 65, on scales of powers of ten. Black "
       "dots are Gauss and accent hollow dots Clenshaw-Curtis. (a) For e^x both fall steeply to 10^-16, Gauss by N = "
       "7 and Clenshaw-Curtis by N = 13. (b) For 1/(1 + 16 x^2) the two sets of dots fall together along a straight "
       "line until about N = 45; then Gauss goes on to about 10^-14, and Clenshaw-Curtis bends away to about 10^-12. "
       "(c) For |x|^3 the two sets fall together, slowly, to about 10^-7.")


@figure("c1-qdr-gauss-vs-cc", size=(FULL, 2.1), panels=3, share=False, aspect="auto", alt=ALT)
def compare(a, b, c):
    for ax, err, cap in ((a, ERR[0], r"$e^x$"), (b, ERR[1], r"$1/(1 + 16x^2)$"), (c, ERR[2], r"$\lvert x \rvert^3$")):
        logaxes(ax, 0, 65, -16, 0, xlabel="N", xticks=[0, 32, 64], yticks=[-16, -8, 0], xlog=False,
                xticklabels=["0", "32", "64"], over=1)
        for N in NS:
            ax.point((N, y(err[N][0])), r=1.3)
            ax.point((N, y(err[N][1])), r=1.6, color="accent", hollow=True)
        ax.caption = cap
