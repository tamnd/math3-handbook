"""Helpers for the figures of S4, Chapter 8 (factors and multiples). It has no @figure, so it draws nothing by
itself, and its name does not start with _, so a change here draws again only the figures that import it.

    factors         the factors of n, smallest first, found by trial division
    pairs           the factor pairs (a, b) of n with a <= b
    multiples       the multiples of n up to a limit
    rect            a rectangle with an outline and a fill
    tiles           a rectangle of rows x cols square tiles, with its lower left corner at a point
    board           a board of numbered squares in rows, some of them tinted

Look: outlines in ink, fills in tints of the accent, so that the picture reads in grey. Labels are short; the
captions say the rest.
"""

from __future__ import annotations

from mhb.figlib import tint

LINE = 0.8
THIN = 0.5
FILL = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
GREY = tint("muted", 0.8)


def factors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def pairs(n: int) -> list[tuple[int, int]]:
    return [(a, n // a) for a in factors(n) if a * a <= n]


def multiples(n: int, upto: int) -> list[int]:
    return list(range(n, upto + 1, n))


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=LINE, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, fill=fill, dash=dash)


def tiles(c, rows: int, cols: int, at=(0.0, 0.0), u: float = 0.2, fill=LIGHT):
    """rows x cols square tiles of side u, the lower left corner at `at`. Gives back the number of tiles."""
    x0, y0 = at
    for i in range(rows):
        for j in range(cols):
            rect(c, x0 + j * u, y0 + i * u, x0 + (j + 1) * u, y0 + (i + 1) * u, fill=fill, width=THIN)
    rect(c, x0, y0, x0 + cols * u, y0 + rows * u, fill=None, width=LINE)
    return rows * cols


def board(c, nums, cols: int, at=(0.0, 0.0), cell: float = 0.6, tinted=(), size="normalsize"):
    """The numbers of `nums` in squares, `cols` in a row, the first row on top, the upper left corner at `at`.
    The squares of `tinted` are filled. Gives back a function that maps a number to the centre of its square."""
    x0, y0 = at
    where = {}
    for k, n in enumerate(nums):
        r, j = divmod(k, cols)
        x, y = x0 + j * cell, y0 - (r + 1) * cell
        rect(c, x, y, x + cell, y + cell, fill=LIGHT if n in tinted else "white", width=THIN)
        c.label((x + cell / 2, y + cell / 2), str(n), pos="center", size=size)
        where[n] = (x + cell / 2, y + cell / 2)
    return where.__getitem__
