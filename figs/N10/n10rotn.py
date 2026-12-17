"""Shared computations for the figures of N10, Chapter 6 (no figure here): the Arnold family of circle maps, rotation
numbers, the edges of Arnold tongues, and the gaps of an orbit of a rotation.

The rotation number follows alg:rotn-number and the tongue edges alg:rotn-tongue of the Go package
examples/N10/rotation, in floating point and with numpy over grids of starting points.
"""

import math

import numpy as np

TAU = 2 * math.pi
GOLDEN = (math.sqrt(5) - 1) / 2


def arnold(omega, k):
    """The lift F(x) = x + omega + (k / 2 pi) sin 2 pi x of eq:rotn-arnold; it acts on floats and numpy arrays."""
    return lambda x: x + omega + k / TAU * np.sin(TAU * x)


def rotation_number(F, n=2000, x=0.0):
    """(F^n(x) - x) / n, with the integer part kept apart; its error is less than 1 / n by eq:rotn-error."""
    m = 0
    y = x
    for _ in range(n):
        y = F(y)
        j = math.floor(y)
        m += j
        y -= j
    return (m + y - x) / n


def rho_curve(omegas, k, n=2000):
    """The rotation numbers of F_{omega, k} for an array of omegas, all orbits from 0 run at once."""
    w = np.asarray(omegas, dtype=float)
    y = np.zeros_like(w)
    for _ in range(n):
        y = y + w + k / TAU * np.sin(TAU * y)
    return y / n


def displacement_extremes(F, q, p, grid=4000):
    """The largest and the least value of F^q(x) - x - p over a grid of [0, 1)."""
    x = np.arange(grid) / grid
    y = x.copy()
    for _ in range(q):
        y = F(y)
    d = y - x - p
    return float(d.max()), float(d.min())


def tongue(p, q, k, grid=4000, steps=50):
    """The ends of the interval of omegas with rho(F_{omega, k}) = p / q, found by bisection as in alg:rotn-tongue:
    the left end is where the largest displacement of F^q - p crosses 0, the right end where the least one does."""
    r = p / q
    c = k / TAU + 1e-3

    def edge(which):
        a, b = r - c, r + c
        for _ in range(steps):
            m = (a + b) / 2
            hi, lo = displacement_extremes(arnold(m, k), q, p, grid)
            v = hi if which == 0 else lo
            if v < 0:
                a = m
            else:
                b = m
        return (a + b) / 2

    return edge(0), edge(1)


def gaps(alpha, n):
    """The lengths of the arcs cut out of the circle by the points j alpha mod 1, 0 <= j < n."""
    pts = sorted((j * alpha) % 1 for j in range(n))
    return [b - a for a, b in zip(pts, pts[1:])] + [1 + pts[0] - pts[-1]]


def distinct(xs, tol=1e-9):
    """The distinct values of xs up to tol, in increasing order."""
    out = []
    for x in sorted(xs):
        if not out or x - out[-1] > tol:
            out.append(x)
    return out


def denjoy(alpha, c, terms):
    """Denjoy's construction of prop:rotn-denjoy-example with l_n = c / ((|n| + 2)(|n| + 3)) for |n| <= terms.

    Returns (theta, ell, g): the points theta_n = {n alpha} and the lengths l_n as dicts over n, and the function
    g(theta) = (1 - L) theta + sum of l_n over theta_n < theta, with L the sum of the l_n kept, so that g maps
    [0, 1) onto [0, 1) less the inserted arcs. The arc I_n is (g(theta_n), g(theta_n) + l_n)."""
    ns = np.arange(-terms, terms + 1)
    th = (ns * alpha) % 1
    ln = c / ((np.abs(ns) + 2) * (np.abs(ns) + 3))
    order = np.argsort(th)
    ths, cum = th[order], np.concatenate([[0.0], np.cumsum(ln[order])])
    big = float(ln.sum())

    def g(t):
        return (1 - big) * t + cum[np.searchsorted(ths, t, side="left")]

    theta = {int(n): float(t) for n, t in zip(ns, th)}
    ell = {int(n): float(x) for n, x in zip(ns, ln)}
    return theta, ell, g
