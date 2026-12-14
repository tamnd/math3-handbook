"""Shared drawing for the figures of A1, Chapter 3 (no figure here): a house and its image under a 2 by 2 matrix, the
image of the grid, and a matrix drawn as a table of cells.

The house has its door off centre, so that a reflection or a rotation shows in the picture. Every image is computed
here as M times each corner, so the drawing cannot disagree with the matrix in the text.
"""

from fractions import Fraction

import numpy as np

from mhb.figlib import style, tint
from mhb.figlib.linalg import lattice

HOUSE = [(0, 0), (1, 0), (1, 1), (0.5, 1.5), (0, 1)]
DOOR = [(0.55, 0), (0.85, 0), (0.85, 0.6), (0.55, 0.6)]


def mul(M, N):
    """The product of two matrices given as lists of rows, in exact fractions."""
    return [[sum(Fraction(M[i][k]) * N[k][j] for k in range(len(N))) for j in range(len(N[0]))]
            for i in range(len(M))]


def image(M, pts, scale: float = 1.0):
    """The points M p for the points p (scaled first by `scale`)."""
    M = np.asarray(M, float)
    return [tuple(M @ (scale * np.asarray(p, float))) for p in pts]


def house(c, M=None, before: bool = False, scale: float = 1.0):
    """The house (M None) or its image M house. before=True draws it dashed in grey, as the picture before a map;
    else it is tinted in the accent, with its outline at the weight of a curve."""
    M = np.eye(2) if M is None else M
    body, door = image(M, HOUSE, scale), image(M, DOOR, scale)
    if before:
        c.polygon(body, color="muted", width=style.CTRL, dash="dashed")
        c.polygon(door, color="muted", width=style.CTRL, dash="dashed")
    else:
        c.region(body, color="accent", k=0.8, edge="accent", width=style.CURVE)
        c.polygon(door, fill=tint("accent", 0.45), color="accent", width=style.CTRL)


def plane(c, M=None, r: int = 3, window=(-2.0, 2.0, -2.0, 2.0)):
    """The window of the plane with the image of the grid under M (the square grid when M is None) and the axes."""
    M = np.eye(2) if M is None else np.asarray(M, float)
    c.view(*window)
    lattice(c, M[:, 0], M[:, 1], -r, r, -r, r)
    x0, x1, y0, y1 = window
    c.segment((x0, 0), (x1, 0), color="muted", width=style.AXIS)
    c.segment((0, y0), (0, y1), color="muted", width=style.AXIS)


def cells(c, M, at=(0.0, 0.0), tinted=(), strong=(), name: str = "", numbers: bool = True, k: float = 0.75):
    """The matrix M as a table of unit cells with its upper left corner at `at`, between brackets. The cells in
    `tinted` get the light tint of the accent and those in `strong` a darker one; name goes above the table."""
    x0, y0 = at
    m, n = len(M), len(M[0])
    for i in range(m):
        for j in range(n):
            sq = [(x0 + j, y0 - i), (x0 + j + 1, y0 - i), (x0 + j + 1, y0 - i - 1), (x0 + j, y0 - i - 1)]
            if (i, j) in strong:
                c.region(sq, color="accent", k=0.55)
            elif (i, j) in tinted:
                c.region(sq, color="accent", k=k)
            if numbers:
                c.label((x0 + j + 0.5, y0 - i - 0.5), _num(M[i][j]), pos="center")
    bracket(c, x0, y0, n, m)
    if name:
        c.label((x0 + n / 2, y0 + 0.05), name, pos="above")


def bracket(c, x0: float, y0: float, n: float, m: float, e: float = 0.18):
    """The two square brackets round a table of n columns and m rows with its upper left corner at (x0, y0)."""
    for xa, s in ((x0, 1), (x0 + n, -1)):
        c.path([(xa + s * e, y0), (xa, y0), (xa, y0 - m), (xa + s * e, y0 - m)], color="ink", width=style.VECTOR)


def _num(x) -> str:
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else rf"\tfrac{{{x.numerator}}}{{{x.denominator}}}"
