"""D1, Chapter 9, fig:complement. A graph G on five vertices and its complement.

The five vertices sit on a circle in both panels. G has the 5-cycle 1-2-3-4-5 and the chord 1-3. The complement has
the other four pairs. The method: the program forms the complement as all pairs minus the edges of G and checks that
the two edge counts add up to C(5, 2) = 10 and that each vertex has degrees adding up to 4 in the two graphs.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot, key, ring  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

V = [1, 2, 3, 4, 5]
POS = dict(zip(V, ring(5)))
G = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1), (1, 3)]
GBAR = [e for e in combinations(V, 2) if key(e) not in {key(f) for f in G}]
assert len(G) + len(GBAR) == 10
assert sorted(GBAR) == [(1, 4), (2, 4), (2, 5), (3, 5)]
assert all(sum(v in e for e in G) + sum(v in e for e in GBAR) == 4 for v in V)
LAB = {v: str(v) for v in V}

ALT = ("Two panels with five dots 1 to 5 on a circle. Left, G: the ring 1-2-3-4-5-1 and the chord 1-3. Right, the "
       "complement: the edges 1-4, 2-4, 2-5 and 3-5 in colour, with the edges of G faint.")


@figure("d1-complement", size=(WIDE, 1.9), panels=2, alt=ALT)
def complement(a, b):
    graph_plot(a, POS, G, labels=LAB)
    a.caption = r"$G$"
    graph_plot(b, POS, G + GBAR, labels=LAB, light=G, accent=GBAR)
    b.caption = r"$\overline{G}$"
