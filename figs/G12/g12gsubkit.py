"""Helpers for the figures of G12, Chapter 3 (gsub): lines and bands on the torus R^2/Z^2, drawn in a square of side 1."""

import math

import numpy as np

D = np.array([3.0, 2.0]) / math.sqrt(13)      # the direction of the line of slope 2/3
N = np.array([-2.0, 3.0]) / math.sqrt(13)     # the unit vector across it
GAP = 1 / math.sqrt(13)                       # the distance of two strands of this line


def pieces(a, t0, t1, lo=0.0):
    """The line (t, a t) for t0 <= t <= t1, cut into the segments that it has in the square [lo, lo + 1]^2."""
    cuts = {t0, t1}
    for k in range(math.floor(t0 - lo), math.ceil(t1 - lo) + 1):
        cuts.add(k + lo)
    y0, y1 = sorted((a * t0, a * t1))
    for k in range(math.floor(y0 - lo), math.ceil(y1 - lo) + 1):
        cuts.add((k + lo) / a)
    ts = sorted(t for t in cuts if t0 - 1e-12 <= t <= t1 + 1e-12)
    out = []
    for s, t in zip(ts[:-1], ts[1:]):
        if t - s < 1e-9:
            continue
        m = np.array([(s + t) / 2, a * (s + t) / 2])
        shift = np.floor(m - lo)
        out.append((np.array([s, a * s]) - shift, np.array([t, a * t]) - shift))
    return out


def clip(poly, lo, hi):
    """The part of a convex polygon in the square [lo, hi]^2."""
    pts = [np.asarray(p, float) for p in poly]
    for i in (0, 1):
        for sign, c in ((1, lo), (-1, -hi)):
            new = []
            for p, q in zip(pts, pts[1:] + pts[:1]):
                u, v = sign * p[i] - c, sign * q[i] - c
                if u >= 0:
                    new.append(p)
                if u * v < 0:
                    new.append(p + (q - p) * u / (u - v))
            pts = new
            if not pts:
                return []
    return pts


def strands(y0, y1, lo=-0.5):
    """The band of the points Y N + X D with y0 <= Y <= y1 on the torus, as polygons in the square [lo, lo + 1]^2."""
    out = []
    for k in range(-4, 5):
        a, b = (y0 + k * GAP) * N, (y1 + k * GAP) * N
        p = clip([a - 3 * D, a + 3 * D, b + 3 * D, b - 3 * D], lo, lo + 1)
        if len(p) > 2:
            out.append(p)
    return out


def coset(y, lo=-0.5):
    """The segments of the coset Y N + H of the line H of slope 2/3."""
    out = []
    for k in range(-4, 5):
        p = clip([(y + k * GAP) * N - 3 * D, (y + k * GAP) * N + 3 * D], lo, lo + 1)
        q = [u for i, u in enumerate(p) if all(np.linalg.norm(u - w) > 1e-9 for w in p[:i])]
        if len(q) == 2:
            out.append(q)
    return out


def square(ax, lo=0.0):
    ax.path([(lo, lo), (lo + 1, lo), (lo + 1, lo + 1), (lo, lo + 1)], closed=True, color="muted", width=0.7)
