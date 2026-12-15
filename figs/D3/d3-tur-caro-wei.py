"""D3, Chapter 8, fig:tur-caro-wei. A random order of the vertices and the vertices that come before all neighbours.

Each vertex carries its place in the order. The vertices that come before all their neighbours are filled in series
1; they form an independent set. The method: the program finds this set, checks that it is independent, and computes
the Caro-Wei bound, the sum of 1/(deg + 1), here 5/4 + 1/5 + 1/3 + 1/2 = 137/60,
which is less than 3.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from turkit import caro_wei, dot, edge, nbrs  # noqa: E402

from mhb.figlib import figure  # noqa: E402

POS = {0: (0.0, 0.0), 1: (0.8, 0.45), 2: (0.8, -0.45), 3: (1.6, 0.0), 4: (2.4, 0.45), 5: (2.4, -0.45), 6: (3.2, 0.0),
       7: (-0.8, 0.0)}
EDGES = [(7, 0), (0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (3, 4), (3, 5), (4, 6), (5, 6), (4, 5)]
ORDER = [1, 6, 7, 3, 0, 5, 2, 4]   # the vertex in place 1, 2, ...
S = caro_wei(ORDER, EDGES)
NB = nbrs(EDGES)
assert sorted(S) == [1, 6, 7]
assert all(b not in NB[a] for a in S for b in S)
BOUND = sum(Fraction(1, len(NB[v]) + 1) for v in POS)
assert BOUND == Fraction(137, 60) and len(S) == 3
PLACE = {v: i + 1 for i, v in enumerate(ORDER)}

ALT = ("A graph with eight dots in a row of small triangles and a pendant dot at the left. Each dot carries a number "
       "from 1 to 8, its place in a random order. Three dots, numbered 1, 2 and 3, are filled in color: each of "
       "them has a smaller number than all its neighbours.")


@figure("d3-tur-caro-wei", size=(3.6, 1.2), alt=ALT)
def carowei(c):
    for u, v in EDGES:
        edge(c, POS[u], POS[v])
    for v, p in POS.items():
        lp = "above" if p[1] > 0 else "below" if p[1] < 0 else "above left" if v in (0, 3) else "above"
        dot(c, p, 1 if v in S else None, str(PLACE[v]), pos=lp, hollow=v not in S)
