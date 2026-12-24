"""D7, Chapter 8, fig:ldim-graham-pollak. Two decompositions of K_5 into four bicliques, one picture for each biclique.

The method: the vertices are on a circle. The program checks that each of the 10 edges is in exactly one biclique of each
row, and that no three bicliques decompose K_5 (a search through all bicliques).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from itertools import combinations  # noqa: E402

from ldimkit import outside, ring  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ROWS = [[({1}, {2, 3, 4, 5}), ({2}, {3, 4, 5}), ({3}, {4, 5}), ({4}, {5})],
        [({1, 2}, {3, 4, 5}), ({1}, {2}), ({3}, {4, 5}), ({4}, {5})]]
EDGES = set(combinations(range(1, 6), 2))


def edges(x, y):
    return [tuple(sorted((i, j))) for i in x for j in y]


for row in ROWS:
    assert sorted(e for b in row for e in edges(*b)) == sorted(EDGES)

INDEX = {e: 1 << i for i, e in enumerate(sorted(EDGES))}
MASKS = set()
for m in range(1, 3 ** 5):
    d = [m // 3 ** i % 3 for i in range(5)]
    x, y = [i + 1 for i in range(5) if d[i] == 1], [i + 1 for i in range(5) if d[i] == 2]
    if x and y:
        MASKS.add(sum(INDEX[e] for e in edges(x, y)))
FULLMASK = (1 << 10) - 1
assert not any(p & q == 0 and (FULLMASK ^ p ^ q) in MASKS for p in MASKS for q in MASKS)

ALT = ("Eight pictures of five points on a circle in two rows. In each picture the edges of one complete bipartite graph are "
       "marked. In the first row these are stars with 4, 3, 2 and 1 edges. In the second row they have 6, 1, 2 and 1 "
       "edges.")


@figure("d7-ldim-graham-pollak", size=(FULL, 2.75), panels=8, cols=4, aspect="equal", alt=ALT)
def graham(*cs):
    at = ring(5)
    for c, (x, y) in zip(cs, [b for row in ROWS for b in row], strict=True):
        for i, j in sorted(EDGES):
            c.segment(at[i], at[j], color="light", width=0.6)
        for i, j in edges(x, y):
            c.segment(at[i], at[j], color="accent", width=1.5)
        for i, p in at.items():
            c.point(p, r=2.0, color="ink" if i in x | y else "muted")
            c.label(outside(p, 1.28), str(i), pos="center", size="footnotesize",
                    color="ink" if i in x | y else "muted")
