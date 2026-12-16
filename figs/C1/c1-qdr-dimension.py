"""C1, Chapter 6, fig:qdr-dimension. The number of nodes of a product rule against the dimension.

A product of one-dimensional rules with m nodes each has m^d nodes in dimension d. For f(x) = e^(x_1 + ... + x_d)
on the unit cube the product Gauss rule has the error d times the one-dimensional relative error, so m = 5 gives
a relative error near 1e-10 and m = 3 near 1e-6 for all d <= 10. The program checks these errors with the exact
value (e - 1)^d for d = 1, 2, 3 by forming the product rules, and plots m^d for m = 3, 5, 10 and d = 1, ..., 10,
with a line at 10^9.
"""

import itertools
import math

from _c1 import logaxes
from _qdr import gauss_legendre
from mhb.figlib import FULL, figure, style


def product_gauss(m, d):
    x, w = gauss_legendre(m)
    x = [(1 + t) / 2 for t in x]
    w = [v / 2 for v in w]
    s = 0.0
    for idx in itertools.product(range(m), repeat=d):
        s += math.prod(w[i] for i in idx) * math.exp(sum(x[i] for i in idx))
    return s


for d in (1, 2, 3):
    ex = (math.e - 1) ** d
    assert abs(product_gauss(5, d) / ex - 1) < 1e-10 * d
    assert abs(product_gauss(3, d) / ex - 1) < 1e-6 * d
DS = list(range(1, 11))
MS = (3, 5, 10)

ALT = ("A plot of the number of nodes against the dimension d from 1 to 10, the number on a scale of powers of "
       "ten. Three straight lines of dots rise from 3, 5 and 10 at d = 1 to 3^10, 5^10 and 10^10 at d = 10. A "
       "dashed horizontal line at 10^9 marks a billion values; the line for m = 10 crosses it at d = 9.")


@figure("c1-qdr-dimension", size=(FULL, 2.1), aspect="auto", alt=ALT)
def dimension(c):
    logaxes(c, 0, 10, 0, 10, xlabel="d", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 3, 6, 9], xlog=False,
            xticklabels=["0", "2", "4", "6", "8", "10"], over=0.3)
    c.segment((0, 9), (10, 9), color="muted", width=style.CONSTR, dash="dashed")
    for m in MS:
        col = "accent" if m == 5 else "ink"
        pts = [(d, d * math.log10(m)) for d in DS]
        c.polyline(pts, color=col, width=style.VECTOR)
        for p in pts:
            c.point(p, r=1.3, color=col)
        c.label(pts[-1], f"m = {m}", pos="right", size="scriptsize", math=False, color=col, gap=3)
