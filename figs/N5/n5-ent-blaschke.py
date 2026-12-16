"""N5, Chapter 11, fig:ent-blaschke.

The level curves |B| = 0.05, 0.15, 0.4 and 0.8 of the Blaschke product B of degree 3 with the zeros 0.5,
-0.4 + 0.4i and -0.2 - 0.6i (dots). For the two smaller levels each curve has three closed parts, one around each
zero. The curves |B| = 0.4 and 0.8 are single closed curves around all three zeros, and the second is close to the
unit circle, where |B| = 1.

The method: the program samples |B| on a grid, finds the level curves by marching squares and joins the pieces into
closed polylines. It checks that |B| = 0.05 and 0.15 have three closed components, one around each zero, and that
|B| = 0.4 and 0.8 have one, around all three zeros.
"""

import cmath
import math

from mhb.figlib import FULL, figure

ZEROS = (0.5 + 0j, -0.4 + 0.4j, -0.2 - 0.6j)
LEVELS = (0.05, 0.15, 0.4, 0.8)
K = 260
H = 2.2 / K


def b(z):
    v = 1 + 0j
    for a in ZEROS:
        v *= (z - a) / (1 - a.conjugate() * z)
    return v


GRID = [[abs(b(complex(-1.1 + i * H, -1.1 + j * H))) for j in range(K + 1)] for i in range(K + 1)]


def xy(i, j):
    return (-1.1 + i * H, -1.1 + j * H)


def contour(c):
    """Marching squares for |B| = c. Each piece joins two grid edges; the pieces are chained into polylines."""
    def cut(p, q):
        (i0, j0), (i1, j1) = p, q
        v0, v1 = GRID[i0][j0], GRID[i1][j1]
        s = (c - v0) / (v1 - v0)
        x0, y0 = xy(i0, j0)
        x1, y1 = xy(i1, j1)
        return (x0 + s * (x1 - x0), y0 + s * (y1 - y0))

    links = {}
    pos = {}
    for i in range(K):
        for j in range(K):
            corners = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            edges = []
            for e in range(4):
                p, q = corners[e], corners[(e + 1) % 4]
                if (GRID[p[0]][p[1]] < c) != (GRID[q[0]][q[1]] < c):
                    key = (min(p, q), max(p, q))
                    pos[key] = cut(p, q)
                    edges.append(key)
            if len(edges) == 2:
                pairs = [edges]
            elif len(edges) == 4:
                mid = abs(b(complex(*xy(i, j)) + complex(H / 2, H / 2)))
                low0 = GRID[i][j] < c
                if (mid < c) == low0:
                    pairs = [[edges[0], edges[1]], [edges[2], edges[3]]]
                else:
                    pairs = [[edges[1], edges[2]], [edges[3], edges[0]]]
            else:
                pairs = []
            for u, v in pairs:
                links.setdefault(u, []).append(v)
                links.setdefault(v, []).append(u)
    seen = set()
    loops = []
    for start in links:
        if start in seen:
            continue
        loop = [start]
        seen.add(start)
        prev, cur = None, start
        while True:
            nxt = [w for w in links[cur] if w != prev]
            assert len(links[cur]) == 2
            w = nxt[0]
            if w == start:
                break
            seen.add(w)
            loop.append(w)
            prev, cur = cur, w
        loops.append([pos[k] for k in loop])
    return loops


def inside(pt, poly):
    x, y = pt
    n = len(poly)
    res = False
    for k in range(n):
        (x0, y0), (x1, y1) = poly[k], poly[(k + 1) % n]
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            res = not res
    return res


CURVES = {c: contour(c) for c in LEVELS}
for c in LEVELS:
    for loop in CURVES[c]:
        assert max(math.hypot(*p) for p in loop) < 1
        assert all(abs(abs(b(complex(*p))) - c) < 0.01 for p in loop)
ZPTS = [(a.real, a.imag) for a in ZEROS]
for c in LEVELS[:2]:
    assert len(CURVES[c]) == 3
    for loop in CURVES[c]:
        assert sum(inside(z, loop) for z in ZPTS) == 1
for c in LEVELS[2:]:
    assert len(CURVES[c]) == 1 and all(inside(z, CURVES[c][0]) for z in ZPTS)
ALT = ("The unit circle with three dots inside, at 0.5, -0.4 + 0.4i and -0.2 - 0.6i. Around each dot small closed "
       "curves for the levels 0.05 and 0.15. The levels 0.4 and 0.8 are each one loop around all three dots, and the "
       "loop for 0.8 is close to the circle.")


@figure("n5-ent-blaschke", size=(FULL * 0.42, 2.1), aspect="equal", alt=ALT)
def blaschke(a):
    a.view(-1.15, 1.15, -1.15, 1.15)
    a.circle((0, 0), 1, color="ink", width=1.0)
    for c, col in zip(LEVELS, ("series1", "series2", "series3", "series4")):
        for loop in CURVES[c]:
            a.curve(loop + [loop[0]], color=col, width=0.8)
    for z in ZPTS:
        a.point(z, color="ink", r=1.6)
