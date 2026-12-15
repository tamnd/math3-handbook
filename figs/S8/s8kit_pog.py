"""The kit of S8, Chapter 5 (Points on a grid). It has no figure of its own.

Helpers on a Canvas of mhb.figlib. One unit of the canvas is one square of the grid.

    check     stops the build when a computed number is not the expected one
    board     a grid of squares with a number line across the bottom and one up the left side, one 0 at the origin
    spot      a point of the grid in the accent (or another colour), with its name
    route     the way to a point from the origin: an arrow across along the bottom, then an arrow up
    tree, pond, bench, gate, box    small pictures for the map of the school garden
    hit, miss                       a cross and a ring for the game of hidden ships
"""

from __future__ import annotations

import math

from mhb.figlib import style, tint

THIN = 0.5


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def board(c, nx: int, ny: int, numbers: bool = True, size: str = "footnotesize", at=(0.0, 0.0)):
    """A grid from 0 to nx across and 0 to ny up, with arrows on the two number lines and the numbers under the
    bottom line and left of the left line. The origin has one 0, below and to the left."""
    x0, y0 = at
    for i in range(nx + 1):
        c.path([(x0 + i, y0), (x0 + i, y0 + ny)], color="light", width=style.GRID, layer=0)
    for j in range(ny + 1):
        c.path([(x0, y0 + j), (x0 + nx, y0 + j)], color="light", width=style.GRID, layer=0)
    c.path([(x0, y0), (x0 + nx + 0.5, y0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(x0, y0), (x0, y0 + ny + 0.5)], color="ink", width=style.AXIS, arrow="->")
    if numbers:
        for i in range(1, nx + 1):
            c.label((x0 + i, y0), str(i), pos="below", size=size, gap=2.4)
        for j in range(1, ny + 1):
            c.label((x0, y0 + j), str(j), pos="left", size=size, gap=2.4)
        c.label((x0, y0), "0", pos="below left", size=size, gap=1.6)


def spot(c, p, name: str = "", pos="above right", color: str = "accent", size: str = "normalsize", r: float = 2.2):
    """A point at p with its name (math)."""
    c.point(p, r=r, color=color)
    if name:
        c.label(p, name, pos=pos, size=size, color=color, gap=2.4)


def route(c, p, color: str = "accent", labels: bool = True, size: str = "normalsize", at=(0.0, 0.0)):
    """From the origin `at`, an arrow across to (p[0], 0) and then an arrow up to p, each with its length."""
    x0, y0 = at
    a, b = p
    lift = 0.0
    if a:
        c.arrow((x0, y0 + lift), (x0 + a, y0 + lift), color=color, width=1.4)
        if labels:
            c.label((x0 + a / 2, y0 + lift), f"{a:g}" + r"\text{ across}", pos="above", size=size, color=color,
                    gap=1.4)
    if b:
        c.arrow((x0 + a, y0), (x0 + a, y0 + b), color=color, width=1.4)
        if labels:
            c.label((x0 + a, y0 + b / 2), f"{b:g}" + r"\text{ up}", pos="right", size=size, color=color, gap=2.0)


def tree(c, p, s: float = 1.0):
    """An apple tree standing on p: a trunk, a round crown, and three apples."""
    x, y = p
    c.polygon([(x - 0.07 * s, y), (x + 0.07 * s, y), (x + 0.06 * s, y + 0.45 * s), (x - 0.06 * s, y + 0.45 * s)],
              color="ink", width=THIN, fill=tint("muted", 0.35))
    for dx, dy, r in ((-0.2, 0.62, 0.26), (0.2, 0.62, 0.26), (0.0, 0.82, 0.3)):
        c.circle((x + dx * s, y + dy * s), r * s, color="ink", width=THIN, fill=tint("muted", 0.75))
    for dx, dy in ((-0.2, 0.6), (0.17, 0.75), (0.02, 0.95)):
        c.circle((x + dx * s, y + dy * s), 0.055 * s, color=None, fill=tint("accent", 0.2))


def pond(c, p, rx: float = 0.75, ry: float = 0.45):
    """A pond: a wobbly oval centred at p."""
    pts = []
    for k in range(60):
        t = 2 * math.pi * k / 60
        w = 1 + 0.07 * math.sin(3 * t) + 0.04 * math.cos(5 * t)
        pts.append((p[0] + rx * w * math.cos(t), p[1] + ry * w * math.sin(t)))
    c.path(pts, color="ink", width=THIN, closed=True, fill=tint("accent", 0.8))
    c.path([(p[0] - 0.3 * rx, p[1] + 0.1), (p[0] + 0.1 * rx, p[1] + 0.1)], color="white", width=0.8)


def bench(c, p, w: float = 0.8):
    """A park bench seen from the front, its seat centred at p."""
    x, y = p
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.08), (x - w / 2, y + 0.08)], color="ink",
              width=THIN, fill=tint("muted", 0.4))
    c.polygon([(x - w / 2, y + 0.16), (x + w / 2, y + 0.16), (x + w / 2, y + 0.3), (x - w / 2, y + 0.3)],
              color="ink", width=THIN, fill=tint("muted", 0.4))
    for dx in (-w / 2 + 0.08, w / 2 - 0.08):
        c.segment((x + dx, y), (x + dx, y - 0.2), color="ink", width=0.9)


def gate(c, p, w: float = 0.7):
    """A garden gate with its left post on p (the gate opens to the left of the post)."""
    x, y = p
    for dx in (-w, 0.0):
        c.polygon([(x + dx - 0.05, y), (x + dx + 0.05, y), (x + dx + 0.05, y + 0.55), (x + dx - 0.05, y + 0.55)],
                  color="ink", width=THIN, fill=tint("muted", 0.4))
    for k in range(4):
        gx = x - w + 0.14 + k * (w - 0.28) / 3
        c.segment((gx, y + 0.05), (gx, y + 0.45), color="ink", width=0.6)
    c.segment((x - w, y + 0.12), (x, y + 0.12), color="ink", width=0.6)
    c.segment((x - w, y + 0.4), (x, y + 0.4), color="ink", width=0.6)


def box(c, p, s: float = 0.4):
    """A small treasure box centred at p, with a lid and a lock."""
    x, y = p
    c.polygon([(x - s / 2, y - s / 3), (x + s / 2, y - s / 3), (x + s / 2, y + s / 6), (x - s / 2, y + s / 6)],
              color="ink", width=THIN, fill=tint("accent", 0.4))
    c.polygon([(x - s / 2, y + s / 6), (x + s / 2, y + s / 6), (x + s / 2 - 0.04, y + s / 3),
               (x - s / 2 + 0.04, y + s / 3)], color="ink", width=THIN, fill=tint("accent", 0.55))
    c.circle((x, y + s / 12), 0.03, color=None, fill="white")


def hit(c, p, d: float = 0.22, color: str = "accent"):
    """A cross on p."""
    x, y = p
    c.segment((x - d, y - d), (x + d, y + d), color=color, width=1.6)
    c.segment((x - d, y + d), (x + d, y - d), color=color, width=1.6)


def miss(c, p, r: float = 0.18):
    """A ring on p."""
    c.circle(p, r, color="muted", width=1.0, fill="white")
