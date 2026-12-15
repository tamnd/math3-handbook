"""The kit of S8, Chapter 1 (What comes next?). It has no figure of its own.

Helpers for patterns that repeat and lists of numbers, drawn on a Canvas of mhb.figlib in the units of the canvas
(about a centimetre at print size). Each helper draws exactly what it gets: beads(c, "PPW" * 4) draws 12 beads.

    bead, beads          round beads on a string: P (purple, the accent), W (white with a ring)
    tile                 a square tile: D (dark), L (light), W (white)
    shape                a small triangle, circle or square
    calendar             the dates of a month in rows of 7, with the names of the days on top
    check                stops the build when a computed number is not the expected one
"""

from __future__ import annotations

import math

from mhb.figlib import tint

LINE = 0.8
THIN = 0.5
TILE = {"D": tint("accent", 0.3), "L": tint("accent", 0.75), "W": "white"}
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def bead(c, p, kind: str, r: float = 0.24):
    """A bead at p: P is purple (the accent), W is white with a thick ring, so the two differ in grey too."""
    if kind == "P":
        c.circle(p, r, color="ink", width=THIN, fill=tint("accent", 0.35))
    elif kind == "W":
        c.circle(p, r, color="ink", width=1.1, fill="white")
    elif kind == "?":
        c.circle(p, r, color="muted", width=THIN, dash="densely dashed")
        c.label(p, "?", pos="center", math=False)
    else:
        raise ValueError(kind)
    if kind != "?":
        c.circle(p, 0.05, color=None, fill="ink")


def bead_places(n: int, at=(0, 0), step: float = 0.62, gaps=()) -> list[tuple[float, float]]:
    """The centres of n beads in a row. gaps: the beads (counted from 0) before which an extra space of half a step
    goes, to cut the row into cores."""
    x, y = at
    pts = []
    for i in range(n):
        if i in gaps:
            x += step / 2
        pts.append((x, y))
        x += step
    return pts


def beads(c, kinds: str, at=(0, 0), step: float = 0.62, string: bool = True, gaps=()) -> list[tuple[float, float]]:
    """A row of beads of the given kinds on a string, placed by bead_places. Gives back the centres."""
    y = at[1]
    pts = bead_places(len(kinds), at, step, gaps)
    if string:
        c.segment((pts[0][0] - 0.45, y), (pts[-1][0] + 0.45, y), color="muted", width=0.6)
    for p, k in zip(pts, kinds):
        bead(c, p, k)
    return pts


def tile(c, x: float, y: float, kind: str, s: float = 0.6):
    """A square tile with its lower left corner at (x, y)."""
    c.rounded_rect(x, y, x + s - 0.05, y + s - 0.05, 0.05, color="ink", width=0.6, fill=TILE[kind])


def shape(c, p, kind: str, s: float = 0.5):
    """A triangle (T), circle (C) or square (S) of size s with its centre at p."""
    x, y = p
    h = s / 2
    if kind == "T":
        c.polygon([(x - h, y - h * 0.85), (x + h, y - h * 0.85), (x, y + h * 0.9)], color="ink", width=0.7,
                  fill=tint("accent", 0.45))
    elif kind == "C":
        c.circle(p, h, color="ink", width=0.9, fill="white")
    elif kind == "S":
        c.polygon([(x - h * 0.9, y - h * 0.9), (x + h * 0.9, y - h * 0.9), (x + h * 0.9, y + h * 0.9),
                   (x - h * 0.9, y + h * 0.9)], color="ink", width=0.7, fill=tint("accent", 0.8))
    else:
        raise ValueError(kind)


def calendar(c, first: int, days: int, cell=(0.8, 0.6), box=()) -> dict[int, tuple[float, float]]:
    """A month of `days` dates whose first date falls in column `first` (0 = Monday). Dates in `box` get a light
    fill. Gives back the centre of each date."""
    w, h = cell
    out = {}
    for j, name in enumerate(DAYS):
        c.text((j * w + w / 2, 0.3), name, size="normalsize")
    rows = (first + days + 6) // 7
    for i in range(rows):
        for j in range(7):
            x, y = j * w, -i * h
            d = i * 7 + j - first + 1
            fill = tint("accent", 0.75) if d in box else "white"
            c.polygon([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], color="ink", width=0.4, fill=fill)
            if 1 <= d <= days:
                out[d] = (x + w / 2, y - h / 2)
                c.label(out[d], str(d), pos="center", size="normalsize")
    return out


def arc_label(c, a, b, y: float, text: str, below: bool = True, h: float = 0.35, color: str = "accent"):
    """A small arc from x=a to x=b under (or over) the line y, with a label at its middle."""
    s = -1 if below else 1
    pts = [(a + (b - a) * t / 20, y + s * h * math.sin(math.pi * t / 20)) for t in range(21)]
    c.path(pts, color=color, width=0.9)
    c.label(((a + b) / 2, y + s * h), text, pos="below" if below else "above", color=color, gap=1.5)
