"""Helpers for the figures of G8, Chapter 4 (rcur).

Plot maps the ranges of a plot to a box of W x H units on a panel with equal scales on both axes, draws the axes, and has
short names for curves, dots and labels in the coordinates of the data. The scenes in space use Scene of g8lcckit.py.
"""

import numpy as np


class Plot:
    """A plot of the ranges xr and yr in a box of W x H units."""

    def __init__(self, ax, xr, yr, xlabel="", ylabel="", xticks=(), yticks=(), W=3.0, H=2.0, over=0.15,
                 origin=None):
        self.ax, self.xr, self.yr, self.W, self.H = ax, xr, yr, W, H
        ax.axes(0, W, 0, H, xlabel=xlabel, ylabel=ylabel, xticks=[self.x(t) for t, _ in xticks],
                xticklabels=[s for _, s in xticks], yticks=[self.y(t) for t, _ in yticks],
                yticklabels=[s for _, s in yticks], zero="", over=over,
                origin=(0, 0) if origin is None else self.at(origin))

    def x(self, t):
        return self.W * (t - self.xr[0]) / (self.xr[1] - self.xr[0])

    def y(self, t):
        return self.H * (t - self.yr[0]) / (self.yr[1] - self.yr[0])

    def at(self, p):
        return np.array([self.x(p[0]), self.y(p[1])])

    def f(self, f, a, b, n=80, **style):
        self.ax.path([self.at((t, f(t))) for t in np.linspace(a, b, n + 1)], **style)

    def path(self, pts, **style):
        self.ax.path([self.at(p) for p in pts], **style)

    def dot(self, p, **style):
        self.ax.point(self.at(p), **style)

    def label(self, p, text, pos="right", gap=3, **style):
        self.ax.label(self.at(p), text, pos=pos, size="footnotesize", gap=gap, **style)

    def bar(self, x, w, y0, y1, fill, edge="ink"):
        """A bar of width w (data units) around x from y0 to y1."""
        a, b = self.at((x - w / 2, y0)), self.at((x + w / 2, y1))
        self.ax.path([a, (b[0], a[1]), b, (a[0], b[1])], color=edge, width=0.5, closed=True, fill=fill)
