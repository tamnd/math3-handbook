"""Helpers of S2, Chapter 12 (picture graphs). It has no figure of its own; the kit of the volume is s2kit.

    fruit          a small apple, banana, orange or grape bunch centred at p, each with its own shape
    face           a small round face: one child in a picture graph
    picture_graph  rows of the same picture with the names on the left; half pictures for an odd count
    tally_chart    a table with the names, the tally marks and the numbers
"""

from __future__ import annotations

import math

import numpy as np
from mhb.figlib import tint
from mhb.figlib.school import tally

from s2kit import FILL, LINE, THIN


def fruit(c, kind: str, p, s: float = 0.4):
    """A fruit of width about s centred at p. The four kinds differ in shape, not only in tint."""
    x, y = p
    r = s / 2
    if kind == "apple":
        c.circle((x, y - 0.05 * s), r * 0.9, color="ink", width=THIN, fill=tint("accent", 0.5))
        c.segment((x, y + 0.4 * s), (x + 0.08 * s, y + 0.6 * s), color="ink", width=THIN)
        c.polygon([(x + 0.05 * s, y + 0.5 * s), (x + 0.3 * s, y + 0.62 * s), (x + 0.12 * s, y + 0.42 * s)],
                  color="ink", width=0.3, fill="white")
    elif kind == "banana":
        t = np.linspace(math.radians(200), math.radians(340), 25)
        outer = [(x + r * 1.1 * math.cos(a), y + 0.25 * s + r * 1.1 * math.sin(a)) for a in t]
        inner = [(x + r * 0.8 * math.cos(a), y + 0.35 * s + r * 0.6 * math.sin(a)) for a in t[::-1]]
        c.polygon(outer + inner, color="ink", width=THIN, fill=tint("accent", 0.85))
    elif kind == "orange":
        c.circle((x, y), r * 0.9, color="ink", width=THIN, fill=tint("accent", 0.7))
        c.circle((x, y + 0.3 * s), 0.04 * s, color=None, fill="ink")
        for a in (30, 150, 270):
            c.circle((x + 0.18 * s * math.cos(math.radians(a)), y + 0.18 * s * math.sin(math.radians(a))),
                     0.02 * s, color=None, fill="ink")
    else:  # grapes
        g = 0.13 * s
        for dx, dy in ((-1, 1), (0, 1), (1, 1), (-0.5, 0.15), (0.5, 0.15), (0, -0.7)):
            c.circle((x + dx * 1.9 * g, y + dy * 1.6 * g), g, color="ink", width=0.3, fill=tint("accent", 0.3))


def face(c, p, s: float = 0.4, half: bool = False):
    """A round face of width s centred at p: one child. half=True draws only its left half, for one child when
    each face stands for two."""
    x, y = p
    r = s / 2
    if half:
        t = np.linspace(math.pi / 2, 3 * math.pi / 2, 31)
        c.polygon([(x + r * math.cos(a), y + r * math.sin(a)) for a in t], color="ink", width=THIN, fill=FILL)
        c.circle((x - 0.35 * r, y + 0.25 * r), 0.09 * r, color=None, fill="ink")
        return
    c.circle((x, y), r, color="ink", width=THIN, fill=FILL)
    for sx in (-1, 1):
        c.circle((x + sx * 0.35 * r, y + 0.25 * r), 0.09 * r, color=None, fill="ink")
    c.arc((x, y), 0.5 * r, 210, 330, color="ink", width=0.4)


def picture_graph(c, rows, draw, step: float = 0.55, name_w: float = 1.6, row_h: float = 0.6, per: int = 1,
                  size: str = "normalsize", grid: bool = True) -> float:
    """A picture graph. rows is a list of (name, count). draw(c, p, half, i) draws one picture of row i at p. With per=2 a
    count n is n // 2 pictures and a half picture if n is odd. The pictures line up in columns, step apart, so
    the rows compare by their length. Gives back the y of the lowest row."""
    n = max(math.ceil(k / per) for _, k in rows)
    y = 0.0
    for i, (name, k) in enumerate(rows):
        y = -i * row_h
        c.label((name_w - 0.2, y), name, pos="left", size=size, math=False)
        whole, half = divmod(k, per)
        for j in range(whole):
            draw(c, (name_w + step / 2 + j * step, y), False, i)
        if half:
            draw(c, (name_w + step / 2 + whole * step, y), True, i)
    if grid:
        top, bot = row_h / 2, y - row_h / 2
        c.segment((name_w, top), (name_w, bot), color="ink", width=LINE)
        for i in range(len(rows) + 1):
            yy = top - i * row_h
            c.segment((0.0, yy), (name_w + n * step + 0.1, yy), color="muted", width=0.3)
    return y


def tally_chart(c, rows, name_w: float = 1.8, tally_w: float = 2.6, num_w: float = 0.9, row_h: float = 0.6,
                head=("", "Tally", "Number"), numbers: bool = True, size: str = "normalsize"):
    """A tally chart: one row for each (name, count), with the tally marks and the number. numbers=False leaves
    the last column empty, for the reader to fill in."""
    w = name_w + tally_w + num_w
    nrow = len(rows) + 1
    for i in range(nrow + 1):
        c.segment((0, -i * row_h), (w, -i * row_h), color="ink", width=LINE if i in (0, 1, nrow) else THIN)
    for x in (0, name_w, name_w + tally_w, w):
        c.segment((x, 0), (x, -nrow * row_h), color="ink", width=LINE if x in (0, w) else THIN)
    for x, text in zip((name_w / 2, name_w + tally_w / 2, name_w + tally_w + num_w / 2), head):
        c.label((x, -row_h / 2), text, pos="center", size=size, math=False)
    for i, (name, k) in enumerate(rows):
        yc = -(i + 1.5) * row_h
        c.label((0.15, yc), name, pos="right", size=size, math=False)
        tally(c, k, at=(name_w + 0.25, yc - 0.3 * row_h), h=0.6 * row_h, gap=0.12, group=0.25, width=1.2)
        if numbers:
            c.label((name_w + tally_w + num_w / 2, yc), str(k), pos="center", size=size, math=False)
