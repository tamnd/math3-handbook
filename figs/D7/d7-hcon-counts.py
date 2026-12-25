"""D7, Chapter 12, fig:hcon-counts. The value log2(F)/C(n,2) for n = 2, ..., 7, where F is the number of graphs on n labeled
vertices without a triangle, or the number of bipartite graphs. Checked: both numbers are counted here over all graphs."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

from itertools import combinations  # noqa: E402

import numpy as np  # noqa: E402


def count(n):
    pairs = {e: i for i, e in enumerate(combinations(range(n), 2))}
    g = np.arange(1 << len(pairs), dtype=np.int64)
    free = np.ones(len(g), dtype=bool)
    for a, b, c in combinations(range(n), 3):
        t = 1 << pairs[a, b] | 1 << pairs[a, c] | 1 << pairs[b, c]
        free &= g & t != t
    two = np.zeros(len(g), dtype=bool)
    for side in range(1 << (n - 1)):
        inside = sum(1 << i for (a, b), i in pairs.items() if (side >> a & 1) == (side >> b & 1))
        two |= g & inside == 0
    assert not (two & ~free).any()
    return int(free.sum()), int(two.sum())


NS = range(2, 8)
DATA = {n: count(n) for n in NS}
assert [DATA[n][0] for n in NS] == [2, 7, 41, 388, 5789, 133501]
assert [DATA[n][1] for n in NS] == [2, 7, 41, 376, 5177, 103237]
Y = {n: [math.log2(f) / math.comb(n, 2) for f in DATA[n]] for n in NS}
assert all(Y[n][0] > Y[n + 1][0] > 0.5 and Y[n][1] > Y[n + 1][1] > 0.5 for n in range(2, 7))
assert all((Y[n][0] == Y[n][1]) == (n <= 4) for n in NS)

ALT = ("Points over n from 2 to 7. The filled points begin at the height 1 and go down to about 0.81. The hollow points are the same "
       "up to n = 4 and then a little lower, and the last one is at about 0.79. A dashed line has the height one half.")
assert abs(Y[7][0] - 0.81) < 0.005 and abs(Y[7][1] - 0.79) < 0.005


@figure("d7-hcon-counts", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def draw(c):
    c.axes(1.5, 7.4, 0.4, 1.05, xlabel="n", ylabel=r"\log_2 F / \binom n2", xticks=list(NS), yticks=[0.4, 0.5, 0.6, 0.8, 1],
           origin=(1.5, 0.4), over=0)
    c.polyline([(1.5, 0.5), (7.4, 0.5)], color="muted", width=style.CTRL, dash="dashed")
    for n in NS:
        if n > 4:
            c.point((n, Y[n][1]), color="ink", hollow=True, r=2.2)
        c.point((n, Y[n][0]), color="accent", r=2.4)
