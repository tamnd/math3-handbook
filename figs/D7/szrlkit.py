"""Helpers for the figures of D7 Chapter 4 (Szemerédi's regularity lemma): the random graph with hidden groups, the
density of a pair of vertex sets, the energy of a partition, and pictures of matrices and of blocks.

A graph is its adjacency matrix, a list of lists of 0 and 1. The random numbers are those of examples/D7/regularity.
"""

from __future__ import annotations

from mhb.figlib import style

BLOCKS = [[0.9, 0.5, 0.1], [0.5, 0.1, 0.8], [0.1, 0.8, 0.4]]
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


def hidden(p, size, seed):
    """The graph Hidden(p, size, seed) of the Go package, and the group of each vertex."""
    r = Rand(seed)
    n = len(p) * size
    group = [v // size for v in range(n)]
    for v in range(n - 1, 0, -1):
        w = int(r.float() * (v + 1))
        group[v], group[w] = group[w], group[v]
    g = [[0] * n for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, n):
            if r.float() < p[group[u]][group[v]]:
                g[u][v] = g[v][u] = 1
    return g, group


def opening():
    """The graph with 60 vertices of the opening example, and its three hidden groups."""
    g, group = hidden(BLOCKS, 20, 1)
    return g, [[v for v in range(60) if group[v] == i] for i in range(3)]


def edges(g, a, b):
    return sum(g[u][v] for u in a for v in b)


def density(g, a, b):
    return edges(g, a, b) / (len(a) * len(b))


def energy(g, parts):
    n = len(g)
    return sum(len(a) * len(b) * density(g, a, b) ** 2 for a in parts for b in parts) / n ** 2


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def matrix(c, m, rows, cols, r=1.0):
    """The ones of the matrix m as small squares, the first row on top. The view must be 0..len(cols), 0..len(rows)."""
    h = len(rows)
    for i, u in enumerate(rows):
        j = 0
        while j < len(cols):
            if not m[u][cols[j]]:
                j += 1
                continue
            k = j
            while k < len(cols) and m[u][cols[k]]:
                k += 1
            c.region(rect(j, k, h - i - r, h - i), color="ink", k=0.0)   # one run of ones
            j = k


def frame(c, x0, x1, y0, y1, color="ink", width=None):
    c.path(rect(x0, x1, y0, y1), color=color, width=width or style.VECTOR, closed=True)


def letters(canvases, x, y):
    """The letters (a), (b), ... of the panels, below each picture."""
    for c, t in zip(canvases, "abcd"):
        c.text((x, y), f"({t})", size="footnotesize")


def pair(p, seed):
    """A random pair (A, B) as a matrix: the cell (u, v) is 1 with the probability p(u, v), 32 rows and 32 columns."""
    r = Rand(seed)
    return [[int(r.float() < p(u, v)) for v in range(32)] for u in range(32)]


def two_way(m, xs, ys):
    """The four densities of the pair m after a cut of the rows by xs and of the columns by ys."""
    xc = [u for u in range(len(m)) if u not in xs]
    yc = [v for v in range(len(m[0])) if v not in ys]
    return [[density(m, a, b) for b in (ys, yc)] for a in (xs, xc)]
