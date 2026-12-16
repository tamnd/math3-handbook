"""D3, Chapter 11, fig:srg-windmill. The windmill graph with 4 blades, and the same graph without its centre.

The method: the program builds the windmill with centre w = 0 and blades {0, 2i - 1, 2i}, checks that every two
vertices have exactly one common neighbour, that the marked vertices x and y of different blades have only w, and
that deleting w leaves a perfect matching on the other 8 vertices.
"""

import math
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

M = 4
EDGES = [e for i in range(1, M + 1) for e in [(0, 2 * i - 1), (0, 2 * i), (2 * i - 1, 2 * i)]]
ADJ = adjacency(2 * M + 1, EDGES)
assert all(len(set(ADJ[u]) & set(ADJ[v])) == 1 for u, v in combinations(range(2 * M + 1), 2))
X, Y = 1, 5
assert set(ADJ[X]) & set(ADJ[Y]) == {0}
REST = [e for e in EDGES if 0 not in e]
assert sorted(v for e in REST for v in e) == list(range(1, 2 * M + 1))

ALT = ("Left: a centre vertex w with four triangles around it, like the blades of a windmill. A vertex x of one blade "
       "and a vertex y of another are marked, and the two edges from them to w are colored. Right: the same eight "
       "outer vertices without w and its edges; only four separate edges remain.")


def place(v):
    if v == 0:
        return (0.0, 0.0)
    i, s = (v + 1) // 2 - 1, (v + 1) % 2
    ang = math.radians(45.0 + 90.0 * i + (-16.0 if s == 0 else 16.0))
    return (math.cos(ang), math.sin(ang))


@figure("d3-srg-windmill", size=(4.2, 2.1), panels=2, alt=ALT)
def windmill(a, b):
    path = {(0, X), (0, Y)}
    for u, v in EDGES:
        on = (u, v) in path
        edge(a, place(u), place(v), color="series1" if on else "ink",
             width=style.CURVE * 1.5 if on else style.VECTOR)
    names = {0: ("w", "below"), X: ("x", "right"), Y: ("y", "left")}
    for v in range(2 * M + 1):
        if v in names:
            a.point(place(v), names[v][0], pos=names[v][1], color="series1", lcolor="ink", r=2.6)
        else:
            a.point(place(v), r=2.2)
    for u, v in REST:
        edge(b, place(u), place(v), width=style.VECTOR)
    for v in range(1, 2 * M + 1):
        b.point(place(v), r=2.2)
    b.point((0.0, 0.0), hollow=True, r=2.2, color="muted")
