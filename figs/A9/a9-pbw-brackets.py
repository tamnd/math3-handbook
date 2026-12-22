"""A9, Chapter 10, fig:pbw-brackets. Eight binary trees that give a basis of the free Lie algebra on x, y in degree 1 to 4.

The program expands each bracket into words and checks that the trees of each degree are linearly independent and
that their numbers 2, 1, 2, 3 are the dimensions of Witt's formula.
"""

import numpy as np

from mhb.figlib import FULL, figure

W2 = ("x", "y")
TREES = [["x", "y"], [W2], [("x", W2), ("y", W2)], [("x", ("x", W2)), ("y", ("x", W2)), ("y", ("y", W2))]]


def expand(t):
    if isinstance(t, str):
        return {t: 1}
    a, b = expand(t[0]), expand(t[1])
    out = {}
    for u, p in a.items():
        for v, q in b.items():
            out[u + v] = out.get(u + v, 0) + p * q
            out[v + u] = out.get(v + u, 0) - p * q
    return out


DIM = {}
for m in range(1, 5):
    DIM[m] = (2 ** m - sum(d * DIM[d] for d in range(1, m) if m % d == 0)) // m
for m, row in enumerate(TREES, start=1):
    words = sorted({w for t in row for w in expand(t)})
    rank = np.linalg.matrix_rank([[expand(t).get(w, 0) for w in words] for t in row])
    assert rank == len(row) == DIM[m]

ALT = ("Eight binary trees in four groups. Degree 1: the leaves x and y. Degree 2: [x, y]. Degree 3: [x, [x, y]] and "
       "[y, [x, y]]. Degree 4: [x, [x, [x, y]]], [y, [x, [x, y]]] and [y, [y, [x, y]]].")

S = 0.22


def draw(c, t, x, y):
    if isinstance(t, str):
        c.label((x, y - 0.01), t, pos="below", size="footnotesize")
        return
    c.segment((x, y), (x - S * 0.8, y - S), color="ink", width=0.7)
    c.segment((x, y), (x + S * 0.8, y - S), color="ink", width=0.7)
    draw(c, t[0], x - S * 0.8, y - S)
    draw(c, t[1], x + S * 0.8, y - S)
    c.point((x, y), color="accent")


@figure("a9-pbw-brackets", size=(FULL, 1.75), alt=ALT)
def brackets(c):
    place = [[0.0, 0.3], [0.85], [1.5, 2.25], [3.05, 3.9, 4.75]]
    mid = [0.15, 0.85, 1.96, 4.0]
    for m, row in enumerate(TREES):
        for x, t in zip(place[m], row):
            draw(c, t, x, 1.05)
        c.text((mid[m], 1.35), f"degree {m + 1}", size="footnotesize", color="muted")
