"""Shared computing for the figures of N10, Chapter 13 (no figure here): escape times of z^2 + c on a grid, the
level curves |f^n(z)| = R by marching squares, simplified by the method of Douglas and Peucker so that a fractal
boundary stays a few thousand points, inverse iteration, the attractor of z^2 + c for real c, and Newton's method for
z^3 - 1.

These follow alg:jul-escape and alg:jul-inverse of the Go package examples/N10/julia, in floating point with numpy.
A filled Julia set is drawn as the region inside the curve |f^n(z)| = R for a large n, which contains K_c and lies
within one cell of the grid of it wherever the grid resolves K_c.
"""

import math

import numpy as np

RABBIT = complex(-0.12256116687665362, 0.7448617666197442)   # the root of c^3 + 2c^2 + c + 1 with Im c > 0


def escape_radius(c):
    return max(2.0, abs(c))


def plane(x0, x1, y0, y1, nx, ny):
    """The grid of nx by ny points (the corners of the cells), as a complex array of shape (ny, nx)."""
    xs = np.linspace(x0, x1, nx)
    ys = np.linspace(y0, y1, ny)
    return xs[None, :] + 1j * ys[:, None]


def modulus_field(c, Z, n, cap=1e6):
    """|f_c^n(z)| on the grid Z, with each orbit frozen once it passes cap. c may be an array (the Mandelbrot set,
    with Z = 0 and c the grid)."""
    z = np.array(Z, dtype=complex)
    c = np.broadcast_to(np.asarray(c, dtype=complex), z.shape)
    alive = np.ones(z.shape, bool)
    for _ in range(n):
        z[alive] = z[alive] ** 2 + c[alive]
        alive &= np.abs(z) < cap
    return np.minimum(np.abs(z), cap)


def escape_times(c, Z, nmax):
    """The first n with |f^n(z)| > R, or nmax when there is none in nmax steps (alg:jul-escape)."""
    R = escape_radius(c)
    z = np.array(Z, dtype=complex)
    out = np.full(z.shape, nmax)
    alive = np.ones(z.shape, bool)
    for n in range(nmax):
        z[alive] = z[alive] ** 2 + c
        new = alive & (np.abs(z) > R)
        out[new] = n + 1
        alive &= ~new
    return out


def _edge_point(F, t, a, b):
    """The point on the segment from grid point a to grid point b (index pairs) where F crosses t, linearly."""
    fa, fb = F[a], F[b]
    s = 0.5 if fa == fb else (t - fa) / (fb - fa)
    s = min(max(s, 0.0), 1.0)
    return (a[0] + s * (b[0] - a[0]), a[1] + s * (b[1] - a[1]))


def contours(F, t):
    """The curves F = t of the field F on a grid (rows, columns), by marching squares, as lists of (row, col)
    points; the field is padded with a value above t, so the curves round the set F <= t are closed."""
    F = np.pad(np.asarray(F, float), 1, constant_values=max(float(np.max(F)), t) + 1.0)
    inside = F <= t
    ny, nx = F.shape
    segs = {}

    def add(e1, e2):
        segs.setdefault(e1, []).append(e2)
        segs.setdefault(e2, []).append(e1)

    b00, b01, b11, b10 = inside[:-1, :-1], inside[:-1, 1:], inside[1:, 1:], inside[1:, :-1]
    case = b00 * 1 + b01 * 2 + b11 * 4 + b10 * 8
    for i, j in zip(*np.nonzero((case > 0) & (case < 15))):
        k = case[i, j]
        top, right, bottom, left = ("h", i, j), ("v", i, j + 1), ("h", i + 1, j), ("v", i, j)
        pairs = {1: [(left, top)], 2: [(top, right)], 3: [(left, right)], 4: [(right, bottom)],
                 6: [(top, bottom)], 7: [(left, bottom)], 8: [(bottom, left)], 9: [(top, bottom)],
                 11: [(right, bottom)], 12: [(right, left)], 13: [(top, right)], 14: [(left, top)]}
        if k in (5, 10):
            centre = (F[i, j] + F[i, j + 1] + F[i + 1, j] + F[i + 1, j + 1]) / 4 <= t
            if (k == 5) == centre:
                pairs[k] = [(left, bottom), (top, right)]
            else:
                pairs[k] = [(left, top), (right, bottom)]
        for e1, e2 in pairs[k]:
            add(e1, e2)

    def point(e):
        kind, i, j = e
        a, b = ((i, j), (i, j + 1)) if kind == "h" else ((i, j), (i + 1, j))
        r, q = _edge_point(F, t, a, b)
        return (r - 1, q - 1)

    curves, seen = [], set()
    for start in segs:
        if start in seen:
            continue
        seen.add(start)
        line, prev, cur = [start], None, start
        while True:
            nxt = [e for e in segs[cur] if e != prev and e not in seen]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
            seen.add(cur)
            line.append(cur)
        curves.append([point(e) for e in line])
    return curves


