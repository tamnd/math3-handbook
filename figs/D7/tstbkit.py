"""Helpers for the figures of D7 Chapter 1 (stability and the removal of edges): the blow-up of the pentagon, the
number of deletions that make a small graph bipartite, a search for complete subgraphs, and the shaded set behind a
group of dots.

A graph is a list of vertices and a list of edges (u, v).
"""

from __future__ import annotations

import math
from itertools import combinations

R = 2.3   # the radius of a dot in points


def nbrs(vertices, edges):
    nb = {v: set() for v in vertices}
    for u, v in edges:
        assert u != v and v not in nb[u], (u, v)   # a simple graph, each edge written once
        nb[u].add(v)
        nb[v].add(u)
    return nb


def has_clique(vertices, edges, k):
    nb = nbrs(vertices, edges)
    return any(all(b in nb[a] for a, b in combinations(s, 2)) for s in combinations(vertices, k))


def distance(vertices, edges):
    """The smallest number of deletions that make the graph bipartite, by a search over all partitions."""
    vs = list(vertices)
    best = len(edges)
    for mask in range(1 << (len(vs) - 1)):
        side = {v: mask >> i & 1 for i, v in enumerate(vs)}
        best = min(best, sum(side[u] == side[v] for u, v in edges))
    return best


def blowup(a):
    """The blow-up of the pentagon with parts of size a: its five parts and its edges."""
    parts = [[(i, j) for j in range(a)] for i in range(5)]
    return parts, [(p, q) for i in range(5) for p in parts[i] for q in parts[(i + 1) % 5]]


def on_circle(k, n, r=1.0, start=90.0, center=(0.0, 0.0)):
    a = math.radians(start + 360 * k / n)
    return center[0] + r * math.cos(a), center[1] + r * math.sin(a)


def row(center, k, step, angle=0.0):
    """k positions on a segment through center, at the given angle in degrees."""
    a = math.radians(angle)
    return [(center[0] + (i - (k - 1) / 2) * step * math.cos(a), center[1] + (i - (k - 1) / 2) * step * math.sin(a))
            for i in range(k)]


def capsule(p, q, r, n=16):
    """The boundary of the set of all points at distance at most r from the segment pq."""
    t = math.atan2(q[1] - p[1], q[0] - p[0])
    out = []
    for c, a0 in ((q, t - math.pi / 2), (p, t + math.pi / 2)):
        out += [(c[0] + r * math.cos(a0 + math.pi * i / n), c[1] + r * math.sin(a0 + math.pi * i / n))
                for i in range(n + 1)]
    return out
