"""Helpers for the figures of D7 Chapter 3 (bipartite Turán problems): the lines of the Fano plane, a matrix of zeros and
ones as a board of cells, and the test for a rectangle.

A matrix is a list of columns, and a column is the set of the rows, numbered from 1, that hold a one.
"""

from __future__ import annotations

from itertools import combinations

FANO = [{1, 2, 3}, {1, 4, 5}, {1, 6, 7}, {2, 4, 6}, {2, 5, 7}, {3, 4, 7}, {3, 5, 6}]


def rectangles(columns):
    """The number of pairs of columns that share at least two rows."""
    return sum(len(a & b) > 1 for a, b in combinations(columns, 2))


def cell(x, y, w=1.0):
    """The corners of the square with side w around (x, y)."""
    h = w / 2
    return [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]


def board(c, columns, rows, color="accent"):
    """Draw the matrix: the cell of row i and column j has its center at (j, rows + 1 - i)."""
    n = len(columns)
    for j, col in enumerate(columns, 1):
        assert all(1 <= i <= rows for i in col)
        for i in col:
            c.region(cell(j, rows + 1 - i, 0.84), color=color, k=0.35)
    for i in range(rows + 1):
        c.segment((0.5, i + 0.5), (n + 0.5, i + 0.5), color="muted", width=0.4)
    for j in range(n + 1):
        c.segment((j + 0.5, 0.5), (j + 0.5, rows + 0.5), color="muted", width=0.4)
    for i in range(1, rows + 1):
        c.label((0.05, rows + 1 - i), str(i), pos="center", size="footnotesize", color="muted")
    for j in range(1, n + 1):
        c.label((j, rows + 1.0), str(j), pos="center", size="footnotesize", color="muted")
