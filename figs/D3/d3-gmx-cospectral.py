"""D3, Chapter 10, fig:gmx-cospectral. Two cospectral graphs on five vertices: the star K_{1,4} and the cycle C_4
with a vertex without edges.

The method: the program builds the two adjacency matrices, checks that both spectra are 2, 0, 0, 0, -2, and checks
that the graphs are not isomorphic, since the star is connected and the other graph is not.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, components, edge  # noqa: E402
from digkit import dot  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

STAR = [(0, k) for k in range(1, 5)]
C4K1 = [(0, 1), (1, 2), (2, 3), (3, 0)]


def spectrum(edges):
    a = np.zeros((5, 5))
    for u, v in edges:
        a[u, v] = a[v, u] = 1
    return sorted(np.round(np.linalg.eigvalsh(a), 9) + 0.0, reverse=True)


assert spectrum(STAR) == spectrum(C4K1) == [2.0, 0.0, 0.0, 0.0, -2.0]
assert len(components(adjacency(5, STAR))) == 1 and len(components(adjacency(5, C4K1))) == 2

PS = {0: (0.0, 0.0), 1: (0.7, 0.7), 2: (-0.7, 0.7), 3: (-0.7, -0.7), 4: (0.7, -0.7)}
PC = {0: (2.3, 0.7), 1: (3.7, 0.7), 2: (3.7, -0.7), 3: (2.3, -0.7), 4: (4.5, 0.0)}

ALT = ("Two graphs side by side. Left: a center dot joined to four outer dots, the star. Right: four dots joined in "
       "a square, and a fifth dot on its own.")


@figure("d3-gmx-cospectral", size=(2.9, 1.0), alt=ALT)
def cospectral(c):
    for u, v in STAR:
        edge(c, PS[u], PS[v], color="series1", width=style.CURVE)
    for u, v in C4K1:
        edge(c, PC[u], PC[v], color="series2", width=style.CURVE)
    for P in (PS, PC):
        for p in P.values():
            dot(c, p)
