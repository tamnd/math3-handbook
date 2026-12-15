"""Helpers for the graph figures of D3. They add to the helpers of D1 (figs/D1/graphkit.py): an edge in a color of
its own, a directed arc that stops short of its dots, and the search tools the figure programs use to check their
claims (components, separating sets and depth-first search).

A figure program imports this file with

    import os, sys
    sys.path.insert(0, os.path.dirname(__file__))
    from d3kit import ...
"""

from __future__ import annotations

import math
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "D1"))
from graphkit import complete, cycle, graph_plot, key, petersen, ring  # noqa: E402,F401

from mhb.figlib import style  # noqa: E402

__all__ = ["adjacency", "arc", "complete", "components", "connected_without", "cycle", "dfs", "edge", "graph_plot",
           "kappa", "key", "local_kappa", "petersen", "ring"]


def adjacency(n, edges):
    adj = {v: [] for v in range(n)} if isinstance(n, int) else {v: [] for v in n}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    for v in adj:
        adj[v].sort(key=lambda x: (isinstance(x, str), str(x).zfill(4)))
    return adj


def components(adj, gone=()):
    """The components of the graph adj without the vertices in gone, as a list of sets."""
    left, out = set(adj) - set(gone), []
    while left:
        s = min(left, key=str)
        seen, todo = {s}, [s]
        while todo:
            u = todo.pop()
            for v in adj[u]:
                if v in left and v not in seen:
                    seen.add(v)
                    todo.append(v)
        out.append(seen)
        left -= seen
    return out


def connected_without(adj, gone, s=None, t=None):
    comps = components(adj, gone)
    if s is None:
        return len(comps) <= 1
    return any(s in c and t in c for c in comps)


def kappa(adj):
    """The connectivity by its definition: the least size of a set whose removal disconnects, or n - 1."""
    vs = sorted(adj, key=str)
    for k in range(len(vs) - 1):
        for S in combinations(vs, k):
            if len(vs) - k >= 2 and not connected_without(adj, S):
                return k
    return len(vs) - 1


def local_kappa(adj, s, t):
    """The least size of a set of vertices other than s and t that separates s from t (s, t not adjacent)."""
    others = [v for v in adj if v not in (s, t)]
    for k in range(len(others) + 1):
        for S in combinations(others, k):
            if not connected_without(adj, S, s, t):
                return k, S
    raise ValueError("s and t are adjacent")


def dfs(adj, root):
    """Depth-first search with the neighbours in increasing order: the order, the parents, and the numbers 1, 2, ..."""
    order, parent = [], {root: None}

    def visit(u):
        order.append(u)
        for v in adj[u]:
            if v not in parent:
                parent[v] = u
                visit(v)

    visit(root)
    return order, parent, {v: i + 1 for i, v in enumerate(order)}


def edge(c, p, q, color="ink", width: float = style.VECTOR, dash="solid"):
    c.segment(p, q, color=color, width=width, dash=dash)


def arc(c, p, q, color="ink", width: float = style.VECTOR, gap: float = 0.09, dash="solid", bend: float = 0.0):
    """A directed arc from p to q that starts and stops `gap` short of the two dots, straight or bent to the left."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    if not bend:
        a = (p[0] + gap * ux, p[1] + gap * uy)
        b = (q[0] - gap * ux, q[1] - gap * uy)
        c.arrow(a, b, color=color, width=width, dash=dash)
        return
    mid = ((p[0] + q[0]) / 2 - bend * dy, (p[1] + q[1]) / 2 + bend * dx)
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * mid[0] + t * t * q[0],
            (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * mid[1] + t * t * q[1]) for t in [i / 40 for i in range(41)]]
    lo = next(i for i, x in enumerate(pts) if math.dist(x, p) >= gap)
    hi = max(i for i, x in enumerate(pts) if math.dist(x, q) >= gap)
    c.path(pts[lo:hi], color=color, width=width, dash=dash)
    c.arrow(pts[hi - 1], pts[hi], color=color, width=width)


# The graph of fig:kcon-blocks, fig:kcon-block-tree and fig:kcon-lowpoint: twelve vertices a to l in five blocks,
# the triangle abc, the 4-cycle cdef with the chord ce, the edge eg, the 4-cycle ghij and the triangle ekl. The
# ExampleBlocks of examples/D3/connectivity has the same graph, with a = 0, ..., l = 11.
G1_NAMES = "abcdefghijkl"
G1_BLOCKS = [[(0, 1), (1, 2), (0, 2)], [(2, 3), (3, 4), (4, 5), (5, 2), (2, 4)], [(4, 6)],
             [(6, 7), (7, 8), (8, 9), (9, 6)], [(4, 10), (10, 11), (11, 4)]]
G1_EDGES = [e for b in G1_BLOCKS for e in b]
G1_POS = {0: (-0.9, 1.0), 1: (-0.9, -0.2), 2: (0.0, 0.4), 3: (0.8, 1.1), 4: (1.6, 0.4), 5: (0.8, -0.3),
          6: (2.5, 0.4), 7: (3.1, 1.0), 8: (3.7, 0.4), 9: (3.1, -0.2), 10: (1.2, -0.95), 11: (2.0, -0.95)}
__all__ += ["G1_NAMES", "G1_BLOCKS", "G1_EDGES", "G1_POS"]


# Matchings by brute force, for the figures of Chapter 2. A matching is a set of edges, each a pair (u, v).
def nu(adj, vs=None):
    """The largest size of a matching of the graph adj inside the vertex set vs (all vertices by default)."""
    vs = frozenset(adj if vs is None else vs)
    memo = {}

    def best(left):
        if not left:
            return 0
        if left in memo:
            return memo[left]
        v = min(left, key=str)
        out = best(left - {v})
        for w in adj[v]:
            if w in left and w != v:
                out = max(out, 1 + best(left - {v, w}))
        memo[left] = out
        return out

    return best(vs)


def is_matching(adj, m):
    ends = [x for e in m for x in e]
    return len(ends) == len(set(ends)) and all(v in adj[u] for u, v in m)


def odd_count(adj, S):
    """odd(G - S): the number of components of G - S with an odd number of vertices."""
    return sum(len(cpt) % 2 for cpt in components(adj, S))


def deficiency(adj):
    """The largest value of odd(G - S) - |S| over all sets S, by trying every set."""
    vs = sorted(adj, key=str)
    return max(odd_count(adj, S) - len(S) for k in range(len(vs) + 1) for S in combinations(vs, k))


def gallai_edmonds(adj):
    """The sets D, A and C by their definitions: D is the set of the vertices that some maximum matching misses."""
    full = nu(adj)
    D = {v for v in adj if nu(adj, set(adj) - {v}) == full}
    A = {v for v in adj if v not in D and any(w in D for w in adj[v])}
    return D, A, set(adj) - D - A


def factor_critical(adj, vs=None):
    vs = set(adj if vs is None else vs)
    return all(2 * nu(adj, vs - {v}) == len(vs) - 1 for v in vs)


__all__ += ["deficiency", "factor_critical", "gallai_edmonds", "is_matching", "nu", "odd_count"]
