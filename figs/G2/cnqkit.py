"""Helpers for the figures of G2, Chapter 6: the real points of a conic, traced and clipped to a box.

A conic is given by its six coefficients (a, b, c, d, e, f) of a x^2 + 2 b x y + c y^2 + 2 d x + 2 e y + f = 0. The
quadratic part is diagonalized by an orthonormal eigenbasis (the spectral theorem), the centre is found when the
quadratic part is invertible, and the curve is parametrized in the eigenbasis: by cos and sin for an ellipse, by cosh
and sinh for each branch of a hyperbola, by u for a parabola, and as two lines for a degenerate conic. Each traced
point is checked against the equation, and the curve is cut where it leaves the box.
"""

import numpy as np


def value(q, x, y):
    a, b, c, d, e, f = q
    return a * x * x + 2 * b * x * y + c * y * y + 2 * d * x + 2 * e * y + f


def _clip(pts, box):
    """Split a polyline into the pieces that lie in the box (x0, x1, y0, y1)."""
    x0, x1, y0, y1 = box
    inside = (pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)
    out, cur = [], []
    for p, ok in zip(pts, inside):
        if ok:
            cur.append(p)
        elif cur:
            out.append(np.array(cur))
            cur = []
    if cur:
        out.append(np.array(cur))
    return [c for c in out if len(c) > 1]


def _line(p, v, box, n=400):
    """The line through p with direction v, sampled across the box."""
    R = 2 * max(abs(box[1] - box[0]), abs(box[3] - box[2])) + np.hypot(*p)
    t = np.linspace(-R, R, n)
    return np.asarray(p) + t[:, None] * np.asarray(v)


def trace(q, box, n=721):
    """The real points of the conic q in the box, as a list of polylines."""
    q = [float(v) for v in q]
    a, b, c, d, e, f = q
    A = np.array([[a, b], [b, c]])
    lam, R = np.linalg.eigh(A)
    scale = max(abs(v) for v in q)
    tol = 1e-9 * scale
    curves = []
    if abs(np.linalg.det(A)) > tol:
        x0 = -np.linalg.solve(A, [d, e])
        k = -value(q, *x0)
        l1, l2 = lam
        u1, u2 = R[:, 0], R[:, 1]
        if abs(k) <= tol:
            if l1 * l2 < 0:  # two crossing lines l1 u^2 + l2 v^2 = 0
                for s in (1, -1):
                    curves.append(_line(x0, np.sqrt(-l2) * u1 + s * np.sqrt(l1) * u2 if l1 > 0
                                        else np.sqrt(l2) * u1 + s * np.sqrt(-l1) * u2, box))
        elif l1 * l2 > 0:
            if k / l1 > 0:  # an ellipse
                t = np.linspace(0, 2 * np.pi, n)
                curves.append(x0 + np.outer(np.sqrt(k / l1) * np.cos(t), u1)
                              + np.outer(np.sqrt(k / l2) * np.sin(t), u2))
        else:  # a hyperbola: the axis with k / l > 0 crosses it
            if k / l1 < 0:
                l1, l2, u1, u2 = l2, l1, u2, u1
            T = np.arcsinh(4 * max(abs(box[1] - box[0]), abs(box[3] - box[2])) / np.sqrt(abs(k / l2)))
            s = np.linspace(-T, T, n)
            for sign in (1, -1):
                curves.append(x0 + np.outer(sign * np.sqrt(k / l1) * np.cosh(s), u1)
                              + np.outer(np.sqrt(-k / l2) * np.sinh(s), u2))
    else:
        i = int(np.argmax(abs(lam)))
        l, u1, u2 = lam[i], R[:, i], R[:, 1 - i]
        p, r = np.array([d, e]) @ u1, np.array([d, e]) @ u2
        L = 2 * max(abs(box[1] - box[0]), abs(box[3] - box[2])) + 2
        if abs(r) > tol:  # a parabola l u^2 + 2 p u + 2 r v + f = 0
            u = np.linspace(-L, L, 4 * n)
            v = -(l * u * u + 2 * p * u + f) / (2 * r)
            curves.append(np.outer(u, u1) + np.outer(v, u2))
        else:  # parallel lines l u^2 + 2 p u + f = 0, each along u2
            disc = p * p - l * f
            if disc >= -tol:
                for s in ((1, -1) if disc > tol else (1,)):
                    u = (-p + s * np.sqrt(max(disc, 0))) / l
                    curves.append(_line(u * u1, u2, box))
    pieces = []
    for cv in curves:
        assert np.allclose(value(q, cv[:, 0], cv[:, 1]) / max(1.0, scale), 0, atol=1e-6 * (1 + abs(cv).max() ** 2))
        pieces += _clip(np.asarray(cv), box)
    return pieces


def through(points):
    """The coefficients (a, b, c, d, e, f) of the conic through five points, from the null space of the 5 by 6
    matrix with rows (x^2, 2 x y, y^2, 2 x, 2 y, 1)."""
    M = np.array([[x * x, 2 * x * y, y * y, 2 * x, 2 * y, 1.0] for x, y in points])
    _, s, vt = np.linalg.svd(M)
    assert s[-1] > 1e-9 * s[0], "the five points do not fix one conic"
    q = vt[-1]
    return q / q[np.argmax(abs(q))]
