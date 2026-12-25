"""D7, Chapter 12, fig:hcon-opening. The 14 graphs on five vertices without a triangle, up to the names of the vertices, in three
rows. Checked: there are 14 of them; each lies in K_{1,4}, K_{2,3} or C_5; the rows have 5, 8 and 1 graphs; each drawing uses
only edges of the thick graph of its row; no two drawings are the same graph."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import combinations, permutations  # noqa: E402

PAIRS = list(combinations(range(5), 2))


def name(edges):
    """The same value for two graphs that differ only in the names of the vertices."""
    return min(tuple(sorted(tuple(sorted((s[a], s[b]))) for a, b in edges)) for s in permutations(range(5)))


def triangle_free(edges):
    e = set(edges)
    return not any({(a, b), (a, c), (b, c)} <= e for a, b, c in combinations(range(5), 3))


FREE = {name(s) for k in range(11) for s in combinations(PAIRS, k) if triangle_free(s)}
assert len(FREE) == 14
THICK = [
    ([(0, 1), (0, 2), (0, 3), (0, 4)], [(0, 0), (-0.5, 0.5), (0.5, 0.5), (0.5, -0.5), (-0.5, -0.5)]),
    ([(a, b) for a in (0, 1) for b in (2, 3, 4)], [(-0.3, 0.5), (0.3, 0.5), (-0.5, -0.5), (0, -0.5), (0.5, -0.5)]),
    ([(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)],
     [(0.55 * math.sin(2 * math.pi * k / 5), 0.55 * math.cos(2 * math.pi * k / 5)) for k in range(5)]),
]
ROWS, seen = [], {name(h) for h, _ in THICK}
for h, _ in THICK:
    row = []
    for k in range(len(h) - 1, -1, -1):
        for s in combinations(h, k):
            if name(s) not in seen:
                seen.add(name(s))
                row.append(s)
    ROWS.append(row)
assert seen == FREE and [len(r) for r in ROWS] == [4, 7, 0]

ALT = ("Three rows of small graphs with five points each. The first graph of each row has thick lines: a star with four edges, a "
       "graph with two points above and three below and all six lines between them, and a cycle with five edges. The first row "
       "has four more graphs, with 3, 2, 1 and 0 edges of the star. The second row has seven more graphs, with 5, 4, 4, 4, 3, "
       "3 and 2 edges. The third row has no other graph.")
assert [len(s) for s in ROWS[0]] == [3, 2, 1, 0]
assert [len(s) for s in ROWS[1]] == [5, 4, 4, 4, 3, 3, 2]


@figure("d7-hcon-opening", size=(FULL, 2.5), aspect="equal", alt=ALT)
def draw(c):
    for i, ((h, at), row) in enumerate(zip(THICK, ROWS)):
        for j, s in enumerate([h] + row):
            x, y = 1.6 * j + (0.25 if j else 0), -1.75 * i
            p = [(x + a, y + b) for a, b in at]
            for a, b in h:
                if (a, b) not in s:
                    c.polyline([p[a], p[b]], color="light", width=style.CTRL)
            for a, b in s:
                c.polyline([p[a], p[b]], color="ink" if j else "accent", width=style.VECTOR if j else 2.0)
            for q in p:
                c.point(q, color="ink" if j else "accent", r=1.7)
