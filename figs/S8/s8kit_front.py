"""The kit of the front matter of S8 Patterns, Rules and Data. It has no figure of its own.

The helpers draw on a Canvas of mhb.figlib, in the units of the canvas (one unit is about a centimetre at print
size), and draw exactly the number of things that they get: matchstick_squares(c, 3) draws a row of 3 squares with
its 10 matchsticks. Outlines are in ink, fills in tints of the accent, and words in a picture are short.

    matchstick, matchstick_squares    a matchstick, and a row of squares made of matchsticks
    table                             a table with a row of names on the left and rows of numbers
    plot_grid                         a grid with axes and numbers at the size of the school kit
    check                             stops the build when a computed number is not the expected one
"""

from __future__ import annotations

import numpy as np

from mhb.figlib import tint

LINE = 0.8
THIN = 0.5
FILL = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def matchstick(c, p, q, w: float = 0.1):
    """A matchstick from p to q, with its round head at q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    n = np.array([-d[1], d[0]]) * w / 2
    a, b = p + 0.1 * d, q - 0.17 * d
    c.polygon([a + n, b + n, b - n, a - n], color="ink", width=0.35, fill=tint("accent", 0.8))
    c.circle(q - 0.15 * d, 0.075, color="ink", width=0.35, fill="accent")


def matchstick_squares(c, n: int, at=(0, 0), s: float = 1.0) -> int:
    """A row of n squares of side s made of matchsticks, with the lower left corner at `at`. Gives back the number
    of matchsticks: 2 n across and n + 1 up, so 3 n + 1."""
    x0, y0 = at
    count = 0
    for i in range(n):
        for y in (y0, y0 + s):
            matchstick(c, (x0 + i * s, y), (x0 + (i + 1) * s, y))
            count += 1
    for i in range(n + 1):
        matchstick(c, (x0 + i * s, y0), (x0 + i * s, y0 + s))
        count += 1
    return count


def table(c, rows: list[list[str]], at=(0, 0), w: float = 0.9, head: float = 2.4, h: float = 0.7,
          size: str = "large", math: bool = True):
    """A table with the name of each row in a first column of width `head` and the entries in cells of width w.
    The first column is tinted. `at` is the upper left corner."""
    x0, y0 = at
    ncol = max(len(r) for r in rows) - 1
    for i, row in enumerate(rows):
        y = y0 - i * h
        c.polygon([(x0, y), (x0 + head, y), (x0 + head, y - h), (x0, y - h)], color="ink", width=THIN, fill=LIGHT)
        c.text((x0 + head / 2, y - h / 2), row[0], size=size)
        for j in range(ncol):
            x = x0 + head + j * w
            c.polygon([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], color="ink", width=THIN, fill="white")
            if j + 1 < len(row) and row[j + 1] != "":
                c.label((x + w / 2, y - h / 2), row[j + 1], pos="center", size=size, math=math)


def plot_grid(c, xmax: int, ymax: int, sy: float = 1.0, ystep: int = 1, xname: str = "", yname: str = "",
              size: str = "normalsize"):
    """A grid from 0 to xmax across and 0 to ymax up, with one unit across = 1 and one unit up = sy, light lines at
    each whole number (up: at each ystep), and numbers beside the axes."""
    for x in range(xmax + 1):
        c.segment((x, 0), (x, ymax * sy), color="light", width=0.4)
    for y in range(0, ymax + 1, ystep):
        c.segment((0, y * sy), (xmax, y * sy), color="light", width=0.4)
    c.arrow((0, 0), (xmax + 0.5, 0), width=0.6)
    c.arrow((0, 0), (0, ymax * sy + 0.5), width=0.6)
    for x in range(xmax + 1):
        c.label((x, 0), str(x), pos="below", size=size, gap=3)
    for y in range(ystep, ymax + 1, ystep):
        c.label((0, y * sy), str(y), pos="left", size=size, gap=3)
    if xname:
        c.text((xmax + 0.5, -0.1), xname, pos="below left", size=size)
    if yname:
        c.text((0.15, ymax * sy + 0.5), yname, pos="right", size=size)
