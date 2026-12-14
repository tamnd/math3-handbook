"""Shared drawing for the figures of A1, Chapter 12 (no figure here): the eigen pairs of a symmetric 2 by 2 matrix,
the ellipse that is the image of the unit circle, surfaces z = f(x, y) drawn by the painter's method, and level
curves of a quadratic form computed in its principal axes.

Every point is computed from the matrix; the functions check the eigen pairs with assert before they return them.
"""

import math

import numpy as np

from mhb.figlib import Camera, style, tint


def eig_sym(S):
    """The eigenvalues (largest first) and unit eigenvectors (columns) of a symmetric matrix, checked: S q = l q,
    Q^T Q = I, and S = Q diag(l) Q^T."""
    S = np.asarray(S, float)
    assert np.allclose(S, S.T)
    lam, Q = np.linalg.eigh(S)
    lam, Q = lam[::-1], Q[:, ::-1]
    for k in range(Q.shape[1]):              # a fixed sign: the last nonzero entry is positive
        j = next(i for i in reversed(range(Q.shape[0])) if abs(Q[i, k]) > 1e-9)
        if Q[j, k] < 0:
            Q[:, k] = -Q[:, k]
    assert np.allclose(S @ Q, Q * lam) and np.allclose(Q.T @ Q, np.eye(len(lam)))
    assert np.allclose(Q @ np.diag(lam) @ Q.T, S)
    return lam, Q


def circle_pts(n=200, r=1.0):
    t = np.linspace(0, 2 * math.pi, n + 1)
    return np.stack([r * np.cos(t), r * np.sin(t)], axis=1)


def image(M, pts):
    M = np.asarray(M, float)
    return [tuple(M @ np.asarray(p, float)) for p in pts]


def surface(c, f, cam: Camera, lo=-1.0, hi=1.0, n=14, zclip=None, k_lo=0.92, k_hi=0.55, edge="muted"):
    """The graph z = f(x, y) over the square [lo, hi]^2 as n x n quadrilaterals, drawn back to front (the painter's
    method, right for a graph seen from above). Each cell gets a tint of the accent by its height: light low, darker
    high. With zclip=(z0, z1) the heights are cut to that range."""
    xs = np.linspace(lo, hi, n + 1)
    Z = np.array([[f(x, y) for x in xs] for y in xs])
    if zclip:
        Z = np.clip(Z, *zclip)
    zmin, zmax = float(Z.min()), float(Z.max())
    cells = []
    for i in range(n):
        for j in range(n):
            pts = np.array([(xs[j], xs[i], Z[i, j]), (xs[j + 1], xs[i], Z[i, j + 1]),
                            (xs[j + 1], xs[i + 1], Z[i + 1, j + 1]), (xs[j], xs[i + 1], Z[i + 1, j])])
            cells.append((float(cam.depth(pts.mean(axis=0))), pts))
    cells.sort(key=lambda t: t[0])
    for _, pts in cells:
        h = (pts[:, 2].mean() - zmin) / max(zmax - zmin, 1e-9)
        k = k_lo + (k_hi - k_lo) * h
        c.path(cam.project(pts), color=edge, width=0.25, closed=True, fill=tint("accent", k))
    return zmin, zmax


def level_curve(S, level, n=240, reach=3.0):
    """The points of x^T S x = level for a symmetric 2 by 2 matrix S, in pieces (a list of polylines), computed in
    the principal axes: l1 u^2 + l2 v^2 = level. Branches of hyperbolas stop at the distance `reach`."""
    lam, Q = eig_sym(S)
    l1, l2 = lam
    out = []
    if l1 > 0 and l2 > 0 and level > 0:
        t = np.linspace(0, 2 * math.pi, n + 1)
        uv = np.stack([math.sqrt(level / l1) * np.cos(t), math.sqrt(level / l2) * np.sin(t)], axis=1)
        out.append(uv @ Q.T)
    elif l1 > 0 > l2 and level != 0:
        # l1 u^2 - |l2| v^2 = level: for level > 0, u = +- sqrt(level/l1) cosh s, v = sqrt(level/|l2|) sinh s
        a, b = math.sqrt(abs(level) / l1), math.sqrt(abs(level) / -l2)
        smax = math.acosh(max(reach / min(a, b), 1.0001))
        s = np.linspace(-smax, smax, n)
        for sign in (1, -1):
            if level > 0:
                uv = np.stack([sign * a * np.cosh(s), b * np.sinh(s)], axis=1)
            else:
                uv = np.stack([a * np.sinh(s), sign * b * np.cosh(s)], axis=1)
            out.append(uv @ Q.T)
    elif l1 > 0 and abs(l2) < 1e-12 and level > 0:
        # l1 u^2 = level: two lines u = +- sqrt(level / l1)
        a = math.sqrt(level / l1)
        v = np.linspace(-reach, reach, 2)
        for sign in (1, -1):
            out.append(np.stack([np.full(2, sign * a), v], axis=1) @ Q.T)
    for piece in out:
        vals = np.einsum("ni,ij,nj->n", piece, np.asarray(S, float), piece)
        assert np.allclose(vals, level)
    return out


def axes2(c, r, color="muted"):
    c.segment((-r, 0), (r, 0), color=color, width=style.AXIS)
    c.segment((0, -r), (0, r), color=color, width=style.AXIS)
