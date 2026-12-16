"""Helpers for the figures of D2 Chapter 6 (transfer matrices): the domino tilings of a board by search, and the
nodes, bent edges and loops of a graph of states.
"""

from __future__ import annotations

import random

import numpy as np

from mhb.figlib import style, tint


def tilings(m, n, limit=None, seed=None):
    """The domino tilings of the board of m rows and n columns, each a list of dominoes ((r, c), (r2, c2)), by a
    search that covers the first free cell in reading order. With a seed the choices are shuffled."""
    rng = random.Random(seed) if seed is not None else None
    out = []
    free = [[True] * n for _ in range(m)]

    def go(cur):
        if limit is not None and len(out) >= limit:
            return
        cell = next(((r, c) for r in range(m) for c in range(n) if free[r][c]), None)
        if cell is None:
            out.append(list(cur))
            return
        r, c = cell
        moves = [(r, c + 1), (r + 1, c)]
        if rng:
            rng.shuffle(moves)
        for r2, c2 in moves:
            if r2 < m and c2 < n and free[r2][c2]:
                free[r][c] = free[r2][c2] = False
                cur.append(((r, c), (r2, c2)))
                go(cur)
                cur.pop()
                free[r][c] = free[r2][c2] = True

    go([])
    return out


def is_tiling(t, m, n):
    cells = [x for d in t for x in d]
    adjacent = all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in t)
    return adjacent and sorted(cells) == [(r, c) for r in range(m) for c in range(n)]


def draw_tiling(c, t, x0, y0, s=1.0, gap=0.08):
    """Draw a tiling with its top left corner at (x0, y0), row r going down. Upright dominoes in series1, flat ones
    in series2."""
    for (r, cc), (r2, c2) in t:
        flat = r == r2
        ra, rb = min(r, r2), max(r, r2)
        ca, cb = min(cc, c2), max(cc, c2)
        xa, xb = x0 + s * ca + gap, x0 + s * (cb + 1) - gap
        ya, yb = y0 - s * ra - gap, y0 - s * (rb + 1) + gap
        fill = tint("series2", 0.55) if flat else tint("series1", 0.45)
        c.polygon([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], fill=fill, color="ink", width=style.CTRL)


def node(c, p, r, text, fill=None, color="ink", size=""):
    c.circle(p, r, color=color, width=style.VECTOR, fill=fill or "white", closed=True)
    if text is not None:
        c.label(p, text, pos="center", size=size)


def _bez(p, q, k, n=60):
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    ctrl = (p + q) / 2 + k * np.array([-d[1], d[0]])
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * p + 2 * (1 - t) * t * ctrl + t ** 2 * q, ctrl


def edge(c, p, q, r=0.3, k=0.0, color="ink", label=None, lpos="auto", lcolor=None, size="footnotesize"):
    """An arrow from the node at p to the node at q (both of radius r), bent to the left by k (0 is straight)."""
    pts, ctrl = _bez(p, q, k)
    keep = [x for x in pts if np.linalg.norm(x - pts[0]) >= r and np.linalg.norm(x - pts[-1]) >= r + 0.02]
    c.path(keep, color=color, width=style.VECTOR, arrow="->")
    if label:
        mid = (np.asarray(p, float) + 2 * ctrl + np.asarray(q, float)) / 4
        c.label(mid, label, pos=lpos, color=lcolor or color, size=size)


def loop(c, p, r, angle, color="ink", label=None, size="footnotesize", rho=None):
    """A loop at the node p of radius r, pointing in the direction angle (degrees)."""
    rho = rho or 0.75 * r
    u = np.array([np.cos(np.radians(angle)), np.sin(np.radians(angle))])
    ctr = np.asarray(p, float) + u * (r + 0.55 * rho)
    a = np.radians(np.linspace(angle - 180 + 40, angle + 180 - 40, 80))
    pts = [ctr + rho * np.array([np.cos(t), np.sin(t)]) for t in a]
    pts = [x for x in pts if np.linalg.norm(x - np.asarray(p, float)) >= r]
    c.path(pts, color=color, width=style.VECTOR, arrow="->")
    if label:
        c.label(ctr + u * rho, label, pos=angle, color=color, size=size)
