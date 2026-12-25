"""N3, Chapter 9, fig:baire-difference-quotients.

The largest difference quotient Q_k(f, x) = max |f(x + h) - f(x)|/h over h = +-i/2^(k + 4), i = 8, ..., 16, plotted
as log2 Q_k against k = 0, ..., 40, for three cases: Weierstrass's function W(x) = sum 2^(-j) cos(3^j pi x) at the
dyadic point x near 1/3 with 46 binary digits; Takagi's function T at the same point; and T at 0. For W the points
lie near a line of slope about 0.36, close to 1 - log 2/log 3 = 0.369 (the dashed line has this slope). For T at 0
the quotients grow like k, so log2 Q_k grows like log2 k. For T near 1/3 they stay bounded, at most 1.8.

The method: the program works with x = J/2^46 exactly. For W it reduces 3^j y mod 2 exactly in integers before
the cosine and sums until the tail 2^(1 - n) is below 1e-16. For T it sums the finitely many nonzero terms with
fractions. The values match the Go program examples/N3/weierstrass: Q_4 = 18.9 and Q_40 = 141631 for W.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

MB = 46
J = round(2 ** MB / 3)


def W(j, m):
    # W at j/2^m, with 3^k j/2^m reduced mod 2 exactly.
    total, mod, r, a = 0.0, 2 ** (m + 1), j % 2 ** (m + 1), 1.0
    for _ in range(56):
        total += a * math.cos(math.pi * r / 2 ** m)
        r, a = r * 3 % mod, a / 2
    return total


def T(j, m):
    x = F(j, 2 ** m)
    out = F(0)
    for k in range(m):
        y = 2 ** k * x
        f = y - (y.numerator // y.denominator)
        out += min(f, 1 - f) / 2 ** k
    return out


def quotient(f, j0, k, exact):
    m = MB
    base = f(j0, m)
    best = 0.0
    for i in range(8, 17):
        hj = i * 2 ** (m - k - 4)
        for sgn in (1, -1):
            d = f(j0 + sgn * hj, m) - base
            q = abs(d) * 2 ** (k + 4) / i
            best = max(best, float(q))
    return best


KS = list(range(41))
QW = [quotient(W, J, k, False) for k in KS]
QT0 = [quotient(T, 0, k, True) for k in KS]
QT3 = [quotient(T, J, k, True) for k in KS]
assert abs(QW[4] - 18.9) < 0.05 and abs(QW[40] - 141631) < 1
assert all(k + 1 <= q <= k + 3 for k, q in zip(KS, QT0))
assert all(q <= 1.8 for q in QT3)
SLOPE = 1 - math.log(2) / math.log(3)
n = len(KS) - 4
mx, my = sum(KS[4:]) / n, sum(math.log2(q) for q in QW[4:]) / n
fit = sum((k - mx) * (math.log2(q) - my) for k, q in zip(KS[4:], QW[4:])) / sum((k - mx) ** 2 for k in KS[4:])
assert 0.34 < fit < 0.39
ALT = ("Axes with k from 0 to 40 and log2 of the largest difference quotient from 0 to 18. The top row of dots, for "
       "Weierstrass's function, climbs from about 1.5 to about 17, close to a dashed line of slope 0.369. A middle "
       "row, for Takagi's function at 0, rises slowly from 0 to about 5.4 like a logarithm. The bottom row, for "
       "Takagi's function near 1/3, stays flat below 1.")


@figure("n3-baire-difference-quotients", size=(FULL * 0.75, 2.4), aspect="auto", alt=ALT)
def quotients(c):
    c.axes(0, 41, 0, 18.5, xlabel="k", ylabel="\\log_2 Q_k", xticks=[10, 20, 30, 40], yticks=[5, 10, 15],
           over=1.2)
    c.segment((0, my - SLOPE * mx), (41, my + SLOPE * (41 - mx)), color="muted", width=0.5, dash="dashed")
    for qs, col in ((QW, "series1"), (QT0, "series2"), (QT3, "series3")):
        for k, q in zip(KS, qs):
            c.point((k, math.log2(q)), color=col, r=1.1)
    c.label((30, math.log2(QW[30])), "W \\text{ near } 1/3", pos="above left", size="footnotesize",
            color="series1")
    c.label((40, math.log2(QT0[40])), "T \\text{ at } 0", pos="above", size="footnotesize", color="series2")
    c.label((40, math.log2(QT3[40])), "T \\text{ near } 1/3", pos="above", size="footnotesize", color="series3")
