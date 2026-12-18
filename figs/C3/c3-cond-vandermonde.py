"""C3, Chapter 1, fig:cond-vandermonde. The condition number of the Vandermonde matrix V_ij = x_i^j for three sets
of n points.

For n = 2 to 20 the program computes kappa_inf(V) for n equally spaced points in [0, 1] and in [-1, 1] exactly with
Fractions, and for the n Chebyshev zeros cos((2i + 1) pi / (2n)) in double precision with the Python copy of
mat.Inverse (there kappa stays below 10^8, so the computed value has at least six correct digits). It checks that
the three curves grow in the order Chebyshev < equal in [-1, 1] < equal in [0, 1] for n >= 5, and that the points
in [0, 1] pass 1/u at n = 20. Between n = 10 and n = 20 the three grow by the factors 8.0, 3.1 and 2.5 a step on
average."""

import math
from fractions import Fraction

from _c3 import U, kappa_inf, kappa_inf_exact, logaxes
from mhb.figlib import WIDE, figure

NS = list(range(2, 21))


def vander(x):
    return [[xi ** j for j in range(len(x))] for xi in x]


UNIT = [float(kappa_inf_exact(vander([Fraction(i, n - 1) for i in range(n)]))) for n in NS]
SYM = [float(kappa_inf_exact(vander([Fraction(2 * i, n - 1) - 1 for i in range(n)]))) for n in NS]
CHEB = [kappa_inf(vander([math.cos((2 * i + 1) * math.pi / (2 * n)) for i in range(n)])) for n in NS]
assert max(CHEB) < 1e8
for n, a, b, c in zip(NS, CHEB, SYM, UNIT):
    if n >= 5:
        assert a < b < c, (n, a, b, c)
FIRST = next(n for n, v in zip(NS, UNIT) if v > 1 / U)
assert FIRST == 20, FIRST
RATE = [(v[NS.index(20)] / v[NS.index(10)]) ** 0.1 for v in (UNIT, SYM, CHEB)]
assert 7.9 < RATE[0] < 8.1 and 3.0 < RATE[1] < 3.2 and 2.4 < RATE[2] < 2.6, RATE
assert abs(UNIT[NS.index(10)] / 4.818e7 - 1) < 1e-3 and abs(CHEB[NS.index(10)] / 6702 - 1) < 1e-3

ALT = ("A plot of the condition number against n from 2 to 20, on a scale of powers of ten, for three sets of "
       "points. Equally spaced points in [0, 1] (series 1) grow fastest and pass 1/u at n = 20. Equally spaced "
       "points in [-1, 1] (series 2) grow more slowly, and Chebyshev zeros (series 3) grow slowest.")


@figure("c3-cond-vandermonde", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def vandermonde(c):
    logaxes(c, 0, 21, 0, 18, xlabel="n", xticks=[5, 10, 15, 20], xlog=False, yticks=[0, 5, 10, 15])
    c.curve([(0, -math.log10(U)), (21, -math.log10(U))], color="ink", width=0.5, dash="dashed")
    c.label((0.3, -math.log10(U)), "1/u", pos="above right", size="footnotesize")
    for k, (vals, name, at, pos) in enumerate([(UNIT, "points in [0, 1]", 8, "above left"),
                                               (SYM, "points in [-1, 1]", 17, "above left"),
                                               (CHEB, "Chebyshev zeros", 16, "below right")]):
        col = f"series{k + 1}"
        pts = [(n, math.log10(v)) for n, v in zip(NS, vals)]
        c.curve(pts, color=col, width=0.9)
        for p in pts:
            c.point(p, r=1.1, color=col)
        c.label(pts[at - 2], name, pos=pos, math=False, size="footnotesize", color=col, gap=4)
