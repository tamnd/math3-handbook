"""Helpers for the figures of D3 Chapter 7 (list coloring): a search for colorings from lists, the label of a list,
and a dot in the color that a vertex gets.

A list assignment is a dict from the vertex to its list, a tuple of colors. Color i (an integer from 1 to 5) is drawn
in series i, so that the figures read in grey print through the labels too.
"""

from __future__ import annotations

import os
import sys
from itertools import combinations, product

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency  # noqa: E402,F401


def neighbours(edges):
    nb = {}
    for u, v in edges:
        nb.setdefault(u, set()).add(v)
        nb.setdefault(v, set()).add(u)
    return nb


def list_coloring(edges, lists):
    """A coloring c with c[v] in lists[v] for all v and different colors on the ends of each edge, or None."""
    nb = neighbours(edges)
    order = sorted(lists, key=lambda v: len(lists[v]))
    c = {}

    def go(i):
        if i == len(order):
            return True
        v = order[i]
        for x in lists[v]:
            if all(c.get(w) != x for w in nb.get(v, ())):
                c[v] = x
                if go(i + 1):
                    return True
                del c[v]
        return False

    return dict(c) if go(0) else None


def proper_list(edges, lists, c):
    return all(c[v] in lists[v] for v in lists) and all(c[u] != c[v] for u, v in edges)


def choosable(edges, vertices, k, p):
    """Whether every choice of lists of size k from the colors 1, ..., p admits a coloring. The list of the first
    vertex is fixed to (1, ..., k), since the colors can be renamed."""
    subs = list(combinations(range(1, p + 1), k))
    rest = vertices[1:]
    for choice in product(subs, repeat=len(rest)):
        lists = {vertices[0]: subs[0]} | dict(zip(rest, choice))
        if list_coloring(edges, lists) is None:
            return False
    return True


def lst(colors, chosen=None):
    """The label of a list, {1, 2}, with the chosen color in bold."""
    return r"\{" + ",".join(rf"\mathbf{{{x}}}" if x == chosen else str(x) for x in colors) + r"\}"


def dot(c, p, color=None, label=None, pos="auto", hollow=False, r=2.6, size=""):
    """A vertex: filled in series `color` if it has a color, else ink, or hollow."""
    c.point(p, label, pos=pos, color=f"series{color}" if color else "ink", hollow=hollow, r=r, lcolor="ink",
            size=size)


# The near-triangulation of fig:lcol-near-triangulation and fig:lcol-thomassen-chord: the outer cycle v1, ..., v7
# (numbered 1 to 7), the chord v3 v6, the inner vertex a below the chord and the inner vertices b, c above it. The
# faces are listed as triangles; near_triangulation() checks that they form a near-triangulation.
NT_OUTER = [1, 2, 3, 4, 5, 6, 7]
NT_ANGLE = {1: 250, 2: 290, 3: 341, 4: 32, 5: 90, 6: 148, 7: 199}
NT_INNER = {"a": (0.0, -0.45), "b": (0.38, 0.42), "c": (-0.3, 0.66)}
NT_FACES = [("a", 1, 2), ("a", 2, 3), ("a", 3, 6), ("a", 6, 7), ("a", 7, 1),
            (3, 4, "b"), (4, 5, "b"), (5, "c", "b"), (5, 6, "c"), (6, 3, "c"), (3, "b", "c")]


def nt_pos(r=1.2):
    import math
    return {v: (r * math.cos(math.radians(t)), r * math.sin(math.radians(t))) for v, t in NT_ANGLE.items()} | NT_INNER


def faces_edges(faces):
    return sorted({tuple(sorted((f[i], f[(i + 1) % 3]), key=str)) for f in faces for i in range(3)}, key=str)


def near_triangulation(outer, faces):
    """Check the count of a near-triangulation: each inner edge lies on two triangles, each edge of the outer cycle
    on one, and Euler's formula n - m + f = 2 holds with the outer face."""
    edges = faces_edges(faces)
    count = {}
    for f in faces:
        for i in range(3):
            e = tuple(sorted((f[i], f[(i + 1) % 3]), key=str))
            count[e] = count.get(e, 0) + 1
    cyc = {tuple(sorted((outer[i], outer[(i + 1) % len(outer)]), key=str)) for i in range(len(outer))}
    vs = {v for f in faces for v in f}
    assert all(count[e] == (1 if e in cyc else 2) for e in edges)
    assert len(vs) - len(edges) + len(faces) + 1 == 2
    return edges


def chords(outer, edges):
    cyc = {frozenset((outer[i], outer[(i + 1) % len(outer)])) for i in range(len(outer))}
    on = set(outer)
    return [e for e in edges if e[0] in on and e[1] in on and frozenset(e) not in cyc]
