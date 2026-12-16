"""C1, Chapter 6, fig:qdr-gauss-nodes. The Gauss-Legendre nodes for n = 2, ..., 10.

The nodes are found by Newton's method on P_n, as the Go function GaussLegendre. The program checks that they are
symmetric, lie in (-1, 1), and interlace: between two neighbouring nodes for n there is exactly one node for n - 1.
It also checks the nodes for n = 2 (+-1/sqrt 3) and n = 3 (0, +-sqrt(3/5)), and that the end gap 1 - x_1 shrinks
like 1/n^2 (n^2 (1 - x_1) between 1.6 and 2.9).
"""

import math

from _qdr import gauss_legendre
from mhb.figlib import FULL, figure, style

NS = list(range(2, 11))
X = {n: sorted(gauss_legendre(n)[0]) for n in NS}
assert abs(X[2][1] - 1 / math.sqrt(3)) < 1e-15 and abs(X[3][2] - math.sqrt(0.6)) < 1e-15 and X[3][1] == 0
for n in NS:
    assert all(abs(a + b) < 1e-15 for a, b in zip(X[n], X[n][::-1])) and -1 < X[n][0] and X[n][-1] < 1
    assert 1.6 < n * n * (1 - X[n][-1]) < 2.9, n
    if n > 2:
        for a, b in zip(X[n], X[n][1:]):
            assert sum(1 for z in X[n - 1] if a < z < b) == 1

ALT = ("Nine rows of dots on copies of the interval [-1, 1], for n = 2 at the top to n = 10 at the bottom. Row n "
       "has n dots, placed symmetrically, closer together near the ends than in the middle. The row for n = 5 is "
       "in the accent colour.")


@figure("c1-qdr-gauss-nodes", size=(FULL, 2.2), aspect="auto", alt=ALT)
def nodes(c):
    for r, n in enumerate(NS):
        c.segment((-1, -r), (1, -r), color="muted", width=style.CONSTR)
        c.label((-1, -r), f"n = {n}", pos="left", size="scriptsize", math=False, gap=8)
        for x in X[n]:
            c.point((x, -r), r=1.6, color="accent" if n == 5 else "ink")
    for x in (-1, 0, 1):
        c.label((x, -len(NS) + 1), str(x), pos="below", size="scriptsize", gap=5)
