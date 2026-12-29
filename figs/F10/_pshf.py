"""Helpers for the figures of F10, Chapter 1: directed graphs as presheaves, and their sieves.

A directed graph is a presheaf on the category with two objects V and E and two arrows s, t: V → E besides the
identities. The helper `Graph` holds the vertices and the edges (source, target) of a finite graph, and `draw_graph`
draws it: vertices as dots, edges as arrows that leave and enter at the edge of a dot. Parallel edges bend, and a loop
is a small circle. The sieves on E are the sets of arrows into E that are closed under composition on the right; the
function `sieves_on_e` lists them, and `classify` computes the truth value of each vertex and edge of a graph for a
subgraph.
"""

from __future__ import annotations

import math
from itertools import combinations, product

import numpy as np

from mhb.figlib import style

R = 0.09   # the space between a dot and the end of an arrow, in units of the drawing

# The arrows into E are 1_E, s, t. A sieve on E is closed under composition on the right: with 1_E it has all three.
INTO_E = ("1", "s", "t")


def sieves_on_e():
    """The sieves on E, as frozensets of names among 1, s, t: a set with 1 must contain s and t."""
    out = []
    for k in range(4):
        for S in combinations(INTO_E, k):
            S = frozenset(S)
            if "1" in S and not {"s", "t"} <= S:
                continue
            out.append(S)
    return out


class Graph:
    """A finite directed graph: vertices 0, ..., n-1, and edges as pairs (source, target)."""

    def __init__(self, n: int, edges):
        self.n = n
        self.edges = [tuple(e) for e in edges]

    def is_subgraph(self, verts, edges) -> bool:
        """The vertices `verts` and the edge indices `edges` form a subgraph: each edge has both ends in it."""
        return all(self.edges[e][0] in verts and self.edges[e][1] in verts for e in edges)

    def subgraphs(self):
        out = []
        for vm in product((0, 1), repeat=self.n):
            vs = frozenset(i for i in range(self.n) if vm[i])
            for em in product((0, 1), repeat=len(self.edges)):
                es = frozenset(i for i in range(len(self.edges)) if em[i])
                if self.is_subgraph(vs, es):
                    out.append((vs, es))
        return out

    def classify(self, verts, edges):
        """The truth values of the subgraph: a vertex gets True or False, an edge the sieve of the arrows f into E
        with e·f in the subgraph (e·1 = e, e·s its source, e·t its target)."""
        vv = {v: v in verts for v in range(self.n)}
        ev = {}
        for i, (a, b) in enumerate(self.edges):
            S = set()
            if i in edges:
                S.add("1")
            if a in verts:
                S.add("s")
            if b in verts:
                S.add("t")
            ev[i] = frozenset(S)
        return vv, ev

    def neg(self, verts, edges):
        """¬A: the vertices not in A, and the edges with no end in A."""
        nv = frozenset(v for v in range(self.n) if v not in verts)
        ne = frozenset(i for i, (a, b) in enumerate(self.edges) if a in nv and b in nv)
        return nv, ne


def _unit(d):
    return d / np.linalg.norm(d)


def draw_graph(c, pos, edges, color="ink", vcolor=None, ecolor=None, labels=None, elabels=None, bends=None,
               loops=None, dash=None, width=style.VECTOR, lpos=None, size="footnotesize", lr=0.17):
    """Draw a graph on the canvas c. pos lists the places of the vertices. vcolor and ecolor give a color for each
    vertex and edge, bends a bend for each edge (a fraction of its length, to its left), loops the direction in
    degrees of each loop, lr the radius of a loop, and dash a dash style for each edge. labels and elabels are TeX labels, or None."""
    pos = [np.asarray(p, float) for p in pos]
    for i, p in enumerate(pos):
        col = vcolor[i] if vcolor else color
        c.point(p, color=col, r=2.0)
        if labels and labels[i]:
            c.label(p, labels[i], pos=(lpos[i] if lpos else "auto"), color=col, size=size)
    for k, (a, b) in enumerate(edges):
        col = ecolor[k] if ecolor else color
        ds = dash[k] if dash else "solid"
        tex = elabels[k] if elabels else None
        if a == b:
            ang = math.radians(loops[k] if loops and loops[k] is not None else 90.0)
            u = np.array([math.cos(ang), math.sin(ang)])
            rr = lr
            center = pos[a] + (rr + 0.02) * u
            a0 = ang + math.pi + 0.75
            ts = np.linspace(a0, a0 + 2 * math.pi - 1.5, 50)
            pts = [center + rr * np.array([math.cos(x), math.sin(x)]) for x in ts]
            c.path(pts, color=col, width=width, dash=ds, arrow="->", smooth=True)
            if tex:
                c.label(center + rr * u, tex, pos=math.degrees(ang), color=col, size=size)
            continue
        p, q = pos[a], pos[b]
        d = _unit(q - p)
        n = np.array([-d[1], d[0]])
        bend = bends[k] if bends else 0.0
        L = np.linalg.norm(q - p)
        if bend == 0.0:
            s, t = p + R * d, q - R * d
            c.path([s, t], color=col, width=width, dash=ds, arrow="->")
            mid = (s + t) / 2
        else:
            ctrl = (p + q) / 2 + bend * L * n
            u0, u1 = _unit(ctrl - p), _unit(q - ctrl)
            s, t = p + R * u0, q - R * u1
            ts = np.linspace(0.0, 1.0, 40)
            pts = [(1 - x) ** 2 * s + 2 * x * (1 - x) * ctrl + x ** 2 * t for x in ts]
            c.path(pts, color=col, width=width, dash=ds, arrow="->", smooth=True)
            mid = 0.25 * s + 0.5 * ctrl + 0.25 * t
        if tex:
            sgn = 1.0 if bend >= 0 else -1.0
            c.label(mid, tex, pos=math.degrees(math.atan2(sgn * n[1], sgn * n[0])), color=col, size=size)
