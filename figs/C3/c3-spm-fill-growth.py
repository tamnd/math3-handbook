"""C3, Chapter 8, fig:spm-fill-growth. The nonzeros of the Cholesky factor of the 5-point matrix of the k by k grid
in the natural order and in the nested dissection order, for k = 2^p - 1, p = 2, ..., 8.

The program counts the column counts of L from the elimination tree for both orders. The natural order gives
exactly k^3 + k - 1 nonzeros. Nested dissection stays below the bound 8 (k + 1)^2 log2(k + 1) of the theorem for
every k, and the ratio of the two counts grows from 1.1 at k = 3 to 7.2 at k = 255."""

import math

from _spm import col_counts, grid_graph, logaxes, nested_dissection, permute
from mhb.figlib import WIDE, figure

PS = range(2, 9)
KS = [2**p - 1 for p in PS]
BAND, ND = [], []
for k in KS:
    g = grid_graph(k)
    BAND.append(sum(col_counts(g)))
    ND.append(sum(col_counts(permute(g, nested_dissection(k)[0]))))
assert all(b == k**3 + k - 1 for b, k in zip(BAND, KS))
BOUND = [8 * (k + 1) ** 2 * math.log2(k + 1) for k in KS]
assert all(n < b for n, b in zip(ND, BOUND))
assert round(BAND[0] / ND[0], 1) == 1.1 and round(BAND[-1] / ND[-1], 1) == 7.2

ALT = ("A plot on log scales of the number of nonzeros of L against k, from k = 3 to 255. The points of the "
       "natural order lie on a straight line of slope 3, ending at about 1.7 times 10 to the 7. The points of "
       "nested dissection lie below, on a line that bends slightly, ending at about 2.3 times 10 to the 6, under "
       "the dashed curve of the bound 8 (k + 1)^2 log2 (k + 1).")


def L(x):
    return math.log10(x)


@figure("c3-spm-fill-growth", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def fill_growth(c):
    logaxes(c, 0, 2.6, 1, 8, xlabel="k", ylabel=r"\operatorname{nnz}(L)", xticks=[0, 1, 2], yticks=[2, 4, 6, 8])
    xs = [L(k) for k in KS]
    c.polyline([(L(k), L(b)) for k, b in zip(KS, BOUND)], color="muted", dash="dashed", width=0.6)
    for ys, col in ((BAND, "series1"), (ND, "series2")):
        c.polyline([(x, L(y)) for x, y in zip(xs, ys)], color=col, width=0.8)
        for x, y in zip(xs, ys):
            c.point((x, L(y)), r=1.6, color=col)
    c.label((xs[-1], L(BAND[-1])), r"k^3 + k - 1", pos="left", size="footnotesize", color="series1", gap=5)
    c.label((xs[4], L(ND[4])), r"\text{nested dissection}", pos="below right", size="footnotesize",
            color="series2", gap=4)
    c.label((xs[3], L(BOUND[3])), r"8(k + 1)^2 \log_2 (k + 1)", pos="above left", size="footnotesize",
            color="muted", gap=3)
