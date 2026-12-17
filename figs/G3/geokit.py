"""Geodesics for the figures of G3 Chapter 8, by the methods of examples/G3/geodesic.

The Christoffel symbols are kept as gam[k][i][j], with the index 0 for u and 1 for v. A state is (u, v, u', v').
The geodesic equations u'' = -Gamma^1_ij x^i' x^j', v'' = -Gamma^2_ij x^i' x^j' are solved by the classical
Runge-Kutta method of order four (alg:geo-integrate); shooting uses Newton's method with a matrix of central
differences (alg:geo-shooting); parallel transport solves the linear system of alg:geo-transport.
"""

import math

import numpy as np


def revolution_symbols(phi, dphi, G=lambda v: 1.0, dG=lambda v: 0.0):
    """The symbols of (phi(v) cos u, phi(v) sin u, psi(v)) with E = phi^2, F = 0 and G(v) = phi'^2 + psi'^2."""
    def gam(u, v):
        g = np.zeros((2, 2, 2))
        p, dp = phi(v), dphi(v)
        g[0, 0, 1] = g[0, 1, 0] = dp / p
        g[1, 0, 0] = -p * dp / G(v)
        g[1, 1, 1] = dG(v) / (2 * G(v))
        return g
    return gam


def torus(a=2.0, r=0.8):
    """The chart of the torus and its symbols."""
    def x(u, v):
        return np.array([(a + r * math.cos(v)) * math.cos(u), (a + r * math.cos(v)) * math.sin(u), r * math.sin(v)])
    gam = revolution_symbols(lambda v: a + r * math.cos(v), lambda v: -r * math.sin(v), lambda v: r * r)
    return x, gam


def sphere(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


SPHERE_SYMBOLS = revolution_symbols(math.cos, lambda v: -math.sin(v))


def graph_symbols(hu, hv, huu, huv, hvv):
    """The symbols of the graph (u, v, h(u, v)): Gamma^k_ij = h_k h_ij / (1 + h_u^2 + h_v^2)."""
    def gam(u, v):
        d = (hu(u, v), hv(u, v))
        H = ((huu(u, v), huv(u, v)), (huv(u, v), hvv(u, v)))
        w = 1 + d[0] ** 2 + d[1] ** 2
        return np.array([[[d[k] * H[i][j] / w for j in range(2)] for i in range(2)] for k in range(2)])
    return gam


def rate(gam, y):
    g = gam(y[0], y[1])
    d = np.array(y[2:])
    return np.array([y[2], y[3], -d @ g[0] @ d, -d @ g[1] @ d])


def rk4(f, y0, T, n):
    h = T / n
    ys = [np.array(y0, float)]
    y = ys[0]
    for _ in range(n):
        k1 = f(y)
        k2 = f(y + h / 2 * k1)
        k3 = f(y + h / 2 * k2)
        k4 = f(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        ys.append(y)
    return np.array(ys)


def geodesic(gam, y0, T, n):
    return rk4(lambda y: rate(gam, y), y0, T, n)


def shoot(gam, p, q, w, n=400, dw=1e-6, tol=1e-12, max_iter=20):
    """Newton's method for the velocity w at p whose geodesic reaches q at t = 1. Returns the trials and the miss."""
    def end(w):
        y = geodesic(gam, [p[0], p[1], w[0], w[1]], 1.0, n)[-1]
        return np.array([y[0] - q[0], y[1] - q[1]])
    w = np.array(w, float)
    trials = [w.copy()]
    F = end(w)
    for _ in range(max_iter):
        if np.hypot(*F) <= tol:
            break
        J = np.zeros((2, 2))
        for j in range(2):
            e = np.zeros(2)
            e[j] = dw
            J[:, j] = (end(w + e) - end(w - e)) / (2 * dw)
        w = w - np.linalg.solve(J, F)
        trials.append(w.copy())
        F = end(w)
    return trials, float(np.hypot(*F))


def transport(gam, c, dc, w, T, n):
    """Parallel transport of w = (a, b) in the basis x_u, x_v along c(t), t in [0, T]; the values at n + 1 times."""
    def f(y):
        p, d = c(y[0]), dc(y[0])
        g = gam(p[0], p[1])
        wv = y[2:]
        return np.array([1.0, 0.0, -d @ g[0] @ wv, -d @ g[1] @ wv])
    return rk4(f, [0.0, 0.0, w[0], w[1]], T, n)[:, 2:]
