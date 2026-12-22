"""N13, Chapter 9, fig:hwt-stopping. Stopping cubes of a weight in the unit square at two heights.

w is |x - p|^(-1.3) |x - q|^(-1.1) on 128 x 128 cells, with p = (0.3, 0.62) and q = (0.71, 0.27). The heights are the mean w_Q and
3 w_Q. The program checks eq:hwt-stopping, that each square of U_1 lies in a square of U_0, and that U_1 fills at most one half of
each square of U_0.
"""

import numpy as np

from mhb.figlib import FULL, figure

M = 128
X = (np.arange(M) + 0.5) / M
R = [np.hypot(X[:, None] - p, X[None, :] - q) for p, q in ((0.3, 0.62), (0.71, 0.27))]
W = R[0] ** -1.3 * R[1] ** -1.1
MEAN = W.mean()


def stopping(i, j, s, height, first=True):
    m = W[i:i + s, j:j + s].mean()
    if m > height and not first:
        assert m <= 4 * height
        return [(i, j, s)]
    if s == 1:
        return []
    h = s // 2
    return [q for a in (0, h) for b in (0, h) for q in stopping(i + a, j + b, h, height, False)]


ONE, TWO = stopping(0, 0, M, MEAN), stopping(0, 0, M, 3 * MEAN)
IN = {q: [r for r in TWO if q[0] <= r[0] < q[0] + q[2] and q[1] <= r[1] < q[1] + q[2]] for q in ONE}
assert sum(len(v) for v in IN.values()) == len(TWO) and TWO
for q, rs in IN.items():
    assert all(r[2] <= q[2] for r in rs) and sum(r[2] ** 2 for r in rs) <= q[2] ** 2 / 2, (q, rs)

ALT = ("Two unit squares. Left: gray stopping squares of several sizes around two centers, one at the upper left and one at the "
       "lower right. Right: the outlines of the same squares, and inside the large ones small dark squares near the two centers.")


def square(i, j, s):
    return [(i / M, j / M), ((i + s) / M, j / M), ((i + s) / M, (j + s) / M), (i / M, (j + s) / M)]


@figure("n13-hwt-stopping", size=(FULL * 0.95, 2.5), panels=2, share=True, alt=ALT)
def heights(left, right):
    for q in ONE:
        left.region(square(*q), color="ink", k=0.82)
        right.region(square(*q), color="ink", k=0.93)
    for q in TWO:
        right.region(square(*q), color="ink", k=0.45)
    for c in (left, right):
        for q in ONE:
            c.polygon(square(*q), color="accent", width=0.7)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
    left.caption = r"$U_0$, height $w_Q$"
    right.caption = r"$U_1$ in $U_0$, height $3 w_Q$"
