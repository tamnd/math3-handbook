"""Shared code for the figures of F11, Chapter 5 (no figure here): sampled loops and arcs, arrow heads on curves,
and the level of a finite groupoid by the rule of Section 5.5.
"""

import numpy as np


def petal(base, angle, length, half, n=61):
    """A closed loop at `base` in the shape of a petal, pointing in the direction `angle` (degrees): the polar
    curve r = length * cos(90 phi / half) for phi from -half to half degrees, run counterclockwise."""
    b = np.asarray(base, float)
    phi = np.linspace(-half, half, n)
    r = length * np.cos(np.radians(90 * phi / half))
    a = np.radians(angle + phi)
    return np.stack([b[0] + r * np.cos(a), b[1] + r * np.sin(a)], axis=1)


def arc(p, q, bend, n=41):
    """A quadratic Bezier arc from p to q whose control point lies `bend` from the midpoint, to the left of p -> q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + bend * np.array([-d[1], d[0]]) / np.hypot(*d)
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * p + 2 * (1 - t) * t * m + t ** 2 * q


def ellipse(cx, cy, rx, ry, n=120):
    """The samples of an ellipse with center (cx, cy) and half axes rx, ry."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1)


def inside_ellipse(pts, cx, cy, rx, ry):
    """True when every point of pts lies strictly inside the ellipse."""
    pts = np.atleast_2d(np.asarray(pts, float))
    return bool(np.all(((pts[:, 0] - cx) / rx) ** 2 + ((pts[:, 1] - cy) / ry) ** 2 < 1))


def inside_box(pts, x0, y0, x1, y1):
    """True when every point of pts lies strictly inside the box."""
    pts = np.atleast_2d(np.asarray(pts, float))
    return bool(np.all((pts[:, 0] > x0) & (pts[:, 0] < x1) & (pts[:, 1] > y0) & (pts[:, 1] < y1)))


def winding(curve, q):
    """The winding number of the closed sampled curve around the point q."""
    d = np.asarray(curve, float) - np.asarray(q, float)
    a = np.arctan2(d[:, 1], d[:, 0])
    da = np.diff(np.append(a, a[0]))
    da = (da + np.pi) % (2 * np.pi) - np.pi
    return int(round(da.sum() / (2 * np.pi)))


def mid_arrow(c, pts, color="ink", width=0.7, at=0.55):
    """An arrow head on the sampled curve pts, at the fraction `at` of its samples."""
    k = int(at * (len(pts) - 1))
    c.path([pts[k - 1], pts[k + 1]], color=color, width=width, arrow="->")


def shorten(p, q, a, b=None):
    """The segment from p to q with a removed at the start and b (default a) at the end."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.hypot(*(q - p))
    return p + a * d, q - (a if b is None else b) * d


def groupoid_level(components):
    """The level of a finite groupoid, given as a list of (objects, order of the loop group) for its components:
    -1 with no object, -2 for one component with a trivial loop group, 0 if all loop groups are trivial, else 1."""
    if not components:
        return -1
    if any(order > 1 for _, order in components):
        return 1
    return -2 if len(components) == 1 else 0
