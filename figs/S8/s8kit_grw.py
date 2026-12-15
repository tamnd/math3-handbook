"""The kit of S8, Chapter 2 (Growing patterns of dots and tiles). It has no figure of its own.

The helpers draw on a Canvas of mhb.figlib, in the units of the canvas (about a centimetre at print size), and each
one gives back how many things it drew, so that a figure can check its counts against the rule of the pattern.

    tile, cross, frame        square tiles; Lan's cross of step n; a square frame of tiles
    dot, corner, square_dots, triangle_dots
                              round dots; Kim's corner of step n; n by n dots; the triangle of n rows
    matchstick, matchstick_squares, house_row
                              a matchstick; a row of n squares; a row of n houses with roofs
    table                     a table with a tinted column of names
    check                     stops the build when a computed number is not the expected one
"""

from __future__ import annotations

import numpy as np

from mhb.figlib import tint

LINE = 0.8
THIN = 0.5
STAY = tint("accent", 0.3)
GROW = tint("accent", 0.8)
LIGHT = tint("accent", 0.85)


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def tile(c, x: float, y: float, s: float = 0.3, fill="white", dash=None) -> int:
    """A square tile of side s with its lower left corner at (x, y)."""
    kw = {"dash": dash} if dash else {}
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="ink", width=THIN, fill=fill, **kw)
    return 1


def cross(c, n: int, at=(0, 0), s: float = 0.3, mid=GROW, arm=GROW) -> int:
    """Lan's cross of step n: one tile in the middle (centre at `at`) and four arms of n tiles."""
    x0, y0 = at[0] - s / 2, at[1] - s / 2
    count = tile(c, x0, y0, s, mid)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for k in range(1, n + 1):
            count += tile(c, x0 + dx * k * s, y0 + dy * k * s, s, arm)
    return count


def frame(c, n: int, at=(0, 0), s: float = 0.3, side=GROW, corner=GROW) -> int:
    """A square frame round an n by n hole: n tiles on each side and a tile at each corner. `at` is the lower left
    corner."""
    count = 0
    m = n + 2
    for i in range(m):
        for j in range(m):
            if 0 < i < m - 1 and 0 < j < m - 1:
                continue
            is_corner = i in (0, m - 1) and j in (0, m - 1)
            count += tile(c, at[0] + i * s, at[1] + j * s, s, corner if is_corner else side)
    return count


def dot(c, p, r: float = 0.11, fill="ink", ring: bool = False) -> int:
    """A round dot at p; with ring=True a white dot with a dark ring."""
    if ring:
        c.circle(p, r, color="ink", width=0.9, fill="white")
    else:
        c.circle(p, r, color=None, fill=fill)
    return 1


def corner(c, n: int, at=(0, 0), g: float = 0.32, mid="accent", arm="ink") -> int:
    """Kim's corner of step n: a dot at the corner `at`, n dots up and n dots to the right."""
    count = dot(c, at, fill=mid)
    for k in range(1, n + 1):
        count += dot(c, (at[0] + k * g, at[1]), fill=arm)
        count += dot(c, (at[0], at[1] + k * g), fill=arm)
    return count


def square_dots(c, n: int, at=(0, 0), g: float = 0.32, new: bool = False) -> int:
    """n rows of n dots, `at` the lower left dot. With new=True the dots of the last row and column (the ones that
    step n adds to step n - 1) are white with a ring."""
    count = 0
    for i in range(n):
        for j in range(n):
            ring = new and (i == n - 1 or j == n - 1)
            count += dot(c, (at[0] + i * g, at[1] + j * g), ring=ring)
    return count


def triangle_dots(c, n: int, at=(0, 0), g: float = 0.32, new: bool = False, ring_all: bool = False,
                  flip: bool = False) -> int:
    """A staircase of dots: row k from the bottom (k = 1 to n) has n + 1 - k dots, left aligned at `at`, so the
    rows have n, n - 1, ..., 1 dots. With new=True the bottom row (the row that step n adds) is ringed. flip turns the
    staircase half a turn inside the box of n + 1 by n, so that two staircases fill an n + 1 by n rectangle."""
    count = 0
    for k in range(n):
        for j in range(n - k):
            i, row = j, k
            if flip:
                i, row = n - j, n - 1 - k
            ring = ring_all or (new and k == 0)
            count += dot(c, (at[0] + i * g, at[1] + row * g), ring=ring)
    return count


