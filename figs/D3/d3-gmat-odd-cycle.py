"""D3, Chapter 2, fig:gmat-odd-cycle. The bipartite search of D1 loses its way on a 5-cycle.

The cycle r a b c d with an extra vertex f at a, and the matching M = {ab, cd} (the example of
pit:match-odd-cycles in D1). The method: the program runs the search of D1 from r, which visits a vertex once and
takes the neighbours in the order a, d. It reaches a, b, c, d along the cycle and stops without f. Then it checks
that r d c b a f is an augmenting path.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, arc, edge, key  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

EDGES = [("r", "a"), ("a", "b"), ("b", "c"), ("c", "d"), ("d", "r"), ("a", "f")]
M = {key(("a", "b")), key(("c", "d"))}
ADJ = adjacency(list("rabcdf"), EDGES)
ADJ["r"] = ["a", "d"]


def search():
    """The search of D1: from an outer vertex along an edge outside M, then back along M; each vertex once."""
    seen, order, todo = {"r"}, [], ["r"]
    while todo:
        u = todo.pop()
        for v in ADJ[u]:
            if v not in seen and key((u, v)) not in M:
                mate = next(w for w in ADJ[v] if key((v, w)) in M) if any(key((v, w)) in M for w in ADJ[v]) else None
                seen.add(v)
                order.append((u, v))
                if mate is None:
                    return order, True
                seen.add(mate)
                order.append((v, mate))
                todo.append(mate)
                break
    return order, False


ORDER, FOUND = search()
assert ORDER == [("r", "a"), ("a", "b"), ("b", "c"), ("c", "d")] and not FOUND
P = ["r", "d", "c", "b", "a", "f"]
assert all((key((P[i], P[i + 1])) in M) == (i % 2 == 1) for i in range(5))

POS = {"r": (0.0, 1.0), "a": (0.95, 0.31), "b": (0.59, -0.81), "c": (-0.59, -0.81), "d": (-0.95, 0.31),
       "f": (2.0, 0.31)}

ALT = ("A pentagon r, a, b, c, d with an extra dot f to the right of a. The lines ab and cd are thick: they are "
       "the matching. Arrows run along the pentagon from r to a, a to b, b to c and c to d, the order of the search. "
       "No arrow reaches f.")


@figure("d3-gmat-odd-cycle", size=(WIDE * 0.5, 1.8), alt=ALT)
def odd_cycle(c):
    for u, v in EDGES:
        thick = key((u, v)) in M
        edge(c, POS[u], POS[v], width=style.CURVE * 1.8 if thick else style.VECTOR)
    for u, v in ORDER:
        arc(c, POS[u], POS[v], color="series1", gap=0.12, bend=0.18)
    for v, p in POS.items():
        c.point(p, v, pos="auto", r=2.2)
