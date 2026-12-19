"""Helpers for the surfaces of N2: one path for each cell of a mesh, so that the pictures stay small.

polygon3 of mhb.figlib puts each cell of a mesh in a binary space partition, and it draws each edge of each cell as
a segment of its own. On a curved mesh the partition cuts the cells and the edges into many pieces, and each inner
edge is drawn twice, so a mesh of 200 cells gives a picture of more than a megabyte. For one surface seen from one
side the order of the cells by the depth of their centres is enough (the painter's order). A Mesh collects the
cells and the segments, sorts them from back to front and draws each cell as one filled path with its outline.
A segment can be cut into pieces, so that each piece finds its own place in the order; pieces that come one after
the other in the order are joined again into one path.

hidden() finds the cells of an opaque surface that the cells drawn after them cover completely. It paints the cells
in their order into a fine grid of pixels; a cell that owns no pixel at the end adds nothing to the picture.
"""

from __future__ import annotations

import numpy as np

from mhb.figlib import style
from mhb.figlib.tikz import FILL, tint


class Mesh:
    def __init__(self, canvas):
        self.c = canvas
        self.cam = canvas.camera
        self.items: list = []

    def depth(self, pts) -> float:
        return float(self.cam.depth(np.mean(np.asarray(pts, float), axis=0)))

    def cell(self, pts, fill="accent", k: float = 0.8, opacity: float | None = 0.75, edge="muted",
             width: float = style.CONSTR, bias: float = 0.0):
        """A cell of a surface, with the fill and the outline of polygon3. bias moves it toward the eye in the order."""
        pts = np.asarray(pts, float)
        self.items.append((self.depth(pts) + bias, len(self.items), "cell", pts,
                           (edge, width, tint(fill, k), opacity)))

    def segment(self, p, q, color="ink", width: float = style.VECTOR, dash: str = "solid", arrow: bool = False,
                pieces: int = 1, bias: float = 0.0):
        """A segment in the order, cut into `pieces`. bias moves it toward the eye, so that a line on the surface
        comes after the cells that touch it."""
        p, q = np.asarray(p, float), np.asarray(q, float)
        for i in range(pieces):
            a, b = p + (q - p) * i / pieces, p + (q - p) * (i + 1) / pieces
            self.items.append((self.depth([a, b]) + bias, len(self.items), "seg", [a, b],
                               (color, width, dash, arrow and i == pieces - 1)))

    def curve(self, pts, color="ink", width: float = style.VECTOR, dash: str = "solid", bias: float = 0.0):
        """A polyline as one item of the order, at the depth of its centre."""
        pts = [np.asarray(p, float) for p in pts]
        self.items.append((self.depth(pts) + bias, len(self.items), "seg", pts, (color, width, dash, False)))

    def seen_curve(self, pts, seen, bias: float | None = None, **kw):
        """A polyline cut into runs by seen(midpoint of a piece). The runs that are seen come after everything else.
        A run that is hidden takes its place in the order as one item, or, if bias is given, piece by piece, each
        piece moved toward the eye by bias (so that it comes after the cell it lies on)."""
        pts = [np.asarray(p, float) for p in pts]
        flags = [bool(seen((p + q) / 2)) for p, q in zip(pts, pts[1:])]
        start = 0
        for k in range(1, len(flags) + 1):
            if k == len(flags) or flags[k] != flags[start]:
                if flags[start] or bias is None:
                    self.curve(pts[start:k + 1], bias=1e3 if flags[start] else 0.0, **kw)
                else:
                    self.polyline(pts[start:k + 1], bias=bias, **kw)
                start = k

    def polyline(self, pts, **kw):
        for p, q in zip(pts, pts[1:]):
            self.segment(p, q, **kw)

    def axes(self, length=1.0, labels=("x", "y", "z"), origin=(0, 0, 0), color="muted", pieces: int = 16):
        """The axes of axes3, each cut into pieces that take their place among the cells."""
        o = np.asarray(origin, float)
        L = length if isinstance(length, (tuple, list)) else (length,) * 3
        for k in range(3):
            e = np.zeros(3)
            e[k] = L[k]
            self.segment(o, o + e, color=color, width=style.AXIS, arrow=True, pieces=pieces)
            if labels and labels[k]:
                self.c.label(o + e, labels[k], pos="auto", color=color)

    def draw(self):
        run: list | None = None

        def flush():
            if run:
                pts, (color, width, dash, tip) = run
                self.c.path(pts, color=color, width=width, dash=dash, arrow="->" if tip else "", layer=FILL)

        for _, _, kind, pts, st in sorted(self.items, key=lambda it: (it[0], it[1])):
            if kind == "seg":
                if run and run[1][:3] == st[:3] and not run[1][3] and np.allclose(run[0][-1], pts[0]):
                    run[0].extend(pts[1:])
                    run[1] = st
                    continue
                flush()
                run = [list(pts), st]
            else:
                flush()
                run = None
                edge, width, fill, opacity = st
                self.c.path(pts, color=edge, width=width, closed=True, fill=fill, opacity=opacity, layer=FILL)
        flush()


def hidden(polys, res: int = 3000) -> set[int]:
    """The indices of the polygons (2D, in drawing order from back to front, all opaque) that the later ones cover."""
    allp = np.concatenate([np.asarray(p, float) for p in polys])
    lo, hi = allp.min(axis=0), allp.max(axis=0)
    s = res / max(hi - lo)
    w, h = int((hi[0] - lo[0]) * s) + 2, int((hi[1] - lo[1]) * s) + 2
    owner = np.full((h, w), -1, int)
    for n, poly in enumerate(polys):
        P = (np.asarray(poly, float) - lo) * s
        x0, y0 = np.floor(P.min(axis=0)).astype(int)
        x1, y1 = np.ceil(P.max(axis=0)).astype(int)
        xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        inside = np.zeros(xs.shape, bool)
        for (ax, ay), (bx, by) in zip(P, np.roll(P, -1, axis=0)):   # crossing number
            if ay == by:
                continue
            c = (ay > ys) != (by > ys)
            inside ^= c & (xs < ax + (ys - ay) * (bx - ax) / (by - ay))
        sub = owner[y0:y1 + 1, x0:x1 + 1]
        sub[inside[:sub.shape[0], :sub.shape[1]]] = n
    return set(range(len(polys))) - set(np.unique(owner).tolist())


def over_graph(f, eye, box: float = 1.0, step: float = 0.004):
    """A test for seen_curve: whether the ray from a point toward the eye stays on one side of the graph of f
    over the square |x|, |y| <= box (the camera of figlib looks from far away along -eye)."""
    def seen(p):
        side = np.sign(p[2] - f(p[0], p[1]))
        t = step
        while True:
            x, y, z = p + t * eye
            if abs(x) > box or abs(y) > box:
                return True
            if np.sign(z - f(x, y)) != side:
                return False
            t += step
    return seen
