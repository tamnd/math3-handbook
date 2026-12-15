"""D1, Chapter 12, fig:latin-rectangle. A Latin rectangle extended by a perfect matching.

Left: a Latin rectangle with two rows on the symbols 1 to 5, and a third row in the accent colour. Right: the
bipartite graph that joins column j to each symbol that does not yet occur in column j. Each column misses three
symbols and each symbol is missing from three columns, so the graph is 3-regular, and Hall's theorem gives a perfect
matching, in the accent colour, which is the new row. The method: the program builds the graph, checks the degrees,
finds the first perfect matching in the order of the symbols, and checks that the three rows form a Latin rectangle.
"""

import os
import sys
from itertools import permutations

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ROWS = [[1, 2, 3, 4, 5], [3, 1, 4, 5, 2]]
N = 5
MISS = {j: [s for s in range(1, N + 1) if all(r[j] != s for r in ROWS)] for j in range(N)}
assert all(len(m) == 3 for m in MISS.values())
assert all(sum(s in m for m in MISS.values()) == 3 for s in range(1, N + 1))
NEW = next(list(p) for p in permutations(range(1, N + 1)) if all(p[j] in MISS[j] for j in range(N)))
for r in ROWS + [NEW]:
    assert sorted(r) == list(range(1, N + 1))
assert all(len({r[j] for r in ROWS + [NEW]}) == 3 for j in range(N))

POS = {**{("c", j): (0.0, -0.45 * j) for j in range(N)}, **{("s", s): (1.3, -0.45 * (s - 1)) for s in range(1, N + 1)}}
EDGES = [(("c", j), ("s", s)) for j in range(N) for s in MISS[j]]
MATCH = [(("c", j), ("s", NEW[j])) for j in range(N)]
LAB = {**{("c", j): f"c_{j + 1}" for j in range(N)}, **{("s", s): str(s) for s in range(1, N + 1)}}
LPOS = {**{("c", j): "left" for j in range(N)}, **{("s", s): "right" for s in range(1, N + 1)}}

ALT = ("Left: a grid of three rows and five columns of numbers; the first two rows read 1 2 3 4 5 and 3 1 4 5 2, the "
       "third row is coloured. Right: five dots c1 to c5 joined to five dots 1 to 5, three edges at each dot, with "
       "five coloured edges that form a perfect matching and spell the third row.")


@figure("d1-latin-rectangle", size=(WIDE * 0.85, 2.0), panels=2, alt=ALT)
def latin(a, b):
    h = 0.4
    for i in range(4):
        a.segment((0, -i * h), (N * h, -i * h), color="muted", width=0.5)
    for j in range(N + 1):
        a.segment((j * h, 0), (j * h, -3 * h), color="muted", width=0.5)
    for i, r in enumerate(ROWS + [NEW]):
        for j, s in enumerate(r):
            a.label(((j + 0.5) * h, -(i + 0.5) * h), str(s), pos="center", color="accent" if i == 2 else "ink")
    for j in range(N):
        a.label(((j + 0.5) * h, 0), f"c_{j + 1}", pos="above", color="muted", size="footnotesize")
    a.caption = "two rows and a new row"
    graph_plot(b, POS, EDGES, labels=LAB, lpos=LPOS, accent=MATCH)
    b.caption = "columns and their missing symbols"
