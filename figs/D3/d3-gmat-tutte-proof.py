"""D3, Chapter 2, fig:gmat-tutte-proof. The good case in the proof of Tutte's theorem.

The vertices s1 and s2 of S are joined to all other vertices, and the components of G - S are complete: one vertex
x, a triangle abc and an edge de. The method: the program checks that odd(G - S) = 2 = |S| and that the edges
s1x, s2a, bc and de form a perfect matching, as the proof builds it.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, is_matching, odd_count  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

V = ["s_1", "s_2", "x", "a", "b", "c", "d", "e"]
INSIDE = [("a", "b"), ("b", "c"), ("a", "c"), ("d", "e")]
FULLDEG = [(s, v) for s in ("s_1", "s_2") for v in V if v != s and not (s == "s_2" and v == "s_1")]
ADJ = adjacency(V, INSIDE + FULLDEG)
M = [("s_1", "x"), ("s_2", "a"), ("b", "c"), ("d", "e")]
assert odd_count(ADJ, ["s_1", "s_2"]) == 2 and is_matching(ADJ, M) and len(M) * 2 == len(V)
assert all(len(ADJ[s]) == len(V) - 1 for s in ("s_1", "s_2"))

POS = {"s_1": (-0.5, 1.1), "s_2": (0.5, 1.1), "x": (-1.7, -0.2), "a": (-0.35, 0.0), "b": (-0.6, -0.6),
       "c": (0.1, -0.6), "d": (1.1, -0.2), "e": (1.8, -0.2)}
COLOR = {"x": "series1", "a": "series2", "b": "series2", "c": "series2", "d": "series3", "e": "series3"}
MK = {frozenset(e) for e in M}

ALT = ("Two dots s1 and s2 at the top, each joined by a thin line to every other dot. Below them three groups: one "
       "dot x, a triangle a, b, c, and an edge d, e. Thick lines show the perfect matching s1x, s2a, bc and de.")


@figure("d3-gmat-tutte-proof", size=(WIDE * 0.6, 1.7), alt=ALT)
def tutte_proof(c):
    for u, v in INSIDE + FULLDEG:
        if frozenset((u, v)) not in MK:
            edge(c, POS[u], POS[v], color="light" if u.startswith("s") and not v.startswith("s") else COLOR.get(u, "muted"))
    for u, v in M:
        edge(c, POS[u], POS[v], color="ink", width=style.CURVE * 1.8)
    for v, p in POS.items():
        c.point(p, v, pos="above" if v.startswith("s") else "left" if v == "a" else "below", color=COLOR.get(v, "ink"),
                hollow=v.startswith("s"), r=2.4)
