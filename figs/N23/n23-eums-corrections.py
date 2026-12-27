"""N23, Chapter 2, fig:eums-corrections. The error of the corrected sums for the reciprocal squares.

With N terms and m corrections the approximation is sum_{k<=N} 1/k^2 + 1/N - 1/(2N^2) + sum_{1<=j<=m} B_{2j}/N^(2j+1).
The program finds the Bernoulli numbers and the sums as fractions and compares them with pi^2/6, where pi is given with
50 digits. It checks that the least error for N = 3 is at m = 9 with the size 2.3e-8, and the errors for N = 10 that
are in the text of the chapter.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

PI = Fraction("3.14159265358979323846264338327950288419716939937510")
M = 16


def bernoulli(n):
    b = [Fraction(1)]
    for m in range(1, n + 1):
        b.append(-sum(math.comb(m + 1, k) * b[k] for k in range(m)) / (m + 1))
    return b


B = bernoulli(2 * M)


def error(n, m):
    s = sum(Fraction(1, k * k) for k in range(1, n + 1)) + Fraction(1, n) - Fraction(1, 2 * n * n)
    s += sum(B[2 * j] / n ** (2 * j + 1) for j in range(1, m + 1))
    return float(abs(PI * PI / 6 - s))


E3 = [error(3, m) for m in range(M + 1)]
E10 = [error(10, m) for m in range(M + 1)]
assert min(range(M + 1), key=lambda m: E3[m]) == 9 and abs(E3[9] / 2.32e-8 - 1) < 0.01
assert abs(E10[0] / 1.6634e-4 - 1) < 1e-3 and abs(E10[1] / 3.3098e-7 - 1) < 1e-3
assert abs(E10[M] / 3.28e-24 - 1) < 0.01

ALT = ("The logarithm of the error against the number m of corrections, for m from 0 to 16. The dots for N = 10 fall "
       "all the way from about -4 to about -23, more slowly at the end. The circles for N = 3 start near -2, fall to "
       "their lowest place near -7.6 at m = 9, and rise again to about -5.7 at m = 16.")


@figure("n23-eums-corrections", size=(FULL * 0.8, 2.5), aspect="auto", alt=ALT)
def corrections(c):
    c.axes(-0.6, 17, -25, 0.8, xlabel="m", ylabel=r"\log_{10}", xticks=[0, 2, 4, 6, 8, 10, 12, 14, 16],
           yticks=[-24, -20, -16, -12, -8, -4, 0], over=0.6, zero="", origin=(-0.6, -25))
    for e, col, hollow, name in ((E3, "series1", True, "N = 3"), (E10, "series2", False, "N = 10")):
        pts = [(m, math.log10(x)) for m, x in enumerate(e)]
        c.polyline(pts, color=col, width=0.6)
        c.points(pts, color=col, hollow=hollow, r=1.7)
        c.label(pts[13], name, pos="above" if hollow else "above right", size="scriptsize", color=col, gap=5)
