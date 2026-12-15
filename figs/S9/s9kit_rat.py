"""Pictures of things for the figures of S9, Chapter 1 (ratio): a cup of flour and an egg.

This module is imported only by the programs s9-rat-*.py, so a change here draws only those figures again."""

from __future__ import annotations

import math

from mhb.figlib import tint

CUP_FILL = tint("accent", 0.7)


def cup(c, p, s: float = 0.6):
    """A cup of flour of width s, standing on the point p: a tinted trapezoid with a white band of flour on top."""
    x, y = p
    w, h = s, 0.9 * s
    c.polygon([(x - 0.38 * w, y), (x + 0.38 * w, y), (x + 0.5 * w, y + h), (x - 0.5 * w, y + h)], color="ink",
              width=0.7, fill=CUP_FILL)
    c.path([(x - 0.47 * w, y + 0.8 * h), (x + 0.47 * w, y + 0.8 * h)], color="ink", width=0.4)


def egg(c, p, s: float = 0.6):
    """An egg of height s, standing on the point p: a white oval, a little wider at the bottom."""
    x, y = p
    pts = []
    for k in range(48):
        t = 2 * math.pi * k / 48
        rx = 0.33 * s * (1 - 0.12 * math.sin(t))
        pts.append((x + rx * math.cos(t), y + s / 2 + 0.5 * s * math.sin(t)))
    c.polygon(pts, color="ink", width=0.7, fill="white")


def batch(c, at=(0, 0), cups: int = 3, eggs: int = 2, step: float = 0.72, frame: bool = False):
    """One batch of the recipe: a row of cups over a row of eggs, with the left end of the rows at `at`. With frame,
    a dashed box goes around the batch. Gives back the width of the batch."""
    x0, y0 = at
    for i in range(cups):
        cup(c, (x0 + step / 2 + i * step, y0 + 0.85))
    for j in range(eggs):
        egg(c, (x0 + step / 2 + j * step, y0))
    wid = max(cups, eggs) * step
    if frame:
        c.polygon([(x0 - 0.08, y0 - 0.15), (x0 + wid + 0.08, y0 - 0.15), (x0 + wid + 0.08, y0 + 1.55),
                   (x0 - 0.08, y0 + 1.55)], color="muted", width=0.5, dash="dashed")
    return wid
