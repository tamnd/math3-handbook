"""Shared drawing for the figures of N4 (no figure here): the exponential of a matrix, solutions of x' = A x and of
nonlinear planar fields, phase portraits in a window, and the cutting of curves to a window.

Linear solutions come from e^{tA} by scaling and squaring, checked against the eigenvectors where A has a basis of
them. Nonlinear solutions come from the classical Runge-Kutta method of Chapter 1 with a fixed step.
"""

import math

import numpy as np

from mhb.figlib import style


def expm(A, t: float = 1.0):
    """e^{tA} by scaling and squaring: halve tA until its column sum norm is below 1/2, take 20 terms of the series,
    and square back."""
    M = np.asarray(A, float) * t
    norm = float(np.abs(M).sum(axis=0).max())
    s = max(0, math.ceil(math.log2(norm)) + 1) if norm > 0 else 0
    M = M / 2 ** s
    E, T = np.eye(len(M)), np.eye(len(M))
    for k in range(1, 21):
        T = T @ M / k
        E = E + T
    for _ in range(s):
        E = E @ E
    return E


def linear_flow(A, x0, ts):
    """The samples e^{tA} x0 for t in ts."""
    x0 = np.asarray(x0, float)
    return np.array([expm(A, t) @ x0 for t in ts])


def rk4(f, x0, t0: float, t1: float, n: int):
    """n steps of the classical Runge-Kutta method for x' = f(t, x) from x(t0) = x0 to t1. Returns times and states."""
    h = (t1 - t0) / n
    x = np.asarray(x0, float)
    ts, xs = [t0], [x]
    t = t0
    for _ in range(n):
        k1 = np.asarray(f(t, x), float)
        k2 = np.asarray(f(t + h / 2, x + h / 2 * k1), float)
        k3 = np.asarray(f(t + h / 2, x + h / 2 * k2), float)
        k4 = np.asarray(f(t + h, x + h * k3), float)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t = t + h
        ts.append(t)
        xs.append(x)
    return np.array(ts), np.array(xs)


def frame(c, x0: float, x1: float, y0: float, y1: float):
    """The window [x0, x1] x [y0, y1] with the two axes in light grey."""
    c.view(x0, x1, y0, y1)
    if x0 < 0 < x1:
        c.segment((0, y0), (0, y1), color="light", width=style.GRID)
    if y0 < 0 < y1:
        c.segment((x0, 0), (x1, 0), color="light", width=style.GRID)


def pieces(pts, box):
    """The parts of the polyline pts inside the box (x0, x1, y0, y1), as lists of points."""
    x0, x1, y0, y1 = box
    out, cur = [], []
    for p in pts:
        if x0 <= p[0] <= x1 and y0 <= p[1] <= y1:
            cur.append((float(p[0]), float(p[1])))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return [q for q in out if len(q) > 1]


def draw_orbit(c, pts, box, at: float = 0.5, color="ink", width: float = style.CTRL, arrow: bool = True,
               dash: str = "solid"):
    """Draw the parts of pts inside box, with an arrowhead at the fraction `at` of the arc length of the longest
    part."""
    ps = pieces(pts, box)
    for q in ps:
        c.path(q, color=color, width=width, dash=dash)
    if arrow and ps:
        q = max(ps, key=lambda r: sum(math.dist(a, b) for a, b in zip(r, r[1:])))
        cum = [0.0]
        for a, b in zip(q, q[1:]):
            cum.append(cum[-1] + math.dist(a, b))
        span = max(box[1] - box[0], box[3] - box[2])
        if cum[-1] > 0.08 * span:
            goal = at * cum[-1]
            i = next(k for k, v in enumerate(cum) if v >= goal)
            i = min(i, len(q) - 2)
            j = i + 1
            while j < len(q) - 1 and cum[j] - cum[i] < 0.04 * span:
                j += 1
            c.arrow(q[i], q[j], color=color, width=width)
    return ps


def eigenlines(c, A, box, color="accent"):
    """The lines of the real eigenvectors of A inside box. Returns the pairs (eigenvalue, unit vector)."""
    w, V = np.linalg.eig(np.asarray(A, float))
    out = []
    if np.all(np.abs(w.imag) < 1e-12):
        R = 2 * max(abs(b) for b in box)
        for lam, v in zip(w.real, V.real.T, strict=True):
            v = v / np.linalg.norm(v)
            seg = [tuple(s * R * v) for s in np.linspace(-1, 1, 201)]
            for q in pieces(seg, box):
                c.path(q, color=color, width=style.VECTOR)
            out.append((float(lam), v))
    return out


def linear_orbit(A, x0, t0: float, t1: float, n: int = 400):
    """n + 1 samples of e^{tA} x0 for t from t0 to t1, by powers of one step matrix."""
    E = expm(A, (t1 - t0) / n)
    x = expm(A, t0) @ np.asarray(x0, float)
    out = [x]
    for _ in range(n):
        x = E @ x
        out.append(x)
    return np.array(out)


def inflow_starts(A, box, k: int = 5):
    """Points on the edge of the box where the field A x points into the box, k on each side, not at the corners."""
    x0, x1, y0, y1 = box
    A = np.asarray(A, float)
    out = []
    for s in np.linspace(0, 1, k + 2)[1:-1]:
        x = x0 + s * (x1 - x0)
        y = y0 + s * (y1 - y0)
        for p, nrm in (((x, y1), (0, -1)), ((x, y0), (0, 1)), ((x0, y), (1, 0)), ((x1, y), (-1, 0))):
            if np.dot(A @ np.array(p), nrm) > 1e-9:
                out.append(p)
    return out


def portrait(c, A, box, starts=None, t1: float = 12.0, n: int = 600, at: float = 0.35, color="ink",
             width: float = style.VECTOR):
    """Orbits of x' = A x from the given starts (by default the inflow points of the edge), drawn inside the box
    with an arrowhead each. Returns the sampled orbits."""
    if starts is None:
        starts = inflow_starts(A, box)
    orbits = []
    for p in starts:
        pts = linear_orbit(A, p, 0.0, t1, n)
        draw_orbit(c, pts, box, at=at, color=color, width=width)
        orbits.append(pts)
    return orbits
