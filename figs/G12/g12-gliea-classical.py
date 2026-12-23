"""G12, Chapter 1, fig:gliea-classical.

The groups of a form by field (rows) and kind of form (columns), with their real dimensions. m = p + q.

The program finds each dimension as the dimension of the null space of X^T S + S X = 0 (or with X^* over C and H), for
small sizes, and compares it with the formula in the box.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def null_dim(maps, basis):
    rows = np.array([np.concatenate([np.concatenate([f(b).real.ravel(), f(b).imag.ravel()]) for f in maps]) for b in basis])
    return len(basis) - np.linalg.matrix_rank(rows, tol=1e-9)


def units(n, cx):
    out = []
    for i in range(n):
        for j in range(n):
            e = np.zeros((n, n), complex)
            e[i, j] = 1
            out += [e, 1j * e] if cx else [e]
    return out


def skew(n):
    o, i = np.zeros((n, n)), np.eye(n)
    return np.block([[o, i], [-i, o]])


for p, q in ((2, 0), (3, 0), (1, 1), (2, 1), (1, 3)):
    m, s = p + q, np.diag([1.0] * p + [-1.0] * q)
    assert null_dim([lambda x: x.T @ s + s @ x], units(m, False)) == m * (m - 1) // 2
    assert null_dim([lambda x: x.conj().T @ s + s @ x], units(m, True)) == m * m
for n in (1, 2, 3):
    j, e = skew(n), np.eye(n)
    assert null_dim([lambda x: x.T @ e + e @ x], units(n, True)) == n * (n - 1)
    assert null_dim([lambda x: x.T @ j + j @ x], units(2 * n, False)) == n * (2 * n + 1)
    assert null_dim([lambda x: x.T @ j + j @ x], units(2 * n, True)) == 2 * n * (2 * n + 1)
    # Sp(n) is the intersection of U(2n) and Sp(2n, C)
    assert null_dim([lambda x: x.T @ j + j @ x, lambda x: x.conj().T + x], units(2 * n, True)) == n * (2 * n + 1)
ALT = ("A table with the rows R, C and H and the columns symmetric, Hermitian and alternating. The shaded boxes are O(n), "
       "U(n) and Sp(n). The other boxes are O(p, q), O(n, C), U(p, q), Sp(2n, R) and Sp(2n, C), each with its dimension.")
XS = (0.0, 1.0, 5.0, 8.9, 12.6)
YS = (0.0, 1.35, 3.1, 4.85, 5.6)


@figure("g12-gliea-classical", size=(FULL, 2.45), alt=ALT)
def classical(ax):
    def box(col, row, lo, hi, group, dim, compact=False):
        """A box over the part [lo, hi] of the height of a cell."""
        x0, x1 = XS[col] + 0.12, XS[col + 1] - 0.12
        y, h = YS[row], YS[row + 1] - YS[row]
        y0, y1 = y + lo * h + 0.08, y + hi * h - 0.08
        ax.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="muted", width=0.5,
                fill=tint("accent", 0.8) if compact else None)
        ax.label((x0 + 0.1, (y0 + y1) / 2), group, pos="right", gap=1)
        ax.label((x1 - 0.1, (y0 + y1) / 2), dim, pos="left", gap=1)

    for y in YS[:-1]:
        ax.path([(XS[0], y), (XS[-1], y)], color="muted", width=0.5)
    ax.path([(XS[1], YS[0]), (XS[1], YS[-1])], color="muted", width=0.5)
    for k, name in enumerate(("symmetric", "Hermitian", "alternating"), 1):
        ax.text(((XS[k] + XS[k + 1]) / 2, (YS[3] + YS[4]) / 2), name)
    for k, name in enumerate((r"\mathbb{H}", r"\mathbb{C}", r"\mathbb{R}")):
        ax.label(((XS[0] + XS[1]) / 2, (YS[k] + YS[k + 1]) / 2), name, pos="center")
    box(1, 2, 0.5, 1, "O(n)", r"n(n-1)/2", True)
    box(1, 2, 0, 0.5, "O(p, q)", r"m(m-1)/2")
    box(3, 2, 0.25, 0.75, r"Sp(2n, \mathbb{R})", r"n(2n+1)")
    box(1, 1, 0.25, 0.75, r"O(n, \mathbb{C})", r"n(n-1)")
    box(2, 1, 0.5, 1, "U(n)", r"n^2", True)
    box(2, 1, 0, 0.5, "U(p, q)", r"m^2")
    box(3, 1, 0.25, 0.75, r"Sp(2n, \mathbb{C})", r"2n(2n+1)")
    box(2, 0, 0.18, 0.82, "Sp(n)", r"n(2n+1)", True)
