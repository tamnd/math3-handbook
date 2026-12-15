"""The kit of S8, Chapter 11 (Puzzles with rules). It has no figure of its own.

Helpers on a Canvas of mhb.figlib, in the units of the canvas (about a centimetre at print size).

    check    stops the build when a computed number is not the expected one
    lines    the 8 lines of a 3 by 3 square (3 rows, 3 columns, 2 diagonals), as lists of cell numbers 0 to 8
    square   a 3 by 3 square of numbers, with blank cells, filled cells and the sums of its lines
    people   people as dots on a circle, with a line for each handshake
    tower    the board of the towers of Hanoi: three pegs with discs on them
    hidden   a box with a letter in it, for a secret number
"""

from __future__ import annotations

import math

from mhb.figlib import style, tint

THIN = 0.5
DISC = ["series1", "series2", "series3", "series4", "series5"]


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def lines():
    rows = [[3 * r + k for k in range(3)] for r in range(3)]
    cols = [[3 * k + col for k in range(3)] for col in range(3)]
    return rows + cols + [[0, 4, 8], [2, 4, 6]]


def square(c, nums, at=(0, 0), cell: float = 0.8, filled=(), sums=False, size: str = "normalsize"):
    """Cells 0 to 8 from the top left, row by row; `at` is the top left corner. A cell whose number is None is blank.
    The cells of `filled` are tinted; `filled` may also be a dict from a cell to its colour. With sums=True the sum of each line is written at its end, outside the square."""
    x0, y0 = at
    for i, v in enumerate(nums):
        r, k = divmod(i, 3)
        x, y = x0 + k * cell, y0 - (r + 1) * cell
        fill = tint(filled[i], 0.6) if isinstance(filled, dict) and i in filled else \
            tint("series1", 0.7) if i in filled else "white"
        c.polygon([(x, y), (x + cell, y), (x + cell, y + cell), (x, y + cell)], color="ink", width=0.8, fill=fill)
        if v is not None:
            c.label((x + cell / 2, y + cell / 2), str(v), pos="center", size=size)
    c.polygon([(x0, y0), (x0 + 3 * cell, y0), (x0 + 3 * cell, y0 - 3 * cell), (x0, y0 - 3 * cell)], color="ink",
              width=1.4)
    if not sums:
        return
    got = [sum(nums[i] for i in ln) for ln in lines()]
    m, s = "series2", "footnotesize"
    for r in range(3):
        y = y0 - (r + 0.5) * cell
        c.path([(x0 + 3 * cell + 0.08, y), (x0 + 3 * cell + 0.38, y)], color=m, width=0.8, arrow="->")
        c.label((x0 + 3 * cell + 0.38, y), str(got[r]), pos="right", size=s, color=m, gap=1.2)
    for k in range(3):
        x = x0 + (k + 0.5) * cell
        c.path([(x, y0 - 3 * cell - 0.08), (x, y0 - 3 * cell - 0.38)], color=m, width=0.8, arrow="->")
        c.label((x, y0 - 3 * cell - 0.38), str(got[3 + k]), pos="below", size=s, color=m, gap=1.2)
    d = 0.3
    c.path([(x0 + 3 * cell + 0.05, y0 - 3 * cell - 0.05), (x0 + 3 * cell + d, y0 - 3 * cell - d)], color=m, width=0.8,
           arrow="->")
    c.label((x0 + 3 * cell + d, y0 - 3 * cell - d), str(got[6]), pos="below right", size=s, color=m, gap=0.6)
    c.path([(x0 - 0.05, y0 - 3 * cell - 0.05), (x0 - d, y0 - 3 * cell - d)], color=m, width=0.8, arrow="->")
    c.label((x0 - d, y0 - 3 * cell - d), str(got[7]), pos="below left", size=s, color=m, gap=0.6)
    return got


def people(c, n: int, at=(0, 0), r: float = 0.8, color: str = "series1"):
    """n dots on a circle of radius r, each joined to all the others. Gives back the number of lines drawn."""
    pts = [(at[0] + r * math.cos(math.radians(90 + 360 * k / n)), at[1] + r * math.sin(math.radians(90 + 360 * k / n)))
           for k in range(n)]
    drawn = 0
    for i in range(n):
        for j in range(i + 1, n):
            c.path([pts[i], pts[j]], color=color, width=0.9)
            drawn += 1
    for k, p in enumerate(pts):
        c.circle(p, 0.11, color="ink", width=0.6, fill=tint("series2", 0.4))
    return drawn


def tower(c, pegs, at=(0, 0), gap: float = 1.6, unit: float = 0.17, h: float = 0.22, height: int = 4,
          names=("A", "B", "C"), size: str = "footnotesize"):
    """Three pegs `gap` apart; pegs[i] lists the discs on peg i from the bottom up, a disc by its size 1, 2, 3, ...
    The board's top left is at `at`. Stops the build when a larger disc lies on a smaller one."""
    x0, y0 = at
    w = 2 * gap + 2.2 * unit * (height + 1)
    left = x0
    c.rounded_rect(left, y0 - 0.14, left + w, y0, 0.04, color="ink", width=0.6, fill=tint("muted", 0.5))
    for i, discs in enumerate(pegs):
        for a, b in zip(discs, discs[1:]):
            if b > a:
                raise ValueError(f"disc {b} on disc {a}")
        x = left + w / 2 + (i - 1) * gap
        c.path([(x, y0), (x, y0 + (height + 0.8) * h)], color="ink", width=1.6)
        for k, d in enumerate(discs):
            half = unit * (d + 0.8)
            y = y0 + k * h
            c.rounded_rect(x - half, y + 0.01, x + half, y + h - 0.01, 0.06, color="ink", width=0.5,
                           fill=tint(DISC[(d - 1) % len(DISC)], 0.45))
        if names:
            c.label((x, y0 - 0.14), names[i], pos="below", size=size, math=False, gap=1.5)


def hidden(c, at, letter: str = "n", s: float = 0.5, size: str = "normalsize"):
    """A box of side s with its bottom left at `at` and a letter in it: the secret number."""
    x, y = at
    c.rounded_rect(x, y, x + s, y + s, 0.06, color="ink", width=0.8, fill=tint("series1", 0.6))
    c.label((x + s / 2, y + s / 2), letter, pos="center", size=size)
