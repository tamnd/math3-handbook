"""Shared drawing for the figures of A1, Chapter 6 (no figure here): a face and its image under a 2 by 2 matrix, the
image of a square grid under a map that need not be linear, and the perspective projection of a point in space.

Every image is computed here from the map itself, point by point, so a drawing cannot disagree with the formula in
the text.
"""

import numpy as np

from mhb.figlib import style


def circle_pts(c, r, a0=0.0, a1=360.0, n=60):
    """n points of the circle with centre c and radius r, from a0 to a1 degrees."""
    t = np.radians(np.linspace(a0, a1, n))
    return [(c[0] + r * np.cos(s), c[1] + r * np.sin(s)) for s in t]


# The face: a round head, two eyes, a smile, and a nose that points to the right, so that a reflection shows.
HEAD = circle_pts((1.2, 1.2), 1.0, n=90)[:-1]
EYES = [circle_pts((0.85, 1.55), 0.14, n=30)[:-1], circle_pts((1.55, 1.55), 0.14, n=30)[:-1]]
SMILE = circle_pts((1.2, 1.15), 0.55, 205, 335, n=30)
NOSE = [(1.15, 1.4), (1.45, 1.05), (1.15, 1.05)]


def apply(f, pts):
    """The images f(p) of the points p, where f is a matrix (a list of rows) or a function of the plane."""
    if callable(f):
        return [tuple(f(np.asarray(p, float))) for p in pts]
    M = np.asarray(f, float)
    return [tuple(M @ np.asarray(p, float)) for p in pts]


def face(c, f=None):
    """The face, or its image under f: the head tinted in the accent, the eyes, the nose and the smile in ink."""
    f = f if f is not None else np.eye(2)
    c.region(apply(f, HEAD), color="accent", k=0.8, edge="accent", width=style.CURVE)
    for eye in EYES:
        c.polygon(apply(f, eye), fill="ink", color="ink", width=style.CTRL)
    c.polygon(apply(f, NOSE), color="ink", width=style.VECTOR)
    c.path(apply(f, SMILE), color="ink", width=style.VECTOR)


def grid_image(c, f, lo=-3, hi=3, n=40, color="accent", width=style.CTRL):
    """The image under f of the lines x = k and y = k of the square grid, for the integers k from lo to hi. Each
    line is sampled at n points, so a map that bends lines shows its curves."""
    s = np.linspace(lo, hi, n)
    for k in range(lo, hi + 1):
        c.path(apply(f, [(k, t) for t in s]), color=color, width=width)
        c.path(apply(f, [(t, k) for t in s]), color=color, width=width)


def square_grid(c, lo=-3, hi=3):
    """The square grid in light grey, behind the figure."""
    for k in range(lo, hi + 1):
        c.path([(k, lo), (k, hi)], color="light", width=style.GRID)
        c.path([(lo, k), (hi, k)], color="light", width=style.GRID)


def perspective(p, d):
    """The point of the screen z = -d hit by the ray from the eye at the origin to p = (x, y, z), z < 0: the formula
    (d x / -z, d y / -z) of eq:perspective. It is computed as the matrix P of the text times (x, y, z, 1), followed by
    the division by w."""
    P = np.array([[d, 0, 0, 0], [0, d, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]], float)
    h = P @ np.array([p[0], p[1], p[2], 1.0])
    assert h[3] > 0, "the point must lie in front of the eye"
    return np.array([h[0] / h[3], h[1] / h[3]])


__all__ = ["HEAD", "apply", "circle_pts", "face", "grid_image", "perspective", "square_grid"]
