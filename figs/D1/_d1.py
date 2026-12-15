"""Helpers for the figures of D1: dots in columns inside ovals, arrows between dots, and rows of cells.

A figure program imports this file with

    import os, sys
    sys.path.insert(0, os.path.dirname(__file__))
    from _d1 import ...

A set is an upright oval with its elements as labelled dots in a column, as in F1. An arrow goes from a dot to a dot
and stops short of both, so that the heads do not hide the dots. A cell is a small square, filled with a tint of the
accent when its entry is 1, and empty when it is 0.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import style, tint

TAU = 2 * math.pi


def column(x: float, n: int, gap: float = 0.5, y0: float = 0.0):
    """The places of n dots in a column at x, centred on y0, from the top down."""
    top = y0 + gap * (n - 1) / 2
    return [(x, top - gap * k) for k in range(n)]


def oval(c, cx: float, cy: float, rx: float, ry: float, name: str | None = None, k: float = 0.9,
         color: str = "muted", name_at=None, name_pos: str = "above"):
    """An oval with centre (cx, cy) and half axes rx, ry, filled with a light tint, and the name of the set."""
    t = np.linspace(0, TAU, 120, endpoint=False)
    pts = np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1)
    c.region(pts, color=color, k=k)
    c.path(pts, color=color, width=style.CTRL, closed=True)
    if name:
        c.label(name_at if name_at is not None else (cx, cy + ry + 0.06), name, pos=name_pos)


def dots(c, pts, labels, side="left", color="ink", size: str = ""):
    for p, lab in zip(pts, labels):
        c.point(p, color=color, r=1.6)
        if lab:
            c.label(p, lab, pos=side, gap=3.0, color=color, size=size)


def link(c, p, q, color="ink", width: float = style.VECTOR, shrink: float = 0.08, bend: float = 0.0):
    """An arrow from p to q that stops short of both ends; bend > 0 bows it to the left."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    L = float(np.linalg.norm(d))
    u = d / L
    a, b = p + shrink * u, q - shrink * u
    if bend == 0.0:
        c.arrow(a, b, color=color, width=width)
        return
    nrm = np.array([-u[1], u[0]])
    mid = (a + b) / 2 + bend * L * nrm
    ts = np.linspace(0, 1, 30)
    c.path([(1 - t) ** 2 * a + 2 * (1 - t) * t * mid + t * t * b for t in ts], color=color, width=width, arrow="->")


def cell(c, x: float, y: float, s: float, on: bool, color: str = "accent", k: float = 0.55, text: str | None = None,
         size: str = ""):
    """A square cell with lower left corner (x, y) and side s; filled when on, with an optional entry in it."""
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="ink", width=style.CTRL,
              fill=tint(color, k) if on else "white")
    if text is not None:
        c.label((x + s / 2, y + s / 2), text, pos="center", size=size)
