"""D1, Chapter 7, fig:gf-ferrers. The Ferrers diagrams of the seven partitions of 5.

The diagram of a partition has one row of cells for each part, the largest part on top. The method: the program
lists the partitions of n as weakly decreasing lists, checks p(n) = 1, 1, 2, 3, 5, 7, 11 for n = 0 to 6 and p(5) = 7,
and checks that each diagram has 5 cells.
"""

from mhb.figlib import WIDE, figure, style, tint


def parts(n, most=None):
    most = n if most is None else most
    if n == 0:
        return [[]]
    return [[k] + q for k in range(min(n, most), 0, -1) for q in parts(n - k, k)]


assert [len(parts(n)) for n in range(7)] == [1, 1, 2, 3, 5, 7, 11]
P = parts(5)
assert len(P) == 7 and all(sum(q) == 5 for q in P)

S, GAP = 0.17, 0.42
ALT = ("Seven diagrams of square cells in a row. Each has rows of cells that get shorter from top to bottom and five "
       "cells in all: one row of 5, then 4 and 1, 3 and 2, 3 and 1 and 1, 2 and 2 and 1, 2 and 1 and 1 and 1, and "
       "five rows of 1. Under each is the partition it shows.")


@figure("d1-ferrers", size=(WIDE, 1.45), alt=ALT)
def ferrers(c):
    x0 = 0.0
    for q in P:
        w = max(q[0] * S, 0.2 * len(q))
        d = x0 + (w - q[0] * S) / 2
        for i, k in enumerate(q):
            for j in range(k):
                x, y = d + j * S, -i * S
                c.polygon([(x, y), (x + S, y), (x + S, y - S), (x, y - S)], color="ink", width=style.CTRL,
                          fill=tint("accent", 0.75))
        c.label((x0 + w / 2, -5 * S - 0.12), " + ".join(map(str, q)), pos="center", size="scriptsize")
        x0 += w + GAP
