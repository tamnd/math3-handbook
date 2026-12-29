"""C17, Chapter 12: helpers for the figures of the program of the volume.

The program is min <c, x> with c = (-3, -2) on the quadrilateral P = {x : A x <= b} with the five rows
x_1 + x_2 <= 4, x_1 + 3 x_2 <= 6, x_1 <= 3, -x_1 <= 0, -x_2 <= 0, and the logarithmic barrier
phi(x) = -sum_i log(b_i - <a_i, x>) with nu = 5. newton(t, x) is the Newton step of f_t = t <c, x> + phi and the
decrement lambda_t(x); centre(t, x) is the point x(t) of the central path; level(t, r, x0) is the boundary of the
set {lambda_t <= r}, found by bisection on rays from x0, a point of the set (the set is star-shaped about x(t)
in the cases drawn, which the figures check by sampling).
"""

import numpy as np

A = np.array([[1, 1], [1, 3], [1, 0], [-1, 0], [0, -1]], float)
B = np.array([4, 6, 3, 0, 0], float)
C = np.array([-3, -2], float)
NU = 5
CORNERS = [(0, 0), (3, 0), (3, 1), (0, 2)]
BETA, GAMMA = 1 / 9, 5 / 36


def inside(x):
    return bool(np.all(B - A @ x > 0))


def newton(t, x):
    s = B - A @ x
    g = t * C + A.T @ (1 / s)
    h = A.T @ np.diag(1 / s**2) @ A
    d = -np.linalg.solve(h, g)
    return d, float(np.sqrt(max(0.0, -g @ d)))


def tangent(t, x):
    """x'(t) = -phi''(x)^{-1} c, the tangent of the path at x = x(t)."""
    s = B - A @ x
    return -np.linalg.solve(A.T @ np.diag(1 / s**2) @ A, C)


def centre(t, x=(1.0, 1.0)):
    x = np.array(x, float)
    for _ in range(300):
        d, lam = newton(t, x)
        if lam < 1e-12:
            break
        x = x + (d if lam < 0.25 else d / (1 + lam))
    return x


def lam(t, x):
    return newton(t, x)[1] if inside(x) else np.inf


def level(t, r, x0, n=180):
    """Points of the boundary of {x : lambda_t(x) <= r}, on n rays from x0."""
    pts = []
    for th in np.linspace(0, 2 * np.pi, n, endpoint=False):
        e = np.array([np.cos(th), np.sin(th)])
        lo, hi = 0.0, 0.01
        while lam(t, x0 + hi * e) <= r:
            lo, hi = hi, 2 * hi
        for _ in range(50):
            mid = (lo + hi) / 2
            if lam(t, x0 + mid * e) <= r:
                lo = mid
            else:
                hi = mid
        # star-shaped on this ray: the sampled points before lo are in the set
        assert all(lam(t, x0 + s * e) <= r + 1e-9 for s in np.linspace(0, lo, 25))
        pts.append(tuple(x0 + lo * e))
    return pts
