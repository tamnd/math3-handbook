"""Helpers for the figures of C6, Chapter 1: the noise of examples/C6/lti, a recursive filter, and a small coordinate
system that is placed anywhere on a canvas."""

import math

THIRD = [1 / 3, 1 / 3, 1 / 3]
HANN = [1 / 4, 1 / 2, 1 / 4]
BARKER = [1, 1, 1, 1, 1, -1, -1, 1, 1, -1, 1, -1, 1]


def noise(seed, n, sigma=1.0):
    """n normal numbers from SplitMix64 and the method of Box and Muller, the same as Noise in lti.go."""
    m = (1 << 64) - 1
    s, us = seed, []
    for _ in range(2 * n):
        s = (s + 0x9E3779B97F4A7C15) & m
        z = s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & m
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & m
        z ^= z >> 31
        us.append((z >> 11) / (1 << 53))
    return [sigma * math.sqrt(-2 * math.log(1 - us[2 * i])) * math.cos(2 * math.pi * us[2 * i + 1]) for i in range(n)]


def recursion(a, b, x):
    """y[n] = a y[n-1] + b x[n], from rest."""
    y, out = 0.0, []
    for v in x:
        y = a * y + b * v
        out.append(y)
    return out


def convolve(x, h):
    y = [0.0] * (len(x) + len(h) - 1)
    for k, u in enumerate(x):
        for j, v in enumerate(h):
            y[k + j] += u * v
    return y


class Ax:
    """Axes for x0..x1 and y0..y1 in the box of width w and height h with the lower left corner at (left, low)."""

    def __init__(self, c, xr, yr, w, h, left=0.0, low=0.0, xticks=(), yticks=(), xlabel="", ylabel="", origin=(0, 0),
                 over=0.12, bare=False, tick=0.03):
        self.c, self.xr, self.yr, self.w, self.h, self.left, self.low = c, xr, yr, w, h, left, low
        ox, oy = origin
        c.arrow(self(xr[0], oy), self(xr[1], oy, dx=over), width=0.5)
        if not bare:
            c.arrow(self(ox, yr[0]), self(ox, yr[1], dy=over), width=0.5)
        for t, s in xticks:
            p = self(t, oy)
            c.segment((p[0], p[1] - tick), (p[0], p[1] + tick), width=0.5)
            if s:
                c.label((p[0], p[1] - tick), s, pos="below", size="scriptsize", gap=1.6)
        for t, s in yticks:
            p = self(ox, t)
            c.segment((p[0] - tick, p[1]), (p[0] + tick, p[1]), width=0.5)
            if s:
                c.label((p[0] - tick, p[1]), s, pos="left", size="scriptsize", gap=1.6)
        if xlabel:
            c.label(self(xr[1], oy, dx=over), xlabel, pos="right", size="scriptsize", gap=1.5)
        if ylabel:
            c.label(self(ox, yr[1], dy=over), ylabel, pos="above", size="scriptsize", gap=1.5)

    def __call__(self, x, y, dx=0.0, dy=0.0):
        return (self.left + self.w * (x - self.xr[0]) / (self.xr[1] - self.xr[0]) + dx,
                self.low + self.h * (y - self.yr[0]) / (self.yr[1] - self.yr[0]) + dy)

    def curve(self, pts, **kw):
        self.c.curve([self(x, y) for x, y in pts], **kw)

    def stems(self, pts, color="ink", r=1.4, width=0.8, zeros=True):
        for n, v in pts:
            if v != 0:
                self.c.segment(self(n, 0), self(n, v), color=color, width=width)
            if v != 0 or zeros:
                self.c.point(self(n, v), color=color, r=r)
