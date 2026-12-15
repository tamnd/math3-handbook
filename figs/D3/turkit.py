"""Helpers for the figures of D3 Chapter 8 (Mantel's and Turán's theorems): Turán graphs and their edge counts, a
search for cliques, triangles and 4-cycles, the Caro-Wei set of an order, the polarity graph over F_p, and a dot for
a vertex.

A graph is a list of vertices and a list of edges (u, v). Part i of a Turán graph is drawn in series i + 1.
"""

from __future__ import annotations

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402,F401


def nbrs(edges):
    nb = {}
    for u, v in edges:
        nb.setdefault(u, set()).add(v)
        nb.setdefault(v, set()).add(u)
    return nb


def has_clique(vertices, edges, k):
    es = {frozenset(e) for e in edges}
    return any(all(frozenset(p) in es for p in combinations(s, 2)) for s in combinations(vertices, k))


def has_c4(vertices, edges):
    """Whether two vertices have two common neighbours, that is, whether the graph has a 4-cycle."""
    nb = nbrs(edges)
    return any(len(nb.get(a, set()) & nb.get(b, set())) >= 2 for a, b in combinations(vertices, 2))


def turan_parts(n, r):
    """The parts of T_r(n): vertex v lies in part v mod r, as in examples/D3/extremal."""
    return [[v for v in range(n) if v % r == i] for i in range(r)]


def turan_edges(n, r):
    part = {v: v % r for v in range(n)}
    return [(u, v) for u, v in combinations(range(n), 2) if part[u] != part[v]]


def t(n, r):
    """t_r(n) from n = qr + s."""
    q, s = divmod(n, r)
    return n * (n - 1) // 2 - s * (q + 1) * q // 2 - (r - s) * q * (q - 1) // 2


def caro_wei(order, edges):
    """The vertices that come before all their neighbours in the order."""
    pos = {v: i for i, v in enumerate(order)}
    nb = nbrs(edges)
    return [v for v in order if all(pos[w] > pos[v] for w in nb.get(v, ()))]


def points(p):
    """The points of the projective plane over F_p, as in examples/D3/extremal: (1, y, z), (0, 1, z), (0, 0, 1)."""
    return [(1, y, z) for y in range(p) for z in range(p)] + [(0, 1, z) for z in range(p)] + [(0, 0, 1)]


def polarity_edges(p):
    pts = points(p)
    return [(i, j) for i, j in combinations(range(len(pts)), 2)
            if sum(a * b for a, b in zip(pts[i], pts[j])) % p == 0]


def dot(c, p, color=None, label=None, pos="auto", hollow=False, r=2.4, size=""):
    """A vertex: filled in series `color`, or ink, or hollow."""
    c.point(p, label, pos=pos, color=f"series{color}" if color else "ink", hollow=hollow, r=r, lcolor="ink",
            size=size)


def cluster(center, k, spread=0.22, angle=0.0):
    """k positions on a short segment through center, at the given angle in degrees."""
    import math
    a = math.radians(angle)
    return [(center[0] + (i - (k - 1) / 2) * spread * math.cos(a), center[1] + (i - (k - 1) / 2) * spread * math.sin(a))
            for i in range(k)]
