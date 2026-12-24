"""Shared parts of the figures of D7, Chapter 8: tables of 0 and 1 as cells, tables of numbers, and small graphs."""

from math import cos, pi, sin


def product(a, b):
    """The scalar product of two lists of integers."""
    return sum(x * y for x, y in zip(a, b, strict=True))


def gram(rows):
    """The table of all products of the rows."""
    return [[product(r, s) for s in rows] for r in rows]


def cells(c, rows, at=(0.0, 0.0), u=1.0, k="accent!55"):
    """A table of 0 and 1: a filled cell is a 1. The upper left corner is at the point at."""
    x0, y0 = at
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            x, y = x0 + j * u, y0 - i * u
            c.polygon([(x, y), (x + u, y), (x + u, y - u), (x, y - u)], fill=k if v else "white", color="muted",
                      width=0.4)


def numbers(c, rows, at=(0.0, 0.0), u=1.0, size="footnotesize", mark=None, zero="muted"):
    """A table of numbers in cells. The cells with mark(i, j) are filled."""
    x0, y0 = at
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            x, y = x0 + j * u, y0 - i * u
            c.polygon([(x, y), (x + u, y), (x + u, y - u), (x, y - u)],
                      fill="accent!28" if mark and mark(i, j) else "white", color="muted", width=0.4)
            c.label((x + u / 2, y - u / 2), str(v), pos="center", size=size, color="ink" if v else zero)


def ring(n, r=1.0, start=90.0):
    """The vertices 1, ..., n on a circle, in the order of a clock."""
    return {i + 1: (r * cos(pi * start / 180 - 2 * pi * i / n), r * sin(pi * start / 180 - 2 * pi * i / n))
            for i in range(n)}


def outside(p, k=1.25):
    """The point behind p, seen from the center."""
    return (p[0] * k, p[1] * k)
