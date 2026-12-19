"""N2, Chapter 7, fig:ext-critical-points.

The function f(x, y) = x^3 - 3x + y^3 - 3y over the square |x|, |y| <= 2. Panel (a) shows its graph, scaled by 1/4
in height, as a mesh of small patches. Panel (b) shows its level curves for the values -3.5, -3, -2, ..., 3, 3.5, with the
four critical points: a minimum at (1, 1), a maximum at (-1, -1) and two saddles at (1, -1) and (-1, 1).

The method: the program checks that the gradient (3x^2 - 3, 3y^2 - 3) vanishes at the four points, that the values
there are -4, 4, 0 and 0, and that the level curves lie on their levels. The level curves come from marching squares
on a grid of 81 by 81 cells.
"""

import numpy as np

from _surf import Mesh
from mhb.figlib import FULL, figure

f = lambda x, y: x ** 3 - 3 * x + y ** 3 - 3 * y
grad = lambda x, y: (3 * x * x - 3, 3 * y * y - 3)
POINTS = {(1, 1): -4, (-1, -1): 4, (1, -1): 0, (-1, 1): 0}
for (x, y), v in POINTS.items():
    assert grad(x, y) == (0, 0) and f(x, y) == v
LEVELS = [-3.5, -3, -2, -1, 0, 1, 2, 3, 3.5]
SCALE = 0.25


def contour(f, x0, x1, y0, y1, c, n=81):
    """The level curve f = c over the box, by marching squares, as a list of polylines."""
    xs, ys = np.linspace(x0, x1, n + 1), np.linspace(y0, y1, n + 1)
    z = np.array([[f(x, y) - c for y in ys] for x in xs])
    pos = z >= 0
    pt = {}

    def cross(e):
        if e not in pt:
            kind, i, j = e
            i2, j2 = (i + 1, j) if kind == "h" else (i, j + 1)
            s = z[i, j] / (z[i, j] - z[i2, j2])
            pt[e] = (xs[i] + s * (xs[i2] - xs[i]), ys[j] + s * (ys[j2] - ys[j]))
        return e

    links = {}
    for i in range(n):
        for j in range(n):
            corners = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            edges = [("h", i, j), ("v", i + 1, j), ("h", i, j + 1), ("v", i, j)]
            cut = [edges[k] for k in range(4) if pos[corners[k]] != pos[corners[(k + 1) % 4]]]
            if len(cut) == 2:
                pairs = [(cut[0], cut[1])]
            elif len(cut) == 4:
                mid = f((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2) >= c
                b, r, t, l = edges
                pairs = [(b, r), (t, l)] if mid == pos[i, j] else [(b, l), (t, r)]
            else:
                pairs = []
            for p, q in pairs:
                links.setdefault(cross(p), []).append(cross(q))
                links.setdefault(q, []).append(p)
    seen, lines = set(), []
    starts = [e for e in links if len(links[e]) == 1] + list(links)
    for s in starts:
        if s in seen:
            continue
        line, e = [s], s
        seen.add(s)
        while True:
            nxt = [q for q in links[e] if q not in seen]
            if not nxt:
                break
            e = nxt[0]
            seen.add(e)
            line.append(e)
        if len(links[s]) == 2 and s in links[line[-1]] and len(line) > 2:
            line.append(s)
        lines.append([pt[e] for e in line])
    return lines


CURVES = {c: contour(f, -2, 2, -2, 2, c) for c in LEVELS}
for c, lines in CURVES.items():
    for line in lines:
        for x, y in line:
            assert abs(f(x, y) - c) < 0.02

ALT = ("Left: a surface over a square with a peak near one corner, a pit near the opposite corner, and two saddles "
       "between them. Right: its level curves. Small closed loops surround the maximum at (-1, -1) and the minimum "
       "at (1, 1); at the two saddles (1, -1) and (-1, 1) the level curve of the value 0 crosses itself.")

N = 14


@figure("n2-critical-points", size=(FULL, 2.6), panels=2, view=(-55, 30), share=False, alt=ALT)
def critical_points(a, b):
    mesh = Mesh(a)
    mesh.axes((2.6, 2.6, 2.3))
    g = np.linspace(-2, 2, N + 1)
    for i in range(N):
        for j in range(N):
            quad = [(g[i], g[j]), (g[i + 1], g[j]), (g[i + 1], g[j + 1]), (g[i], g[j + 1])]
            mesh.cell([(x, y, SCALE * f(x, y)) for x, y in quad], fill="accent", k=0.55, opacity=0.9, width=0.3)
    mesh.draw()
    for (x, y), v in POINTS.items():
        a.point((x, y, SCALE * v))
    a.caption = "the graph, scaled by $1/4$ in height"
    b.camera = None
    b.axes(-2.2, 2.2, -2.2, 2.2, xticks=(-1, 1), yticks=(-1, 1))
    for c, lines in CURVES.items():
        for line in lines:
            b.path(line, color="accent" if c == 0 else "muted", width=0.8 if c == 0 else 0.5)
    for p, word, pos in (((1, 1), "min", "above right"), ((-1, -1), "max", "below left"),
                         ((1, -1), "saddle", "right"), ((-1, 1), "saddle", "left")):
        b.point(p)
        b.label(p, word, pos=pos, size="footnotesize", math=False, halo=True, gap=4)
    b.caption = "level curves and critical points"
