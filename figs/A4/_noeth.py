"""Helpers for the figures of A4, Chapter 11: monomial ideals as sets of exponent vectors.

A figure program imports this file with `from _noeth import ...`. The functions mirror the Go package
examples/A4/monomial: a monomial is a tuple of exponents, it lies in the ideal of a list of generators exactly when one
of them divides it, the minimal generators are the ones that no other generator divides, and the standard monomials
are the vectors of a box that no generator divides.
"""

from __future__ import annotations

from itertools import product


def divides(a, b) -> bool:
    return all(x <= y for x, y in zip(a, b))


def member(gens, m) -> bool:
    return any(divides(g, m) for g in gens)


def minimal(gens):
    """The minimal generators, sorted, each once (MinimalGenerators in Go)."""
    out = {tuple(g) for i, g in enumerate(gens)
           if not any(divides(h, g) and (tuple(h) != tuple(g) or j < i) for j, h in enumerate(gens) if j != i)}
    return sorted(out)


def standard(gens, box):
    """The vectors of the box [0, box_1) x ... x [0, box_n) that no generator divides."""
    return [m for m in product(*(range(b) for b in box)) if not member(gens, m)]


def staircase_region(gens, xmax: float, ymax: float, d: float = 0.3):
    """The outline of the monomials of a monomial ideal of F[x, y] inside [0, xmax] x [0, ymax], pushed out by d so
    that the points on the boundary lie inside it, but never past the axes. gens must be the minimal generators."""
    g = sorted(gens)                      # a increases, so b decreases
    pts = [(g[0][0] - d, ymax)]
    for i, (a, b) in enumerate(g):
        pts.append((a - d, b - d))
        if i + 1 < len(g):
            pts.append((g[i + 1][0] - d, b - d))
    pts += [(xmax, g[-1][1] - d), (xmax, ymax)]
    return [(max(x, 0.0), max(y, 0.0)) for x, y in pts]       # the sides on the axes stay on the axes


def staircase_line(gens, xmax: float, ymax: float, d: float = 0.3):
    """The staircase alone: the outline of staircase_region without the two sides at the edge of the box."""
    return staircase_region(gens, xmax, ymax, d)[:-1]


def monomial(m, names=("x", "y", "z")) -> str:
    """The monomial x^a y^b ... in TeX, 1 for the zero vector."""
    s = ""
    for v, e in zip(names, m):
        if e == 1:
            s += v
        elif e > 1:
            s += f"{v}^{{{e}}}" if e > 9 else f"{v}^{e}"
    return s or "1"
