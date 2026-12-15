"""Helpers for the graph figures of D1, Chapters 13 and 14: colored vertices, faces of plane drawings, crossings.

A figure program imports this file with

    import os, sys
    sys.path.insert(0, os.path.dirname(__file__))
    from d1color import ...

A vertex of color k (1 to 5) is a small disk filled with a tint of the series colour k, with the number k written in
it, so that the colors read in grey print too. A vertex with no color is a white disk. The faces of a straight line
drawing come from its rotation system: at each vertex the edges are sorted by angle, and a face is traced by turning
to the next edge clockwise at each vertex.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import tint

FILLS = {k: tint(f"series{k}", 0.62) for k in range(1, 6)}


def vertex(c, p, color: int | None = None, r: float = 0.17, text: str | None = None, size: str = "scriptsize",
           edge: str = "ink"):
    """A vertex disk at p of radius r (canvas units), filled by its color, with the color number or `text` in it."""
    fill = FILLS[color] if color else "white"
    c.circle(p, r, color=edge, width=0.6, fill=fill, layer=3)
    t = text if text is not None else (str(color) if color else "")
    if t:
        c.label(p, t, pos="center", size=size)


def edge(c, p, q, color: str = "ink", width: float = 0.8, dash: str = "solid"):
    c.segment(p, q, color=color, width=width, dash=dash)


def greedy(adj: dict, order) -> dict:
    """The greedy coloring with colors 1, 2, ...: each vertex in turn gets the least color no colored neighbour has."""
    col = {}
    for v in order:
        used = {col[u] for u in adj[v] if u in col}
        k = 1
        while k in used:
            k += 1
        col[v] = k
    return col


def proper(edges, col) -> bool:
    return all(col[u] != col[v] for u, v in edges)


def adjacency(vertices, edges) -> dict:
    adj = {v: set() for v in vertices}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def faces(pos: dict, edges) -> list[list]:
    """The faces of a straight line plane drawing, each as the closed walk of its vertices. pos maps a vertex to
    (x, y). An edge that lies inside one face (a bridge) is walked twice in that face."""
    adj = adjacency(pos, edges)
    rot = {}
    for v, nb in adj.items():
        rot[v] = sorted(nb, key=lambda u: math.atan2(pos[u][1] - pos[v][1], pos[u][0] - pos[v][0]))
    seen, out = set(), []
    for u, v in [(a, b) for a, b in edges] + [(b, a) for a, b in edges]:
        if (u, v) in seen:
            continue
        walk, (a, b) = [], (u, v)
        while (a, b) not in seen:
            seen.add((a, b))
            walk.append(a)
            r = rot[b]
            i = r.index(a)
            a, b = b, r[(i - 1) % len(r)]       # the next edge clockwise at b
        out.append(walk)
    return out


def signed_area(pts) -> float:
    return 0.5 * sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))


def outer_face(pos: dict, fs: list[list]) -> list:
    """The face whose walk has negative signed area: the unbounded face of a connected drawing."""
    neg = [f for f in fs if signed_area([pos[v] for v in f]) < 0]
    assert len(neg) == 1, neg
    return neg[0]


def _cross(p, q, r, s) -> bool:
    """Do the segments pq and rs cross at a point inside both?"""
    p, q, r, s = (np.asarray(x, float) for x in (p, q, r, s))

    def orient(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    d1, d2, d3, d4 = orient(p, q, r), orient(p, q, s), orient(r, s, p), orient(r, s, q)
    return d1 * d2 < -1e-12 and d3 * d4 < -1e-12


def crossings(curves: dict) -> list[tuple]:
    """The pairs of curves (each a polyline, keyed by its edge) that cross. Edges that share an end do not count
    when they meet only there."""
    keys = list(curves)
    out = []
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            if set(a) & set(b):
                continue
            pa, pb = curves[a], curves[b]
            if any(_cross(pa[k], pa[k + 1], pb[m], pb[m + 1])
                   for k in range(len(pa) - 1) for m in range(len(pb) - 1)):
                out.append((a, b))
    return out


def bezier(p, m, q, n: int = 40):
    """The quadratic Bezier curve from p to q with control point m, as n + 1 points."""
    p, m, q = (np.asarray(x, float) for x in (p, m, q))
    return [tuple((1 - t) ** 2 * p + 2 * (1 - t) * t * m + t * t * q) for t in np.linspace(0, 1, n + 1)]
