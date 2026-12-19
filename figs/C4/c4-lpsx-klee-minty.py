"""C4, Chapter 5, fig:lpsx-klee-minty. Dantzig's rule visits every vertex of the Klee-Minty cube.

The Klee-Minty problem of size n (in the form of Chvatal) is: maximize sum_j 10^(n-j) x_j subject to
2 sum_{j<i} 10^(i-j) x_j + x_i <= 100^(i-1) for i = 1..n, and x >= 0. The program solves it by the tableau simplex
method of _c4lp from the slack basis at the origin. For n = 3 it checks that Dantzig's rule visits all 8 vertices,
in the order drawn, with the values 0, 100, 900, 1000, 9000, 9100, 9900, 10000. Panel (a) draws the region in the
scaled coordinates y1 = x1, y2 = x2/100, y3 = x3/10^4, where it is a slightly squeezed cube:
0 <= y1 <= 1, 0 <= y2 <= 1 - y1/5, 0 <= y3 <= 1 - y1/50 - y2/5. For n = 3..10 the program counts the pivots: Dantzig's
rule takes 2^n - 1 of them, and Bland's rule takes 5, 9, 15, 25, 41, 67, 109, 177. Both reach the optimal value
100^(n-1). Panel (b) plots the two counts on a logarithmic scale."""

import math
from itertools import product

from _c4lp import Tableau, klee_minty
from mhb.figlib import FULL, figure

A, B, C = klee_minty(3)
T, PATH = Tableau(A, B, C, range(3, 6)), []
assert T.solve("dantzig", path=PATH) == "optimal" and T.pivots == 7
X = [tuple(p[1][:3]) for p in PATH]
assert X == [(0, 0, 0), (1, 0, 0), (1, 80, 0), (0, 100, 0), (0, 100, 8000), (1, 80, 8200), (1, 0, 9800),
             (0, 0, 10000)]
assert [-p[2] for p in PATH] == [0, 100, 900, 1000, 9000, 9100, 9900, 10000]
assert len(set(X)) == 8

NS = list(range(3, 11))
DANTZIG, BLAND = [], []
for n in NS:
    A, B, C = klee_minty(n)
    for rule, out in (("dantzig", DANTZIG), ("bland", BLAND)):
        t = Tableau(A, B, C, range(n, 2 * n))
        assert t.solve(rule) == "optimal" and t.value() == -(100 ** (n - 1))
        out.append(t.pivots)
assert DANTZIG == [2 ** n - 1 for n in NS]
assert BLAND == [5, 9, 15, 25, 41, 67, 109, 177]


def scaled(x):
    return (float(x[0]), float(x[1]) / 100, float(x[2]) / 10 ** 4)


def corner(a, b, c):
    y1 = a
    y2 = b * (1 - y1 / 5)
    return (y1, y2, c * (1 - y1 / 50 - y2 / 5))


BITS = list(product((0, 1), repeat=3))
EDGES = [(u, v) for u in BITS for v in BITS if u < v and sum(p != q for p, q in zip(u, v)) == 1]
for x in X:
    assert any(max(abs(p - q) for p, q in zip(scaled(x), corner(*bits))) < 1e-12 for bits in BITS)

ALT = ("Two panels. (a) A slightly squeezed cube in space drawn with grey edges; accent arrows run along seven of "
       "its edges from the origin and visit all eight vertices before they stop at the top vertex above the origin. "
       "(b) Pivot counts for n from 3 to 10 on a logarithmic scale: the accent dots of Dantzig's rule rise in a "
       "straight line from 7 to 1023, and the black dots of Bland's rule rise more slowly from 5 to 177.")


@figure("c4-lpsx-klee-minty", size=(FULL, 2.4), panels=2, share=False, view=(-50, 20), alt=ALT)
def klee(a, b):
    for u, v in EDGES:
        a.segment3(corner(*u), corner(*v), color="muted", width=0.5)
    for p, q in zip(X, X[1:]):
        a.arrow3(scaled(p), scaled(q), color="accent", width=1.1)
    a.point(scaled(X[0]))
    a.text(scaled(X[0]), "start", pos="below", size="footnotesize")
    a.point(scaled(X[-1]), color="accent")
    a.text(scaled(X[-1]), "end", pos="above", size="footnotesize", color="accent")
    a.caption = r"$n = 3$: 7 pivots, 8 vertices"
    k = 2.0
    b.axes(2.5, 10.5, 0, 3.2 * k, xlabel="n", ylabel="", xticks=NS, yticks=[k, 2 * k, 3 * k],
           yticklabels=["10", "100", "1000"], over=0.3, origin=(2.5, 0))
    for n, d, bl in zip(NS, DANTZIG, BLAND):
        b.point((n, k * math.log10(d)), color="accent")
        b.point((n, k * math.log10(bl)))
    b.label((10, k * math.log10(DANTZIG[-1])), r"2^n - 1", pos="left", size="footnotesize", color="accent", gap=5)
    b.text((10, k * math.log10(BLAND[-1])), "Bland", pos="below", size="footnotesize", gap=5)
    b.text((8, k * math.log10(DANTZIG[5])), "Dantzig", pos="above left", size="footnotesize", color="accent")
    b.caption = "pivots, logarithmic scale"
