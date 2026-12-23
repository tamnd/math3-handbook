"""D7, Chapter 2, fig:esst-supersaturation. The rich sets of four vertices in a graph on 8 vertices.

The graph is K_{4,4} with the parts 0, 1, 2, 3 and 4, 5, 6, 7 and the edges 01, 12 and 45, so it has 19 edges. The
method: the program counts the edges in each of the 70 sets of 4 vertices and draws one dot for each set, in the column
of its number of edges. It checks the mean 57/14 and that each set with 5 or 6 edges contains a triangle.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations

from mhb.figlib import FULL, figure

EDGES = [(a, b) for a in range(4) for b in range(4, 8)] + [(0, 1), (1, 2), (4, 5)]
E = set(EDGES)
SETS = list(combinations(range(8), 4))


def edges(s):
    return sum(p in E for p in combinations(s, 2))


COUNT = Counter(edges(s) for s in SETS)
assert len(EDGES) == 19 and len(SETS) == 70
assert F(sum(k * v for k, v in COUNT.items()), 70) == F(6 * 19, 28) == F(57, 14)
assert COUNT == {1: 1, 2: 1, 3: 12, 4: 36, 5: 18, 6: 2}
for s in SETS:
    if edges(s) >= 5:
        assert any(all(p in E for p in combinations(t, 2)) for t in combinations(s, 3))

ALT = ("Left, a graph with 8 vertices in two rows of four. All pairs between the rows are joined, two more edges "
       "are in the top row and one in the bottom row. Right, 70 dots in columns by the number of edges of a set of "
       "four vertices. The columns for 5 and 6 edges are marked.")

POS = {i: (i, 1.9) for i in range(4)} | {i: (i - 4, 0) for i in range(4, 8)}


@figure("d7-esst-supersaturation", size=(FULL, 2.5), panels=2, aspect="auto", alt=ALT)
def rich(a, b):
    for u, v in EDGES[:16]:
        a.segment(POS[u], POS[v], color="muted", width=0.6)
    for u, v in EDGES[16:]:
        a.segment(POS[u], POS[v], color="ink", width=1.3)
    for i, p in POS.items():
        a.point(p, str(i + 1), pos="above" if i < 4 else "below", r=2.2)
    a.caption = "8 vertices, 19 edges"
    b.segment((0.4, 0), (6.6, 0), color="ink", width=0.8)
    for k in range(1, 7):
        v = COUNT[k]
        for i in range(v):
            row, width = i // 4, min(4, v - i // 4 * 4)
            b.point((k + (i % 4 - (width - 1) / 2) * 0.17, 0.6 + row), color="accent" if k >= 5 else "muted", r=1.5)
        b.label((k, 0.6 + (v - 1) // 4), str(v), pos="above", size="footnotesize", gap=4.0)
        b.label((k, 0), str(k), pos="below", size="footnotesize")
    b.text((3.5, -0.9), "number of edges", pos="below", size="footnotesize")
    b.caption = "the 70 sets of 4 vertices"
