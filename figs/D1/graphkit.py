"""Helpers for the graph figures of D1, Chapters 9 to 14: places for the vertices, and a drawing of a graph.

A figure program imports this file with

    import os, sys
    sys.path.insert(0, os.path.dirname(__file__))
    from graphkit import ...

A vertex is a dot, an edge a straight segment. The label of a vertex sits outside the drawing, in the direction from
the centre of the drawing to the vertex, unless the program gives its own place. Edges to stress are drawn in the
accent colour and thicker; edges to play down are drawn light or dashed.
"""

from __future__ import annotations

import math
from itertools import combinations

from mhb.figlib import style

TAU = 2 * math.pi


def ring(n: int, r: float = 1.0, start: float = 90.0, cx: float = 0.0, cy: float = 0.0):
    """The corners of a regular n-gon of radius r, the first at the angle start (degrees), counter-clockwise."""
    return [(cx + r * math.cos(math.radians(start + 360.0 * k / n)), cy + r * math.sin(math.radians(start + 360.0 * k / n)))
            for k in range(n)]


def petersen(r_out: float = 1.0, r_in: float = 0.45, cx: float = 0.0, cy: float = 0.0):
    """The places and edges of the Petersen graph: outer 5-cycle 0..4, inner pentagram 5..9, spokes i - i+5."""
    pos = ring(5, r_out, cx=cx, cy=cy) + ring(5, r_in, cx=cx, cy=cy)
    edges = [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + \
            [(i, i + 5) for i in range(5)]
    return pos, edges


def complete(n: int):
    return list(combinations(range(n), 2))


def cycle(n: int):
    return [(i, (i + 1) % n) for i in range(n)]


def key(e):
    return tuple(sorted(e))


def graph_plot(c, pos, edges, labels=None, lpos=None, color="ink", width: float = style.VECTOR, accent=(),
         light=(), dashed=(), vcolor=None, hollow=(), r: float = 2.0, size: str = "", accent_color="accent"):
    """Draw a graph. pos is a list or dict of places, edges a list of pairs. labels is a list or dict of vertex labels
    (math), lpos a dict of label places that overrides the outward default. accent, light and dashed are sets of
    edges to draw in the accent colour, in light grey, or dashed. vcolor is a dict of vertex colours."""
    at = pos if isinstance(pos, dict) else dict(enumerate(pos))
    acc, lig, das = {key(e) for e in accent}, {key(e) for e in light}, {key(e) for e in dashed}
    for e in edges:
        p, q = at[e[0]], at[e[1]]
        k = key(e)
        if k in acc:
            c.segment(p, q, color=accent_color, width=style.CURVE + 0.4)
        elif k in lig:
            c.segment(p, q, color="light", width=width)
        elif k in das:
            c.segment(p, q, color="muted", width=style.CTRL, dash="dashed")
        else:
            c.segment(p, q, color=color, width=width)
    cx = sum(p[0] for p in at.values()) / len(at)
    cy = sum(p[1] for p in at.values()) / len(at)
    labs = labels if isinstance(labels, dict) else (dict(enumerate(labels)) if labels else {})
    for v, p in at.items():
        vc = (vcolor or {}).get(v, "ink")
        lab = labs.get(v)
        if lpos and v in lpos:
            where = lpos[v]
        else:
            dx, dy = p[0] - cx, p[1] - cy
            where = math.degrees(math.atan2(dy, dx)) if abs(dx) + abs(dy) > 1e-9 else "above"
        c.point(p, lab if lab is not None else None, pos=where, color=vc, hollow=v in hollow, r=r, size=size)
    return at
