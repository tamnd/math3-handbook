"""Shared code for the figures of F11, Chapter 7 (no figure here): sampled arcs and ellipses, shortened segments,
arrow heads on curves, and the distance from a point to a sampled line, for the checks that labels keep clear of lines.
"""

import numpy as np


def arc(p, q, bend, n=41):
    """A quadratic Bezier arc from p to q whose control point lies `bend` from the midpoint, to the left of p -> q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + bend * np.array([-d[1], d[0]]) / np.hypot(*d)
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * p + 2 * (1 - t) * t * m + t ** 2 * q


def ellipse(cx, cy, rx, ry, n=120):
    """The samples of an ellipse with center (cx, cy) and half axes rx, ry, closed by its first sample."""
    t = np.linspace(0, 2 * np.pi, n + 1)
    return np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1)


def shorten(p, q, a, b=None):
    """The segment from p to q with a removed at the start and b (default a) at the end."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.hypot(*(q - p))
    return p + a * d, q - (a if b is None else b) * d


def mid_arrow(c, pts, color="ink", width=0.7, at=0.55):
    """An arrow head on the sampled curve pts, at the fraction `at` of its samples."""
    k = int(at * (len(pts) - 1))
    c.path([pts[k - 1], pts[k + 1]], color=color, width=width, arrow="->")


def dist(p, pts):
    """The distance from the point p to the polyline through pts."""
    p = np.asarray(p, float)
    pts = np.atleast_2d(np.asarray(pts, float))
    if len(pts) == 1:
        return float(np.hypot(*(p - pts[0])))
    a, b = pts[:-1], pts[1:]
    d = b - a
    t = np.clip(np.einsum("ij,ij->i", p - a, d) / np.maximum(np.einsum("ij,ij->i", d, d), 1e-12), 0, 1)
    return float(np.min(np.hypot(*(a + t[:, None] * d - p).T)))


def dense(pts, step=0.005):
    """The polyline through pts with extra samples, at most `step` apart."""
    pts = np.atleast_2d(np.asarray(pts, float))
    out = [pts[0]]
    for a, b in zip(pts[:-1], pts[1:]):
        k = max(1, int(np.ceil(np.hypot(*(b - a)) / step)))
        out.extend(a + (b - a) * (j / k) for j in range(1, k + 1))
    return np.array(out)


def clear(p, half, lines, margin=0.03):
    """True when the box of half sizes `half` = (w, h) around p, grown by `margin`, meets no polyline in lines."""
    p = np.asarray(p, float)
    w, h = half[0] + margin, half[1] + margin
    for ln in lines:
        d = dense(ln)
        if np.any((np.abs(d[:, 0] - p[0]) < w) & (np.abs(d[:, 1] - p[1]) < h)):
            return False
    return True


DIRS = {"above": (0, 1), "below": (0, -1), "left": (-1, 0), "right": (1, 0), "center": (0, 0)}


def spot(p, pos, half, gap=0.05):
    """The center of a label of half sizes `half` put `gap` inches from p in the direction pos (a name of DIRS)."""
    dx, dy = DIRS[pos]
    return np.asarray(p, float) + (dx * (gap + half[0]), dy * (gap + half[1]))
