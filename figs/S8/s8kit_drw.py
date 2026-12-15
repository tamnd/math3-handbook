"""The kit of S8, Chapter 6 (Drawing a rule). It has no figure of its own.

Helpers on a Canvas of mhb.figlib.

    check      stops the build when a computed number is not the expected one
    Chart      a grid with a scale across and a scale going up; chart.P(x, y) turns a point of the rule into canvas
               units, and the chart draws dots, rings, lines of rules, stairs and reading guides
    sticks     a row of squares made of sticks, for the opening picture
    candle     a candle of a given height, with a flame
"""

from __future__ import annotations

import numpy as np

from mhb.figlib import style, tint

THIN = 0.5


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


class Chart:
    """A grid from 0 to nx across (a line at each xstep) and from 0 to ny up (a line at each ystep). One step across
    is ux canvas units and one step up is uy units. `at` is the canvas point of the origin."""

    def __init__(self, c, nx, ny, xstep=1, ystep=1, ux=0.6, uy=0.6, xname="", yname="", at=(0.0, 0.0),
                 size="footnotesize", every=1):
        self.c, self.nx, self.ny, self.xstep, self.ystep = c, nx, ny, xstep, ystep
        self.ux, self.uy, self.at = ux / xstep, uy / ystep, at
        P = self.P
        xs = np.arange(0, nx + 1e-9, xstep)
        ys = np.arange(0, ny + 1e-9, ystep)
        for x in xs:
            c.path([P(x, 0), P(x, ny)], color="light", width=style.GRID, layer=0)
        for y in ys:
            c.path([P(0, y), P(nx, y)], color="light", width=style.GRID, layer=0)
        c.path([P(0, 0), (P(nx, 0)[0] + 0.4, P(0, 0)[1])], color="ink", width=style.AXIS, arrow="->")
        c.path([P(0, 0), (P(0, 0)[0], P(0, ny)[1] + 0.4)], color="ink", width=style.AXIS, arrow="->")
        for k, x in enumerate(xs[1:], 1):
            if k % every == 0:
                c.label(P(x, 0), f"{x:g}", pos="below", size=size, gap=2.4)
        for y in ys[1:]:
            c.label(P(0, y), f"{y:g}", pos="left", size=size, gap=2.4)
        c.label(P(0, 0), "0", pos="below left", size=size, gap=1.6)
        if xname:
            c.label(P(nx / 2, 0), xname, pos="below", size=size, math=False, gap=13)
        if yname:
            c.label((P(0, 0)[0], P(0, ny)[1] + 0.4), yname, pos="right", size=size, math=False, gap=4)

    def P(self, x, y):
        return (self.at[0] + x * self.ux, self.at[1] + y * self.uy)

    def dots(self, pts, color="accent", r=2.2):
        for x, y in pts:
            self.c.point(self.P(x, y), r=r, color=color)

    def rings(self, pts, color="ink", r=2.4):
        for x, y in pts:
            self.c.point(self.P(x, y), r=r, color=color, hollow=True)

    def rule(self, f, x0, x1, color="accent", width=1.2, dash="solid"):
        """The straight line of the rule f from x0 to x1 (cut at the top of the grid)."""
        pts = []
        for x in np.linspace(x0, x1, 2 if f(1) - f(0) == f(2) - f(1) else 60):
            pts.append((x, f(x)))
        if pts[-1][1] > self.ny:
            d = f(1) - f(0)
            xe = (self.ny - f(0)) / d
            pts = [(x0, f(x0)), (xe, self.ny)]
        self.c.path([self.P(x, y) for x, y in pts], color=color, width=width, dash=dash)

    def stair(self, p, q, color="accent", label=None, size="footnotesize"):
        """A stair from p: across to (q[0], p[1]), then up to q, with the height as label."""
        a, b, d = self.P(*p), self.P(q[0], p[1]), self.P(*q)
        self.c.path([a, b, d], color=color, width=0.9)
        if label:
            self.c.label(((b[0] + d[0]) / 2, (b[1] + d[1]) / 2), label, pos="right", size=size, color=color,
                         gap=1.4)

    def guide(self, x, y, dash="solid", color="accent", back=False):
        """The reading guide for the point (x, y): up from the input and across to the scale (or the other way)."""
        a, b, d = self.P(x, 0), self.P(x, y), self.P(0, y)
        if back:
            self.c.arrow(d, b, color=color, width=0.8, dash=dash)
            self.c.arrow(b, a, color=color, width=0.8, dash=dash)
        else:
            self.c.arrow(a, b, color=color, width=0.8, dash=dash)
            self.c.arrow(b, d, color=color, width=0.8, dash=dash)


def stick(c, p, q, w=0.08):
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    L = float(np.linalg.norm(d))
    d = d / L
    n = np.array([-d[1], d[0]]) * w / 2
    a, b = p + 0.1 * L * d, q - 0.1 * L * d
    c.polygon([a + n, b + n, b - n, a - n], color="ink", width=0.3, fill=tint("accent", 0.75))


def sticks(c, n, at=(0, 0), s=0.45):
    """A row of n squares of sticks with its lower left corner at `at`. Gives back the number of sticks."""
    x0, y0 = at
    k = 0
    for i in range(n + 1):
        stick(c, (x0 + i * s, y0), (x0 + i * s, y0 + s))
        k += 1
    for i in range(n):
        for y in (y0, y0 + s):
            stick(c, (x0 + i * s, y), (x0 + (i + 1) * s, y))
            k += 1
    return k


def candle(c, p, h, w=0.35):
    """A candle of height h standing on p, with a wick and a flame."""
    x, y = p
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], color="ink", width=THIN,
              fill=tint("accent", 0.75))
    c.segment((x, y + h), (x, y + h + 0.08), color="ink", width=0.6)
    c.path([(x, y + h + 0.4), (x + 0.08, y + h + 0.2), (x, y + h + 0.08), (x - 0.08, y + h + 0.2)], color="ink",
           width=0.4, closed=True, smooth=True, fill=tint("muted", 0.9))
    c.polygon([(x - w / 2 - 0.1, y), (x + w / 2 + 0.1, y), (x + w / 2 + 0.05, y - 0.06),
               (x - w / 2 - 0.05, y - 0.06)], color="ink", width=THIN, fill=tint("muted", 0.5))
