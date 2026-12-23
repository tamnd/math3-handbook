"""D7, Chapter 3, fig:zara-chord. Paths of the lengths 1 to 5 between two parts of a cycle with a chord.

The method: the cycle has the vertices 0 to 5 and the chord 02. The part A is 0, 2, 4. Each panel has one path, and the
program checks that it is a path of the graph with the right length and with one end in A and the other end in B. It also
checks that without the chord no path of length 2 or 4 joins A to B.
"""

import math
from itertools import permutations

from mhb.figlib import FULL, figure

CYCLE = [(i, (i + 1) % 6) for i in range(6)]
CHORD = (0, 2)
A = {0, 2, 4}
PATHS = [[0, 1], [1, 0, 2], [0, 1, 2, 3], [5, 0, 2, 3, 4], [0, 1, 2, 3, 4, 5]]
E = {frozenset(e) for e in CYCLE + [CHORD]}
for k, p in enumerate(PATHS, 1):
    assert len(p) == k + 1 == len(set(p)) and (p[0] in A) != (p[-1] in A)
    assert all(frozenset(e) in E for e in zip(p, p[1:]))
RIM = {frozenset(e) for e in CYCLE}
for k in (2, 4):
    assert not any((p[0] in A) != (p[-1] in A) and all(frozenset(e) in RIM for e in zip(p, p[1:]))
                   for p in permutations(range(6), k + 1))

ALT = ("Five copies of a hexagon with one chord between two vertices at distance two. The vertices are filled and hollow in "
       "turn. The copies have a marked path of length 1, 2, 3, 4 and 5 from a filled to a hollow vertex. The paths of "
       "length 2 and 4 use the chord.")
POS = {i: (math.cos(math.radians(120 - 60 * i)), math.sin(math.radians(120 - 60 * i))) for i in range(6)}


@figure("d7-zara-chord", size=(FULL, 1.25), panels=5, cols=5, aspect="equal", alt=ALT)
def chord(*panels):
    for k, (c, p) in enumerate(zip(panels, PATHS), 1):
        for u, v in CYCLE + [CHORD]:
            c.segment(POS[u], POS[v], color="muted", width=0.7)
        for u, v in zip(p, p[1:]):
            c.segment(POS[u], POS[v], color="accent", width=2.2)
        for i, q in POS.items():
            c.point(q, r=2.6, hollow=i not in A)
        c.caption = f"length {k}"
