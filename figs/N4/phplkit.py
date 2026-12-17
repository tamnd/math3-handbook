"""Shared drawing for the figures of N4, Chapter 11 (no figure here): orbits of an autonomous planar field that stop
near equilibria and at the frame, as alg:phpl-portrait does, the separatrices of a saddle, the field drawn on a
circle, and the index of a closed polygon by adding the turning angles of the field, as alg:phpl-index does.

A field is a function f(p) of a point p = (x, y) that returns an array of two numbers.
"""

import math

import numpy as np


def step(f, p, h: float):
    """One step of the classical Runge-Kutta method of size h for p' = f(p)."""
    k1 = f(p)
    k2 = f(p + h / 2 * k1)
    k3 = f(p + h / 2 * k2)
    k4 = f(p + h * k3)
    return p + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def solve(f, p, t: float, n: int):
    """n steps of size t / n from p. Returns the n + 1 states."""
    p = np.asarray(p, float)
    out = [p]
    for _ in range(n):
        p = step(f, p, t / n)
        out.append(p)
    return np.array(out)


def inside(p, box) -> bool:
    return box[0] <= p[0] <= box[1] and box[2] <= p[1] <= box[3]


def orbit(f, p, h: float, n: int, eps: float, box):
    """Step 3 of alg:phpl-portrait: at most n steps of size h from p, stopped before a step where |f| < eps and
    after a step that leaves the box."""
    p = np.asarray(p, float)
    pts = [p]
    for _ in range(n):
        if np.hypot(*f(p)) < eps:
            break
        p = step(f, p, h)
        if not inside(p, box):
            break
        pts.append(p)
    return np.array(pts)


def grid_portrait(f, box, nx: int, ny: int, h: float, n: int, eps: float):
    """alg:phpl-portrait: for the center of each cell of the nx by ny grid, the backward piece reversed and the
    forward piece, joined."""
    x0, x1, y0, y1 = box
    out = []
    for i in range(nx):
        for j in range(ny):
            p = (x0 + (i + 0.5) * (x1 - x0) / nx, y0 + (j + 0.5) * (y1 - y0) / ny)
            back = orbit(f, p, -h, n, eps, box)
            fwd = orbit(f, p, h, n, eps, box)
            out.append(np.vstack([back[::-1], fwd[1:]]))
    return out


def jacobian(f, p, d: float = 1e-6):
    p = np.asarray(p, float)
    cols = [(f(p + d * e) - f(p - d * e)) / (2 * d) for e in np.eye(2)]
    return np.array(cols).T


def separatrices(f, p, box, h: float = 0.01, n: int = 4000, eps: float = 1e-7, d: float = 1e-5):
    """The four separatrices of the saddle p: the two that enter it (by backward steps from p + d v and p - d v
    along the eigenvector v of the negative eigenvalue) and the two that leave it. Returns (stable, unstable), two
    lists of two polylines each, every polyline ordered with the time."""
    A = jacobian(f, p)
    lam, vec = np.linalg.eig(A)
    assert np.all(np.isreal(lam)) and lam.real.min() < 0 < lam.real.max(), lam
    p = np.asarray(p, float)
    s = vec[:, int(np.argmin(lam.real))].real
    u = vec[:, int(np.argmax(lam.real))].real
    stable = [orbit(f, p + sg * d * s, -h, n, eps, box)[::-1] for sg in (1, -1)]
    unstable = [orbit(f, p + sg * d * u, h, n, eps, box) for sg in (1, -1)]
    return stable, unstable


def turning_index(f, pts) -> float:
    """alg:phpl-index: the sum of the angles from f(p_k) to f(p_{k+1}), each in (-pi, pi], over the closed polygon
    pts (the last point is joined to the first), divided by 2 pi."""
    total = 0.0
    m = len(pts)
    for k in range(m):
        a = f(np.asarray(pts[k], float))
        b = f(np.asarray(pts[(k + 1) % m], float))
        total += math.atan2(a[0] * b[1] - a[1] * b[0], a[0] * b[0] + a[1] * b[1])
    return total / (2 * math.pi)


def circle_points(c, r: float, m: int):
    return [(c[0] + r * math.cos(2 * math.pi * k / m), c[1] + r * math.sin(2 * math.pi * k / m)) for k in range(m)]


def field_arrows(canvas, f, pts, length: float, color="ink", width=None):
    """At each point of pts, an arrow of the given length in the direction of f."""
    for p in pts:
        v = f(np.asarray(p, float))
        v = v / np.hypot(*v)
        q = (p[0] + length * v[0], p[1] + length * v[1])
        if width is None:
            canvas.arrow(p, q, color=color)
        else:
            canvas.arrow(p, q, color=color, width=width)


def tolist(pts):
    return [(float(a), float(b)) for a, b in pts]
