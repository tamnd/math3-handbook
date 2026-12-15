"""D3, Chapter 8, fig:tur-kst. The double count of stars K_{1,2} in the proof of the Kővári-Sós-Turán bound.

Panel (a): a vertex v of degree 4 is the centre of binom(4, 2) = 6 stars K_{1,2}; one of them is thick. Panel (b): a
pair S = {x, y} is the pair of leaves of one star for each common neighbour; in a graph with no K_{2,3} there are at
most two, here c1 and c2, while c3 is joined to x alone. The method: the program checks the count of stars at v and
that the graph of (b) has no K_{2,3}.
"""

import os
import sys
from itertools import combinations
from math import comb

sys.path.insert(0, os.path.dirname(__file__))
from turkit import dot, edge, nbrs  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

PA = {"v": (0.45, 1.0)} | {f"w{i}": (0.3 * (i - 1), 0.0) for i in range(1, 5)}
EA = [("v", f"w{i}") for i in range(1, 5)]
STAR = [("v", "w1"), ("v", "w3")]
assert len([s for s in combinations(nbrs(EA)["v"], 2)]) == comb(4, 2) == 6

PB = {"x": (0.45, 0.0), "y": (1.35, 0.0), "c1": (0.0, 1.0), "c2": (0.9, 1.0), "c3": (1.8, 1.0)}
EB = [("c1", "x"), ("c1", "y"), ("c2", "x"), ("c2", "y"), ("c3", "x")]
NB = nbrs(EB)
assert all(len(set.intersection(*(NB.get(w, set()) for w in pair))) <= 2 for pair in combinations(PB, 2))

ALT = ("Two panels. (a) A dot v above a row of four dots, joined to all four; the edges to the first and third dots "
       "are thick and colored, a star with two leaves. (b) Two dots x and y below three dots c1, c2, c3. The dots "
       "c1 and c2 are joined to both x and y by thick colored edges; c3 is joined to x only.")


@figure("d3-tur-kst", size=(WIDE * 0.8, 1.6), panels=2, alt=ALT)
def kst(a, b):
    for e in EA:
        edge(a, PA[e[0]], PA[e[1]], color="series1" if e in STAR else "ink",
             width=style.CURVE * 1.4 if e in STAR else style.VECTOR)
    for w, p in PA.items():
        dot(a, p, 1 if w in ("v", "w1", "w3") else None, "v" if w == "v" else None, pos="above")
    for e in EB:
        thick = e[0] != "c3"
        edge(b, PB[e[0]], PB[e[1]], color="series1" if thick else "muted",
             width=style.CURVE * 1.4 if thick else style.VECTOR)
    for w, p in PB.items():
        name = {"x": "x", "y": "y", "c1": "c_1", "c2": "c_2", "c3": "c_3"}[w]
        dot(b, p, 1 if w != "c3" else None, name, pos="below" if w in "xy" else "above")
    a.caption = r"six stars with centre $v$"
    b.caption = r"two stars with leaves $x, y$"
