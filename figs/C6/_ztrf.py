"""Helpers for the figures of C6, Chapter 5: marks for poles and zeros, circles in the axes of _ltis.Ax, and level
lines of a function on a grid."""

import math

import numpy as np

from mhb.figlib.style import tint


def cross(c, p, s=0.035, color="ink", width=1.0):
    """A cross at the point p of the canvas: a pole."""
    c.segment((p[0] - s, p[1] - s), (p[0] + s, p[1] + s), color=color, width=width)
    c.segment((p[0] - s, p[1] + s), (p[0] + s, p[1] - s), color=color, width=width)


def at(ax, z):
    """The point of the canvas for the complex number z."""
    return ax(z.real, z.imag)


def ring(ax, r, center=0j, **kw):
    """The circle of radius r about a complex center. The axes must have one scale."""
    k = ax.w / (ax.xr[1] - ax.xr[0])
    assert abs(k - ax.h / (ax.yr[1] - ax.yr[0])) < 1e-9
    return ax.c.circle(at(ax, center), r * k, **kw)


def disc(ax, r, gray=0.8, **kw):
    """A filled disc without an edge, under the lines; gray=1 is white."""
    ring(ax, r, fill=tint("muted", gray), color=None, layer=0, **kw)


def roots(a):
    """The roots of z^N - a[0] z^(N-1) - ... - a[N-1], the poles of the recursion with the coefficients a."""
    return np.roots([1.0] + [-v for v in a])


def level_lines(f, x0, x1, y0, y1, n, level):
    """The polylines of f(x + iy) = level on a grid of n by n cells, by linear steps along the edges."""
    xs, ys = np.linspace(x0, x1, n + 1), np.linspace(y0, y1, n + 1)
    v = f(xs[None, :] + 1j * ys[:, None]) - level
    nxt = {}

    def cut(j, i, dj, di):
        a, b = v[j, i], v[j + dj, i + di]
        if (a > 0) == (b > 0):
            return None
        t = a / (a - b)
        return ((j, i, dj), (xs[i] + t * di * (xs[1] - xs[0]), ys[j] + t * dj * (ys[1] - ys[0])))

    where = {}
    for j in range(n):
        for i in range(n):
            e = [q for q in (cut(j, i, 0, 1), cut(j, i + 1, 1, 0), cut(j + 1, i, 0, 1), cut(j, i, 1, 0)) if q]
            for a, b in zip(e[::2], e[1::2]):
                where.update([a, b])
                nxt.setdefault(a[0], []).append(b[0])
                nxt.setdefault(b[0], []).append(a[0])
    out = []
    while nxt:
        ends = [k for k, w in nxt.items() if len(w) == 1]
        k = ends[0] if ends else next(iter(nxt))
        line = [k]
        while nxt.get(k):
            m = nxt[k].pop()
            nxt[m].remove(k)
            line.append(m)
            k = m
        nxt = {q: w for q, w in nxt.items() if w}
        out.append([where[q] for q in line])
    return out


def db(g):
    return 20 * math.log10(g)
