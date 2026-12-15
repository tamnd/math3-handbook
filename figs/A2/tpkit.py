"""A2, Chapter 11: helpers for the figures of tensor products (tables of numbers and Kronecker products).

This module draws no figure. The programs a2-tp-*.py import it.
"""

from fractions import Fraction

from mhb.figlib import style, tint


def outer(v, w):
    """The coefficient table of the pure tensor v (x) w: the entry (i, j) is v_i w_j."""
    return [[a * b for b in w] for a in v]


def add(s, t):
    return [[a + b for a, b in zip(r, q, strict=True)] for r, q in zip(s, t, strict=True)]


def rank(rows):
    """The rank of a table of integers, by elimination in exact fractions."""
    m = [[Fraction(x) for x in r] for r in rows]
    r = 0
    for j in range(len(m[0]) if m else 0):
        p = next((i for i in range(r, len(m)) if m[i][j] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(len(m)):
            if i != r and m[i][j] != 0:
                f = m[i][j] / m[r][j]
                m[i] = [a - f * b for a, b in zip(m[i], m[r], strict=True)]
        r += 1
    return r


def kron(a, b):
    """The Kronecker product of two tables: the block (i, j) is a[i][j] b."""
    p, q = len(b), len(b[0])
    return [[a[i // p][j // q] * b[i % p][j % q] for j in range(len(a[0]) * q)] for i in range(len(a) * p)]


def table(c, rows, x0, y0, cell=1.0, fill=None, text=True, width=style.CTRL, size="", color="ink"):
    """The table `rows` with its top left corner at (x0, y0), one square cell of side `cell` for each entry. fill(i, j,
    value) gives a TikZ colour or None for each cell. The numbers are written in the cells when text is True."""
    m, n = len(rows), len(rows[0])
    for i in range(m):
        for j in range(n):
            x, y = x0 + j * cell, y0 - i * cell
            box = [(x, y), (x + cell, y), (x + cell, y - cell), (x, y - cell)]
            f = fill(i, j, rows[i][j]) if fill else None
            c.polygon(box, fill=f, color="light", width=style.GRID)
            if text:
                c.label((x + cell / 2, y - cell / 2), str(rows[i][j]), pos="center", size=size, color=color)
    c.polygon([(x0, y0), (x0 + n * cell, y0), (x0 + n * cell, y0 - m * cell), (x0, y0 - m * cell)], color="ink",
              width=width)


def by_size(top):
    """A fill that tints a cell by the size of its value: zero is white, the largest value is a strong tint."""
    def f(i, j, v):
        if v == 0:
            return None
        return tint("accent", 0.88 - 0.5 * min(abs(v), top) / top)
    return f