def matchstick(c, p, q, w: float = 0.1, fill=None):
    """A matchstick from p to q, with its round head at q. A short stick gets a thinner body and a smaller head,
    so that the heads do not crowd at the corners."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    length = float(np.linalg.norm(q - p))
    k = min(1.0, length / 0.8)
    d = (q - p) / length
    n = np.array([-d[1], d[0]]) * w * k / 2
    a, b = p + 0.12 * length * d, q - 0.2 * length * d
    c.polygon([a + n, b + n, b - n, a - n], color="ink", width=0.35, fill=fill or tint("accent", 0.8))
    c.circle(q - 0.18 * length * d, 0.075 * k, color="ink", width=0.35, fill="accent")


def matchstick_squares(c, n: int, at=(0, 0), s: float = 0.8, colour=None) -> int:
    """A row of n squares of side s made of matchsticks, the lower left corner at `at`. colour(i, kind) may give a
    fill for stick kind "top", "bottom" or "up" of square i (i = 0 for the left stick); None keeps the default.
    Gives back the count: 2 n across and n + 1 up, so 3 n + 1."""
    x0, y0 = at
    colour = colour or (lambda i, kind: None)
    count = 0
    for i in range(n + 1):
        matchstick(c, (x0 + i * s, y0), (x0 + i * s, y0 + s), fill=colour(i, "up"))
        count += 1
    for i in range(1, n + 1):
        matchstick(c, (x0 + (i - 1) * s, y0), (x0 + i * s, y0), fill=colour(i, "bottom"))
        matchstick(c, (x0 + (i - 1) * s, y0 + s), (x0 + i * s, y0 + s), fill=colour(i, "top"))
        count += 2
    return count


def house_row(c, n: int, at=(0, 0), s: float = 0.7) -> int:
    """A row of n houses of matchsticks: each house is a square of side s (4 sticks) with a roof of two sticks, and neighbours
    share a wall. Gives back the count, 5 n + 1."""
    x0, y0 = at
    count = 0
    h = s * np.sqrt(3) / 2
    for i in range(n + 1):
        matchstick(c, (x0 + i * s, y0), (x0 + i * s, y0 + s))
        count += 1
    for i in range(n):
        xl, xr = x0 + i * s, x0 + (i + 1) * s
        matchstick(c, (xl, y0), (xr, y0))
        matchstick(c, (xl, y0 + s), (xr, y0 + s))
        matchstick(c, (xl, y0 + s), (xl + s / 2, y0 + s + h))
        matchstick(c, (xr, y0 + s), (xl + s / 2, y0 + s + h))
        count += 4
    return count


def table(c, rows: list[list[str]], at=(0, 0), w: float = 0.9, head: float = 2.4, h: float = 0.7,
          size: str = "large", math: bool = True, shade=()):
    """A table with the name of each row in a first column of width `head` and the entries in cells of width w.
    The first column is tinted, and so are the columns (counted from 1) in `shade`. `at` is the upper left corner.
    An entry "" leaves its cell empty."""
    x0, y0 = at
    ncol = max(len(r) for r in rows) - 1
    for i, row in enumerate(rows):
        y = y0 - i * h
        c.polygon([(x0, y), (x0 + head, y), (x0 + head, y - h), (x0, y - h)], color="ink", width=THIN, fill=LIGHT)
        c.text((x0 + head / 2, y - h / 2), row[0], size=size)
        for j in range(ncol):
            x = x0 + head + j * w
            fill = LIGHT if (j + 1) in shade else "white"
            c.polygon([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], color="ink", width=THIN, fill=fill)
            if j + 1 < len(row) and row[j + 1] != "":
                c.label((x + w / 2, y - h / 2), row[j + 1], pos="center", size=size, math=math)
