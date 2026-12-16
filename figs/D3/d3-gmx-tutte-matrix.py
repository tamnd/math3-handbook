"""D3, Chapter 10, fig:gmx-tutte-matrix. The Tutte matrix of K_4 and the three perfect matchings of K_4.

The method: the program lists the perfect matchings of K_4 (there are three), then checks the identity
det T = (x12 x34 - x13 x24 + x14 x23)^2 at 50 random integer points, with the determinant summed over the 24
permutations in exact integers. Two polynomials of degree 4 that differ would agree at a random point with
probability at most 4/1000 (the Schwartz-Zippel lemma), so 50 agreements leave no doubt.
"""

import os
import random
import sys
from itertools import combinations, permutations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402
from digkit import dot  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

V = [1, 2, 3, 4]
PAIRS = list(combinations(V, 2))
MATCHINGS = [m for m in combinations(PAIRS, 2) if len({v for e in m for v in e}) == 4]
assert MATCHINGS == [((1, 2), (3, 4)), ((1, 3), (2, 4)), ((1, 4), (2, 3))]


def sign(p):
    s, p = 1, list(p)
    for i in range(len(p)):
        while p[i] != i:
            j = p[i]
            p[i], p[j] = p[j], p[i]
            s = -s
    return s


def det(m):
    n = len(m)
    out = 0
    for p in permutations(range(n)):
        t = sign(p)
        for i in range(n):
            t *= m[i][p[i]]
        out += t
    return out


rng = random.Random(10)
for _ in range(50):
    x = {e: rng.randrange(1, 1000) for e in PAIRS}
    T = [[0 if i == j else (x[(i, j)] if i < j else -x[(j, i)]) for j in V] for i in V]
    pf = x[(1, 2)] * x[(3, 4)] - x[(1, 3)] * x[(2, 4)] + x[(1, 4)] * x[(2, 3)]
    assert det(T) == pf ** 2

SQ = {1: (0.0, 0.0), 2: (1.0, 0.0), 3: (1.0, 1.0), 4: (0.0, 1.0)}
TERM = [r"x_{12}x_{34}", r"-x_{13}x_{24}", r"x_{14}x_{23}"]
MAT = (r"T = \begin{pmatrix} 0 & x_{12} & x_{13} & x_{14} \\ -x_{12} & 0 & x_{23} & x_{24} \\ "
       r"-x_{13} & -x_{23} & 0 & x_{34} \\ -x_{14} & -x_{24} & -x_{34} & 0 \end{pmatrix}")

ALT = ("Left: a four by four matrix T with zeros on the diagonal, x12, x13, x14, x23, x24, x34 above it and the same "
       "entries with a minus sign below it. Right: three squares with corners 1, 2, 3, 4, each with two colored edges "
       "that cover the four corners, labelled x12 x34, minus x13 x24, and x14 x23.")


@figure("d3-gmx-tutte-matrix", size=(5.0, 1.6), panels=2, ratios=(1.25, 1.5), alt=ALT)
def tutte_matrix(a, b):
    a.label((0.0, 0.0), MAT, pos="center", box=(2.6, 1.1))
    for k, m in enumerate(MATCHINGS):
        P = {v: (2.2 * k + x, y) for v, (x, y) in SQ.items()}
        for e in PAIRS:
            if e not in m:
                edge(b, P[e[0]], P[e[1]], color="light", width=0.7)
        for e in m:
            edge(b, P[e[0]], P[e[1]], color=f"series{k + 1}", width=style.CURVE)
        for v in V:
            dot(b, P[v], r=1.9, label=str(v), pos={1: "below left", 2: "below right", 3: "above right",
                                                   4: "above left"}[v], size="footnotesize")
        b.label((2.2 * k + 0.5, -0.3), TERM[k], pos="below", size="small")
