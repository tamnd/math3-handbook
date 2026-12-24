"""Shared parts of the figures of D7, Chapter 10: small graphs with roots drawn as squares."""

from itertools import combinations, permutations
from math import cos, pi, sin


def graph(c, at, pos, edges, roots=(), names=None, marked=(), new=(), r=0.11, hollow=False, width=1.1):
    """A graph at the point at. pos: vertex -> point; roots are squares; names: vertex -> text in a root;
    marked vertices are filled with the accent color; the edges in new are drawn in the accent color."""
    x0, y0 = at
    q = {v: (x0 + p[0], y0 + p[1]) for v, p in pos.items()}
    for a, b in edges:
        c.segment(q[a], q[b], color="accent" if (a, b) in new else "ink", width=width + (0.5 if (a, b) in new else 0))
    for v, p in q.items():
        if v in roots:
            s = 0.17 if names else 0.12
            c.polygon([(p[0] - s, p[1] - s), (p[0] + s, p[1] - s), (p[0] + s, p[1] + s), (p[0] - s, p[1] + s)],
                      fill="white" if names else "ink", color="ink", width=0.9)
            if names:
                c.label(p, names[v], pos="center", size="scriptsize")
        else:
            c.circle(p, r, fill="white" if hollow else ("accent" if v in marked or not marked else "white"),
                     color="muted" if hollow else "ink", width=0.7)


def isomorphic(n, e, f, k=0):
    """Are the graphs on range(n) isomorphic by a map that fixes the first k vertices?"""
    def norm(es):
        return {tuple(sorted(x)) for x in es}
    e, f = norm(e), norm(f)
    return any(norm((p[a], p[b]) for a, b in e) == f
               for q in permutations(range(k, n)) for p in [tuple(range(k)) + q])


def ring(order, r=1.0):
    """The vertices in the given order on a circle, the first one at the top."""
    n = len(order)
    return {v: (r * cos(pi / 2 - 2 * pi * i / n), r * sin(pi / 2 - 2 * pi * i / n)) for i, v in enumerate(order)}


def triangle_free(edges):
    s = {tuple(sorted(e)) for e in edges}
    return not any({(a, b), (a, d), (b, d)} <= s for a, b, d in combinations(range(6), 3))
