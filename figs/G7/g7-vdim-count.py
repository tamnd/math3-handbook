"""G7, Chapter 4, fig:vdim-count. Numbers of points over F_q on logarithmic scales, for four varieties.

V(xy, yz, zx) has 3q - 2 points, the cone xz = y^2 has q^2, and the m x n matrices of rank at most 1 are
1 + (q^m - 1)(q^n - 1)/(q - 1). The program counts all of them for q = 2, 3 and the smaller ones for q = 5, 7.
"""

import itertools
import math

from mhb.figlib import WIDE, figure, style


def matrices(q, m, n):
    return 1 + (q**m - 1) * (q**n - 1) // (q - 1)


def brute(q, n, test):
    return sum(1 for p in itertools.product(range(q), repeat=n) if test(p, q))


axes3 = lambda p, q: p[0] * p[1] % q == p[1] * p[2] % q == p[2] * p[0] % q == 0
cone = lambda p, q: (p[0] * p[2] - p[1]**2) % q == 0
two = lambda p, q: (p[0] * p[3] - p[1] * p[2]) % q == 0
three = lambda p, q: all((p[i] * p[j + 3] - p[j] * p[i + 3]) % q == 0 for i, j in ((0, 1), (0, 2), (1, 2)))
ROWS = [(1, lambda q: 3 * q - 2, axes3, 3), (2, lambda q: q * q, cone, 3), (3, lambda q: matrices(q, 2, 2), two, 4),
        (4, lambda q: matrices(q, 2, 3), three, 6)]
for d, f, test, n in ROWS:
    for q in (2, 3, 5, 7):
        if q**n <= 20000:
            assert brute(q, n, test) == f(q)
assert [matrices(q, 2, 3) for q in (2, 3, 5)] == [q**4 + q**3 - q for q in (2, 3, 5)] == [22, 105, 745]

QS = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
ALT = ("Four rows of dots that rise to the right, with thin straight lines of slopes 1, 2, 3 and 4. For large q the dots "
       "follow the lines.")


@figure("g7-vdim-count", size=(WIDE * 0.72, 2.7), alt=ALT, aspect="auto")
def count(c):
    lg = math.log10
    x0, x1 = lg(2) - 0.08, lg(29) + 0.06
    c.view(x0 - 0.16, x1 + 0.3, -0.6, 6.7)
    c.axes(x0, x1, 0, 6.3, xlabel="q", ylabel="N", xticks=[lg(q) for q in (2, 5, 11, 29)], xticklabels=["2", "5", "11", "29"],
           yticks=[0, 2, 4, 6], yticklabels=["1", "10^2", "10^4", "10^6"], origin=(x0, 0), over=0.05, zero="")
    for d, f, _, _ in ROWS:
        top = lg(f(QS[-1]))
        c.segment((x0 + 0.08, top - d * (lg(29) - lg(2))), (lg(29), top), color="muted", width=style.CONSTR)
        for q in QS:
            c.point((lg(q), lg(f(q))), color="accent", r=1.6)
        c.label((lg(29), top), rf"\dim = {d}", pos="right", size="footnotesize", gap=5)
