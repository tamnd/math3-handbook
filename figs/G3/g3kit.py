"""Helpers for the figures of G3 Curves and Surfaces.

Curves: the Frenet frame, the curvature and the torsion from the first three derivatives, central differences for
the derivatives, and the classical Runge-Kutta method for the Frenet system with a repair of the frame by the
Gram-Schmidt process. These are the methods of examples/G3/frenet (alg:scv-frame and alg:scv-rebuild).

Plane curves: the signed curvature, the rotation index from the turning angles of sampled tangents, and the length
and the area of a closed polygon, as in examples/G3/planecurve (alg:gpc-rotation-index and alg:gpc-isoperimetric).
"""

import numpy as np


def frame_of(d1, d2, d3):
    """The frame T, N, B and the numbers kappa, tau from the derivatives d1, d2, d3 of a curve at one parameter."""
    d1, d2, d3 = (np.asarray(d, float) for d in (d1, d2, d3))
    v = np.linalg.norm(d1)
    c = np.cross(d1, d2)
    cn = np.linalg.norm(c)
    T = d1 / v
    B = c / cn
    N = np.cross(B, T)
    return T, N, B, cn / v ** 3, float(c @ d3) / cn ** 2


def derivs(g, t, h=1e-3):
    """Central differences for the first three derivatives of the curve g at t, with errors of order h^2."""
    p2, p1, p0, m1, m2 = (np.asarray(g(t + k * h), float) for k in (2, 1, 0, -1, -2))
    return (p1 - m1) / (2 * h), (p1 - 2 * p0 + m1) / h ** 2, (p2 - 2 * p1 + 2 * m1 - m2) / (2 * h ** 3)


def _rate(x, k, t):
    P, T, N, B = x
    return np.array([T, k * N, -k * T + t * B, -t * N])


def repair(x):
    """Make the frame of the state x = (P, T, N, B) orthonormal again: Gram-Schmidt on T, N and B = T x N."""
    P, T, N, _ = x
    T = T / np.linalg.norm(T)
    N = N - (N @ T) * T
    N = N / np.linalg.norm(N)
    return np.array([P, T, N, np.cross(T, N)])


def drift(x):
    """The largest entry of |F F^T - I| for the frame F = (T, N, B) of the state x."""
    F = np.asarray(x)[1:]
    return float(np.abs(F @ F.T - np.eye(3)).max())


def rebuild(kappa, tau, L, n, x0=None, fix=True):
    """The states (P, T, N, B) at s = 0, h, ..., L of the Frenet system with curvature kappa and torsion tau, by n
    steps of the classical Runge-Kutta method from x0 (the origin with the standard frame by default)."""
    x = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]], float) if x0 is None else np.asarray(x0, float)
    h = L / n
    out = [x]
    for i in range(n):
        s = i * h
        k1 = _rate(x, kappa(s), tau(s))
        k2 = _rate(x + h / 2 * k1, kappa(s + h / 2), tau(s + h / 2))
        k3 = _rate(x + h / 2 * k2, kappa(s + h / 2), tau(s + h / 2))
        k4 = _rate(x + h * k3, kappa(s + h), tau(s + h))
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if fix:
            x = repair(x)
        out.append(x)
    return np.array(out)


def plane_kappa(g, t, h=1e-4):
    """The signed curvature det(g', g'')/|g'|^3 of the plane curve g at t, by central differences."""
    p1, p0, m1 = (np.asarray(g(t + k * h), float) for k in (1, 0, -1))
    d1 = (p1 - m1) / (2 * h)
    d2 = (p1 - 2 * p0 + m1) / h ** 2
    return float(d1[0] * d2[1] - d1[1] * d2[0]) / float(np.hypot(*d1)) ** 3


def turning(vs):
    """The turning angles in (-pi, pi] from each vector of the closed list vs to the next one."""
    vs = np.asarray(vs, float)
    a, b = vs, np.roll(vs, -1, axis=0)
    return np.arctan2(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0], (a * b).sum(axis=1))


def rotation_index(g, a, b, n=4000, h=1e-5):
    """The rotation index of the closed curve g on [a, b], from n sampled tangent vectors."""
    ts = np.linspace(a, b, n, endpoint=False)
    vs = [(np.asarray(g(t + h), float) - np.asarray(g(t - h), float)) for t in ts]
    return turning(vs).sum() / (2 * np.pi)


def poly_length(pts):
    """The length of the closed polygon through pts."""
    pts = np.asarray(pts, float)
    return float(np.linalg.norm(np.roll(pts, -1, axis=0) - pts, axis=1).sum())


def poly_area(pts):
    """The signed area of the closed polygon through pts, positive when it runs counterclockwise."""
    x, y = np.asarray(pts, float).T
    return float((x * np.roll(y, -1) - np.roll(x, -1) * y).sum() / 2)
