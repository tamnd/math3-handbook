"""D3, Chapter 10, fig:gmx-arborescence. A directed graph on r, 1, 2, 3, its matrix L^+_r, and its six
arborescences converging to r.

The arcs: 1 -> r, 2 -> r, 2 -> 1, 1 -> 2, 3 -> 1, 3 -> 2, r -> 3. The method: the program builds L^+_r = D^+ - A
on the rows and columns 1, 2, 3, checks that it is [[2, -1, 0], [-1, 2, 0], [-1, -1, 2]] with determinant 6, then
tries the eight ways to choose one arc out of each of 1, 2, 3. It checks that each vertex has two arcs out, that the
two choices with both 1 -> 2 and 2 -> 1 hold a cycle, and that the other six reach r from every vertex.
"""

import os
import sys
from itertools import product

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from digkit import arc, dot  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

ARCS = [("1", "r"), ("2", "r"), ("2", "1"), ("1", "2"), ("3", "1"), ("3", "2"), ("r", "3")]
V = ["1", "2", "3"]
Lp = np.array([[sum(u == v for u, _ in ARCS) if v == w else -sum(a == (v, w) for a in ARCS) for w in V] for v in V])
assert Lp.tolist() == [[2, -1, 0], [-1, 2, 0], [-1, -1, 2]]
assert round(np.linalg.det(Lp)) == 6
OUT = {v: [a for a in ARCS if a[0] == v] for v in V}
assert all(len(OUT[v]) == 2 for v in V)


def reaches_r(choice):
    nxt = dict(choice)
    for v in V:
        seen, x = set(), v
        while x != "r":
            if x in seen:
                return False
            seen.add(x)
            x = nxt[x]
    return True


CHOICES = list(product(*(OUT[v] for v in V)))
assert len(CHOICES) == 8
ARB = [ch for ch in CHOICES if reaches_r(ch)]
BAD = [ch for ch in CHOICES if not reaches_r(ch)]
assert len(ARB) == 6 and all(("1", "2") in ch and ("2", "1") in ch for ch in BAD) and len(BAD) == 2

POS = {"r": (0.0, 0.9), "1": (-0.8, 0.0), "2": (0.8, 0.0), "3": (0.0, -0.9)}
BEND = {("1", "2"): 0.25, ("2", "1"): 0.25}
MAT = r"L^{+}_r = \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & 0 \\ -1 & -1 & 2 \end{pmatrix}"

ALT = ("Left: four dots r at the top, 1 at the left, 2 at the right and 3 at the bottom, with arrows from 1 and 2 to r, "
       "arrows both ways between 1 and 2, arrows from 3 to 1 and 2, and an arrow from r to 3. Under it the matrix "
       "with rows 2, -1, 0; -1, 2, 0; -1, -1, 2. Right: six small copies of the four dots, each with three colored "
       "arrows that lead from every dot to r.")


@figure("d3-gmx-arborescence", size=(5.0, 2.4), panels=2, ratios=(1.0, 1.7), alt=ALT)
def arborescence(a, b):
    for u, v in ARCS:
        arc(a, POS[u], POS[v], gap=0.12, bend=BEND.get((u, v), 0.0))
    for v, p in POS.items():
        dot(a, p, label=v, pos={"r": "above", "1": "left", "2": "right", "3": "below"}[v])
    a.label((0.0, -2.1), MAT, pos="center", box=(2.3, 0.9))
    for k, ch in enumerate(ARB):
        ox, oy = 2.4 * (k % 3), -2.4 * (k // 3)
        P = {v: (ox + x, oy + y) for v, (x, y) in POS.items()}
        for u, v in ARCS:
            if (u, v) not in ch:
                arc(b, P[u], P[v], color="light", gap=0.12, bend=BEND.get((u, v), 0.0))
        for u, v in ch:
            arc(b, P[u], P[v], color="series1", width=style.CURVE, gap=0.12, bend=BEND.get((u, v), 0.0))
        for v, p in P.items():
            dot(b, p, r=2.0, label="r" if v == "r" else None, pos="above", size="footnotesize")
