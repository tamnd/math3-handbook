"""Helpers for the figures of D3 Chapter 9 (directed graphs and tournaments): a dot, reachability, strong components,
scores and kings, by their definitions. A directed graph is a list of arcs (u, v) on the vertices 0, ..., n - 1 or
on any hashable names.
"""

from __future__ import annotations

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import arc, edge, ring  # noqa: E402,F401


def dot(c, p, color=None, label=None, pos="auto", hollow=False, r=2.4, size=""):
    """A vertex: filled in series `color`, or ink, or hollow."""
    c.point(p, label, pos=pos, color=f"series{color}" if color else "ink", hollow=hollow, r=r, lcolor="ink",
            size=size)


def out_nbrs(arcs):
    out = {}
    for u, v in arcs:
        out.setdefault(u, set()).add(v)
        out.setdefault(v, set())
    return out


def reach(arcs, s):
    """The set of the vertices that s reaches, s included."""
    out = out_nbrs(arcs)
    seen, todo = {s}, [s]
    while todo:
        for w in out.get(todo.pop(), ()):
            if w not in seen:
                seen.add(w)
                todo.append(w)
    return seen


def strong_components(arcs, vertices):
    """The classes of mutual reachability, as a list of frozensets."""
    r = {v: reach(arcs, v) for v in vertices}
    comps = []
    for v in vertices:
        c = frozenset(w for w in vertices if w in r[v] and v in r[w])
        if c not in comps:
            comps.append(c)
    return comps


def is_strong(arcs, vertices):
    return len(strong_components(arcs, vertices)) == 1


def is_tournament(arcs, vertices):
    pairs = [frozenset(a) for a in arcs]
    return len(set(pairs)) == len(pairs) and set(pairs) == {frozenset(p) for p in combinations(vertices, 2)}


def scores(arcs, vertices):
    return {v: sum(1 for u, _ in arcs if u == v) for v in vertices}


def kings(arcs, vertices):
    out = out_nbrs(arcs)
    return [v for v in vertices
            if all(w == v or w in out[v] or any(w in out[x] for x in out[v]) for w in vertices)]


def longest_path(arcs, vertices):
    """The largest number of vertices of a directed path, by search (small graphs only)."""
    out = out_nbrs(arcs)
    best = 0

    def go(v, seen):
        nonlocal best
        best = max(best, len(seen))
        for w in out.get(v, ()):
            if w not in seen:
                go(w, seen | {w})

    for v in vertices:
        go(v, {v})
    return best


def loop(c, p, angle, r=0.16, color="ink", width=None, gap=0.09):
    """A loop at p: a circle of radius r outside p in the direction `angle` (degrees), run counterclockwise, with an
    arrowhead where it comes back to the dot."""
    import math
    from mhb.figlib import style
    width = width or style.VECTOR
    a = math.radians(angle)
    cx, cy = p[0] + r * math.cos(a), p[1] + r * math.sin(a)
    # The loop leaves and enters the dot at the angles where the circle meets the circle of radius gap around p.
    t = math.degrees(math.acos(gap / (2 * r)))
    back = angle + 180
    a0, a1 = back + t, back - t + 360
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / 60)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / 60)))
           for i in range(61)]
    c.path(pts[:-1], color=color, width=width)
    c.arrow(pts[-3], pts[-1], color=color, width=width)
    return (cx + r * math.cos(a), cy + r * math.sin(a))
