"""G16, Chapter 12, fig:genf-mixing. A grid on the torus and its image under four shears.

The shears are x' = x + a sin 2 pi (y + p), then y' = y - a sin 2 pi (x' + p), for p = 0 and then for p = 1/4, with
a = 0.4. The program follows the lines of the grid with points so close that no step of the image is longer than
0.02, cuts the image where it leaves the unit square, and drops points that lie on the line of their neighbors. It
finds the fixed points of the lift by Newton's method from a grid of starting points and asserts that there are 14,
that each of them returns, and that the derivative of the map has the determinant 1.
"""

import math

import numpy as np

from mhb.figlib import figure, style

A = 0.4
TAU = 2 * math.pi


def phi(z):
    """The lift of the map, with its derivative."""
    x, y = z[..., 0], z[..., 1]
    d = np.broadcast_to(np.eye(2), z.shape + (2,)).copy()
    for p in (0, 0.25):
        s = np.zeros(z.shape + (2,)) + np.eye(2)
        s[..., 0, 1] = A * TAU * np.cos(TAU * (y + p))
        x = x + A * np.sin(TAU * (y + p))
        d = s @ d
        s = np.zeros(z.shape + (2,)) + np.eye(2)
        s[..., 1, 0] = -A * TAU * np.cos(TAU * (x + p))
        y = y - A * np.sin(TAU * (x + p))
        d = s @ d
    return np.stack([x, y], axis=-1), d


def fixed():
    g = np.arange(60) / 60
    z = np.stack(np.meshgrid(g, g), axis=-1).reshape(-1, 2)
    for _ in range(80):
        w, d = phi(z)
        s = np.linalg.solve(d - np.eye(2) + 1e-13, (w - z)[..., None])[..., 0]
        z = z - s * np.minimum(1, 0.05 / np.maximum(np.hypot(s[:, 0], s[:, 1]), 1e-15))[:, None]
    w, _ = phi(z)
    z = z[np.abs(w - z).max(axis=1) < 1e-10] % 1
    out = []
    for p in z:
        if all(np.abs((p - q + 0.5) % 1 - 0.5).max() > 1e-6 for q in out):
            out.append(p)
    return np.array(out)


FIXED = fixed()
assert len(FIXED) == 14
W, DW = phi(FIXED)
assert np.allclose(W, FIXED, atol=1e-9) and np.allclose(np.linalg.det(DW), 1, atol=1e-9)
assert np.abs(np.linalg.det(DW - np.eye(2))).min() > 0.1


def image(p, q):
    """The image of the segment pq, with steps of at most 0.02."""
    t = np.linspace(0, 1, 200)
    while True:
        w, _ = phi(np.asarray(p) + t[:, None] * (np.asarray(q) - np.asarray(p)))
        far = np.hypot(*np.diff(w, axis=0).T) > 0.02
        if not far.any():
            return w
        t = np.sort(np.concatenate([t, (t[:-1][far] + t[1:][far]) / 2]))


def pieces(w):
    """The curve on the torus, cut at the sides of the unit square."""
    run = [w[0]]
    cell = np.floor((w[0] + w[1]) / 2)
    for p, q in zip(w[:-1], w[1:]):
        ts = sorted((k - p[i]) / (q[i] - p[i]) for i in (0, 1)
                    for k in range(math.ceil(min(p[i], q[i])), math.floor(max(p[i], q[i])) + 1) if p[i] != q[i])
        ts = [t for t in ts if 0 < t < 1]
        for t0, t1 in zip([0, *ts], [*ts, 1]):
            c = np.floor(p + (t0 + t1) / 2 * (q - p))
            if (c != cell).any():
                yield np.array(run) - cell
                run, cell = [p + t0 * (q - p)], c
            run.append(p + t1 * (q - p))
    yield np.array(run) - cell


def thin(pts, tol=0.0016):
    """The method of Douglas and Peucker."""
    if len(pts) < 3:
        return pts
    u = pts[-1] - pts[0]
    v = pts - pts[0]
    n = np.hypot(*u)
    d = np.abs(u[0] * v[:, 1] - u[1] * v[:, 0]) / n if n > 1e-9 else np.hypot(v[:, 0], v[:, 1])
    k = int(np.argmax(d))
    if d[k] < tol:
        return pts[[0, -1]]
    return np.concatenate([thin(pts[:k + 1], tol)[:-1], thin(pts[k:], tol)])


ALT = (
    "Two squares. (a) A regular grid of five vertical blue lines and five horizontal orange lines. (b) The image "
    "of the grid under the motion: the lines are stretched into long thin folds, many of them close together "
    "along two steep bands, with wide curls between. Fourteen black dots mark the points that return to their "
    "place."
)
LINES = [((k / 5, 0), (k / 5, 1), "series1") for k in range(5)]
LINES += [((0, k / 5), (1, k / 5), "series2") for k in range(5)]


@figure("g16-genf-mixing", size=(5.0, 2.6), panels=2, alt=ALT)
def mixing(a, b):
    for c in (a, b):
        c.view(-0.06, 1.06, -0.06, 1.06)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.AXIS)
    for p, q, color in LINES:
        a.segment(p, q, color=color, width=1.0)
        for run in pieces(image(p, q)):
            assert run.min() > -1e-9 and run.max() < 1 + 1e-9
            if len(run) > 1 and np.hypot(*np.ptp(run, axis=0)) > 1e-3:
                b.path(thin(run), color=color, width=0.5)
    for z in FIXED:
        b.point(z, r=2.0)