def simplify(pts, tol):
    """The method of Douglas and Peucker: a subsequence of pts within tol of the polyline."""
    P = np.asarray(pts, float)
    if len(P) < 4:
        return P
    keep = np.zeros(len(P), bool)
    keep[0] = keep[-1] = True
    stack = [(0, len(P) - 1)]
    while stack:
        a, b = stack.pop()
        if b <= a + 1:
            continue
        d = P[b] - P[a]
        L = math.hypot(d[0], d[1])
        seg = P[a + 1:b] - P[a]
        dist = np.abs(seg[:, 0] * d[1] - seg[:, 1] * d[0]) / L if L > 0 else np.hypot(seg[:, 0], seg[:, 1])
        k = int(np.argmax(dist))
        if dist[k] > tol:
            m = a + 1 + k
            keep[m] = True
            stack += [(a, m), (m, b)]
    return P[keep]


def outlines(F, t, x0, x1, y0, y1, tol=0.6, min_cells=2.0):
    """The closed curves F = t in the coordinates of the plane, simplified to tol cells; curves of fewer than
    min_cells points are dropped."""
    ny, nx = np.shape(F)
    sx, sy = (x1 - x0) / (nx - 1), (y1 - y0) / (ny - 1)
    out = []
    for cur in contours(F, t):
        if len(cur) < min_cells:
            continue
        P = simplify(cur, tol)
        out.append([(x0 + q * sx, y0 + r * sy) for r, q in P])
    return out


def inverse_points(c, n, seed=1, z0=None, skip=20):
    """n points of inverse iteration z <- +-sqrt(z - c), the sign chosen at random (alg:jul-inverse), after skip
    steps from z0 (by default the repelling fixed point 1/2 + sqrt(1/4 - c))."""
    rng = np.random.default_rng(seed)
    z = 0.5 + np.sqrt(0.25 - complex(c)) if z0 is None else complex(z0)
    out = np.empty(n, complex)
    signs = rng.integers(0, 2, n + skip) * 2 - 1
    for k in range(n + skip):
        z = signs[k] * np.sqrt(z - c)
        if k >= skip:
            out[k - skip] = z
    return out


def real_attractor(c, transient=2000, keep=300):
    """The points of the orbit of 0 under x^2 + c, real c in [-2, 1/4], after the transient."""
    x = 0.0
    for _ in range(transient):
        x = x * x + c
    out = []
    for _ in range(keep):
        x = x * x + c
        out.append(x)
    return out


def newton_basins(Z, steps=60):
    """The root of z^3 = 1 to which Newton's method z <- z - (z^3 - 1)/(3 z^2) goes from each point of Z: 0, 1 or 2
    for exp(2 pi i k/3), and -1 when it has not come within 1e-6 of a root after the given steps."""
    z = np.array(Z, dtype=complex)
    for _ in range(steps):
        with np.errstate(all="ignore"):
            z = z - (z ** 3 - 1) / (3 * z ** 2)
    roots = np.exp(2j * np.pi * np.arange(3) / 3)
    d = np.abs(z[..., None] - roots)
    out = np.argmin(d, axis=-1)
    out[~(np.min(d, axis=-1) < 1e-6)] = -1
    return out


def orbit(c, z, n):
    out = [complex(z)]
    for _ in range(n):
        z = z * z + c
        out.append(z)
    return out
