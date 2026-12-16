"""D3, Chapter 10, fig:gmx-fiedler. A graph of two clusters of seven vertices joined by two edges, colored by the
signs of a Fiedler vector, and the sorted entries of that vector.

Each cluster is the circulant graph on seven vertices with the steps 1 and 2 (4-regular). The method: the program
builds the Laplacian, finds its eigenvalues and eigenvectors with numpy, checks that mu_2 is simple, and fixes the
sign of the Fiedler vector so that the first cluster is negative. It checks that the signs split the vertices into
the two clusters, so the cut has the two joining edges, and that the largest gap between consecutive sorted entries
is the one at the sign change.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402
from digkit import dot  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

N = 14
A_SIDE, B_SIDE = list(range(7)), list(range(7, 14))
EDGES = []
for base in (0, 7):
    for i in range(7):
        for s in (1, 2):
            EDGES.append((base + i, base + (i + s) % 7))
BRIDGES = [(0, 7), (1, 8)]
EDGES += BRIDGES
L = np.zeros((N, N))
for u, v in EDGES:
    L[u, v] -= 1
    L[v, u] -= 1
    L[u, u] += 1
    L[v, v] += 1
w, vec = np.linalg.eigh(L)
assert abs(w[0]) < 1e-9 and w[1] > 1e-6 and w[2] - w[1] > 1e-6
f = vec[:, 1]
if f[0] > 0:
    f = -f
assert all(f[v] < 0 for v in A_SIDE) and all(f[v] > 0 for v in B_SIDE)
assert [e for e in EDGES if (f[e[0]] < 0) != (f[e[1]] < 0)] == BRIDGES
order = sorted(range(N), key=lambda v: f[v])
gaps = [f[order[i + 1]] - f[order[i]] for i in range(N - 1)]
assert max(range(N - 1), key=lambda i: gaps[i]) == 6

POS = {}
for k in range(7):
    t = 2 * math.pi * k / 7
    POS[k] = (-1.4 + 0.85 * math.cos(t), 0.85 * math.sin(t))
    POS[7 + k] = (1.4 - 0.85 * math.cos(t), 0.85 * math.sin(t))

ALT = ("Left: two round clusters of seven dots, the left cluster in one color and the right in another, each with "
       "many edges inside it, and two edges between the clusters in the middle. Right: fourteen dots that rise from "
       "left to right above a horizontal line at zero, seven below the line in the first color and seven above it in "
       "the second, with a large jump between the seventh and the eighth dot.")


@figure("d3-gmx-fiedler", size=(5.0, 1.7), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def fiedler(a, b):
    for u, v in EDGES:
        bridge = (u, v) in BRIDGES
        edge(a, POS[u], POS[v], color="ink" if bridge else "muted", width=style.CURVE if bridge else style.VECTOR)
    for v, p in POS.items():
        dot(a, p, 1 if f[v] < 0 else 2, r=2.4)
    sx, sy = 0.3, 4.0
    b.segment((0.0, 0.0), (sx * (N + 1), 0.0), color="muted", width=style.CONSTR)
    b.label((sx * (N + 1), 0.0), "0", pos="right", size="footnotesize")
    for i, v in enumerate(order):
        p = (sx * (i + 1), sy * f[v])
        b.segment((p[0], 0.0), p, color="light", width=style.CONSTR)
        dot(b, p, 1 if f[v] < 0 else 2, r=2.2)
