"""Shared computing for the figures of N10, Chapter 10 (no figure here): the Lorenz system by the classical
Runge-Kutta method, the Henon map, the laps of the iterates of a logistic map, its topological entropy from the
kneading determinant, its Lyapunov exponent, and the drawing of a set of grid cells as runs.

These follow alg:chao-lyapunov, alg:chao-laps and alg:chao-box of the Go package examples/N10/chaos, in floating
point.
"""

import math

import numpy as np

from mhb.figlib import tint

SIGMA, RHO, BETA = 10.0, 28.0, 8.0 / 3.0


def lorenz(v):
    x, y, z = v
    return (SIGMA * (y - x), x * (RHO - z) - y, x * y - BETA * z)


def rk4(v, h):
    k1 = lorenz(v)
    k2 = lorenz([a + h / 2 * b for a, b in zip(v, k1)])
    k3 = lorenz([a + h / 2 * b for a, b in zip(v, k2)])
    k4 = lorenz([a + h * b for a, b in zip(v, k3)])
    return [a + h / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip(v, k1, k2, k3, k4)]


def lorenz_orbit(v, h, n):
    """The points v_0, ..., v_n of the Runge-Kutta orbit with step h."""
    out = [list(v)]
    for _ in range(n):
        v = rk4(v, h)
        out.append(v)
    return out


def henon(n, a=1.4, b=0.3, transient=1000):
    """n points of the orbit of (0, 0) under (x, y) -> (1 - a x^2 + y, b x), after transient steps, as two arrays."""
    x, y = 0.0, 0.0
    for _ in range(transient):
        x, y = 1 - a * x * x + y, b * x
    xs, ys = np.empty(n), np.empty(n)
    for k in range(n):
        x, y = 1 - a * x * x + y, b * x
        xs[k], ys[k] = x, y
    return xs, ys


def laps(mu, n):
    """The lap numbers l(f^1), ..., l(f^n) of f(x) = mu x (1 - x) on [0, 1], as alg:chao-laps counts them: each lap
    is kept as its image interval, and a lap whose image has 1/2 inside splits in two at the next step."""
    f = lambda x: mu * x * (1 - x)
    count, out = {(0.0, 1.0): 1}, []
    for _ in range(n):
        new = {}
        for (lo, hi), m in count.items():
            parts = [(lo, 0.5), (0.5, hi)] if lo < 0.5 < hi else [(lo, hi)]
            for a, b in parts:
                key = (min(f(a), f(b)), max(f(a), f(b)))
                new[key] = new.get(key, 0) + m
        count = new
        out.append(sum(count.values()))
    return out


def kneading_entropy(mu, terms=400, grid=4000):
    """The topological entropy of f(x) = mu x (1 - x) as -log t*, with t* the least zero in (0, 1) of the kneading
    determinant D(t) = sum theta_i t^i: theta_0 = 1 and theta_i = e_1 ... e_i, where e_i is +1 when f^i(1/2) < 1/2,
    -1 when it is > 1/2 and 0 when it is 1/2 (Milnor and Thurston). Zero when D has no zero in (0, 1)."""
    x, theta, p = mu / 4, [1.0], 1.0
    for _ in range(terms):
        e = 1.0 if x < 0.5 else -1.0 if x > 0.5 else 0.0
        p *= e
        theta.append(p)
        if p == 0:
            break
        x = mu * x * (1 - x)
    co = np.array(theta[::-1])
    ts = np.arange(1, grid) / grid
    vals = np.polyval(co, ts)
    for j in range(1, len(ts)):
        if vals[j] == 0 or (vals[j] > 0) != (vals[j - 1] > 0):
            lo, hi = ts[j - 1], ts[j]
            for _ in range(60):
                m = (lo + hi) / 2
                if (np.polyval(co, m) > 0) == (vals[j - 1] > 0):
                    lo = m
                else:
                    hi = m
            return -math.log((lo + hi) / 2)
    return 0.0


def logistic_exponent(mu, transient=2000, n=4000):
    """The mean of log |f'(x_k)| = log |mu (1 - 2 x_k)| along the orbit of 0.3 after transient steps."""
    x = 0.3
    for _ in range(transient):
        x = mu * x * (1 - x)
    s = 0.0
    for _ in range(n):
        s += math.log(max(abs(mu * (1 - 2 * x)), 1e-300))
        x = mu * x * (1 - x)
    return s / n


def cells(xs, ys, x0, x1, y0, y1, nx, ny):
    """The set of cells (i, j) of the nx by ny grid on [x0, x1] x [y0, y1] that hold a point."""
    keep = (xs >= x0) & (xs < x1) & (ys >= y0) & (ys < y1)
    i = ((xs[keep] - x0) / (x1 - x0) * nx).astype(int)
    j = ((ys[keep] - y0) / (y1 - y0) * ny).astype(int)
    return set(zip(i.tolist(), j.tolist()))


def draw_cells(c, marked, x0, x1, y0, y1, nx, ny, color="accent", k=0.0):
    """Draw the marked cells as filled rectangles, joined into runs along each row, at the true coordinates."""
    dx, dy = (x1 - x0) / nx, (y1 - y0) / ny
    rows = {}
    for i, j in marked:
        rows.setdefault(j, []).append(i)
    for j, iis in rows.items():
        iis.sort()
        start = prev = iis[0]
        for i in iis[1:] + [None]:
            if i is not None and i == prev + 1:
                prev = i
                continue
            xa, xb = x0 + start * dx, x0 + (prev + 1) * dx
            ya, yb = y0 + j * dy, y0 + (j + 1) * dy
            c.path([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], color=None, closed=True, fill=tint(color, k))
            if i is not None:
                start = prev = i
