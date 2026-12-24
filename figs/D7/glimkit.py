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


def shade(c, m, x0, y1, side):
    """The matrix m of values in [0, 1] as a square with the upper left corner (x0, y1): 0 is white and 1 is black.

    Each cell reaches a little under the cells to its right and below, which are drawn later, so no light seam is left.
    """
    n = len(m)
    h = side / n
    for i, row in enumerate(m):
        for j, k, v in runs(row):
            low = min(n, i + 1.2) if i + 1 < n and all(m[i + 1][l] for l in range(j, k)) else i + 1
            c.region(rect(x0 + j * h, x0 + k * h, y1 - low * h, y1 - i * h), color="ink", k=1 - v)
    frame(c, x0, x0 + side, y1 - side, y1)
