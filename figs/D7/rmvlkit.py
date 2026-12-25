"""Helpers for the figures of D7 Chapter 5 (counting and removal lemmas): bands between sets, the part of a disk on one
side of a line, the triples of a set modulo m, and small tests for graphs.

A graph is a list of vertices and a list of edges (u, v).
"""

from __future__ import annotations

import math
from itertools import combinations, permutations

R = 2.3   # the radius of a dot in points


def nbrs(vertices, edges):
    nb = {v: set() for v in vertices}
    for u, v in edges:
        assert u != v and v not in nb[u], (u, v)   # a simple graph, each edge written once
        nb[u].add(v)
        nb[v].add(u)
    return nb


def triangles(vertices, edges):
    nb = nbrs(vertices, edges)
    return [s for s in combinations(vertices, 3) if all(b in nb[a] for a, b in combinations(s, 2))]


def has_pentagon(vertices, edges):
    nb = nbrs(vertices, edges)
    return any(all(p[(i + 1) % 5] in nb[p[i]] for i in range(5)) for p in permutations(vertices, 5))


def system(m, a):
    """The triples (x, x + a, x + 2a) modulo m as triples of points (class, residue)."""
    return [((0, x), (1, (x + d) % m), (2, (x + 2 * d) % m)) for x in range(m) for d in a]


def graph_of(triples):
    """The points and the edges of a linear system of triples."""
    pts = sorted({p for t in triples for p in t})
    return pts, [e for t in triples for e in combinations(t, 2)]


def band(c, p, q, h, **kw):
    """A band of the half width h from p to q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    s = h / math.hypot(dx, dy)
    n = (-dy * s, dx * s)
    c.region([(p[0] + n[0], p[1] + n[1]), (q[0] + n[0], q[1] + n[1]), (q[0] - n[0], q[1] - n[1]),
              (p[0] - n[0], p[1] - n[1])], **kw)


def cut(center, r, *halves, n=120):
    """The points of a disk with n . x >= s for each half plane (angle of n in degrees, s as a part of r)."""
    pts = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    for a, s in halves:
        nx, ny = math.cos(math.radians(a)), math.sin(math.radians(a))
        out = []
        for p, q in zip(pts, pts[1:] + pts[:1]):
            f, g = p[0] * nx + p[1] * ny - s * r, q[0] * nx + q[1] * ny - s * r
            if f >= 0:
                out.append(p)
            if f * g < 0:
                t = f / (f - g)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        pts = out
    return [(center[0] + x, center[1] + y) for x, y in pts]
