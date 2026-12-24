"""Helpers for the figures of D7 Chapter 11 (Graph limits): samples of graphs with the random numbers of the Go package
examples/D7/limits, pictures of matrices at a place of a canvas, and densities of small graphs in step functions.

A graph is its adjacency matrix, a list of lists of 0 and 1. A step function has blocks of equal length and is the
matrix of its values. Pictures have the first row on top.
"""

from __future__ import annotations

from mhb.figlib import style

MASK = (1 << 64) - 1


class Rand:
    """The generator splitmix64, with the same numbers as the type Rand of the Go package."""

    def __init__(self, seed):
        self.state = seed

    def float(self):
        self.state = (self.state + 0x9e3779b97f4a7c15) & MASK
        z = self.state
        z = ((z ^ z >> 30) * 0xbf58476d1ce4e5b9) & MASK
        z = ((z ^ z >> 27) * 0x94d049bb133111eb) & MASK
        z ^= z >> 31
        return (z >> 11) / (1 << 53)


def sample(w, n, seed):
    """The graph Sample(w, n, r) of the Go package and its points."""
    r = Rand(seed)
    x = [r.float() for _ in range(n)]
    g = [[0] * n for _ in range(n)]
    for j in range(n):
        for i in range(j):
            if r.float() < w(x[i], x[j]):
                g[i][j] = g[j][i] = 1
    return g, x


def folded(n):
    """The folded half graph F_n: i and j are adjacent if i + j > n."""
    return [[int(i != j and i + j + 2 > n) for j in range(n)] for i in range(n)]


def growing(n, seed):
    """The growing graph: the vertex j is joined to each older vertex i with the probability i / j."""
    r = Rand(seed)
    g = [[0] * n for _ in range(n)]
    for j in range(n):
        for i in range(j):
            if r.float() * (j + 1) < i + 1:
                g[i][j] = g[j][i] = 1
    return g


def edge_density(g):
    return sum(map(sum, g)) / len(g) ** 2


def triangle_density(g):
    """The density of the triangle in a graph; the rows are bit masks."""
    n = len(g)
    bits = [sum(1 << j for j in range(n) if row[j]) for row in g]
    return sum((bits[i] & bits[j]).bit_count() for i in range(n) for j in range(n) if g[i][j]) / n ** 3


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def frame(c, x0, x1, y0, y1, color="ink", width=None):
    c.path(rect(x0, x1, y0, y1), color=color, width=width or style.AXIS, closed=True)


def runs(row):
    """The maximal runs (j, k, value) of equal values in a row, without the zeros."""
    j = 0
    while j < len(row):
        k = j
        while k < len(row) and row[k] == row[j]:
            k += 1
        if row[j]:
            yield j, k, row[j]
        j = k


def outlines(m):
    """The closed outlines of the cells with the value 1 in a matrix of 0 and 1, each as (signed area, corners (i, j)).

    Cells that meet only in a corner belong to different outlines. The area is negative for the outline of a hole.
    """
    n = len(m)
    black = {(i, j) for i in range(n) for j in range(n) if m[i][j]}
    out = {}                        # start of an edge -> [(end, cell)], with the cell on the right of the edge
    for i, j in sorted(black):
        for side, p, q in (((i - 1, j), (i, j), (i, j + 1)), ((i, j + 1), (i, j + 1), (i + 1, j + 1)),
                           ((i + 1, j), (i + 1, j + 1), (i + 1, j)), ((i, j - 1), (i + 1, j), (i, j))):
            if side not in black:
                out.setdefault(p, []).append((q, (i, j)))
    loops = []
    while out:
        p = start = next(iter(out))
        cell, loop = None, []
        while p in out and (p != start or not loop or cell in [c for _, c in out[p]]):
            edges = out[p]
            e = next((e for e in edges if e[1] == cell), edges[0])
            edges.remove(e)
            if not edges:
                del out[p]
            loop.append(p)
            p, cell = e
        assert p == start
        area = sum(a[1] * b[0] - b[1] * a[0] for a, b in zip(loop, loop[1:] + loop[:1], strict=True)) / 2
        turns = [b for a, b, d in zip(loop[-1:] + loop[:-1], loop, loop[1:] + loop[:1], strict=True)
                 if (b[0] - a[0], b[1] - a[1]) != (d[0] - b[0], d[1] - b[1])]
        loops.append((area, turns))
    assert sum(a for a, _ in loops) == len(black)
    return loops


def shade(c, m, x0, y1, side):
    """The matrix m of values in [0, 1] as a square with the upper left corner (x0, y1): 0 is white and 1 is black.

    A matrix of 0 and 1 is drawn by its outlines, large ones first and holes in white, so there is no light seam
    between two black cells. In other matrices each run of equal values in a row is a rectangle,
    which reaches a little under the row below.
    """
    n = len(m)
    h = side / n
    if all(v in (0, 1) for row in m for v in row):
        for area, turns in sorted(outlines(m), key=lambda s: -abs(s[0])):
            c.region([(x0 + j * h, y1 - i * h) for i, j in turns], color="ink", k=0.0 if area > 0 else 1.0)
    else:
        for i, row in enumerate(m):
            for j, k, v in runs(row):
                low = i + 1.2 if i + 1 < n and all(m[i + 1][j:k]) else i + 1
                c.region(rect(x0 + j * h, x0 + k * h, y1 - low * h, y1 - i * h), color="ink", k=1 - v)
    frame(c, x0, x0 + side, y1 - side, y1)
