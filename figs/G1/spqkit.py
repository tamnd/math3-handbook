"""Shaded surfaces in space for G1, Chapter 3 (the torus, the cylinder, the Moebius band, the sphere).

A surface is a map F(u, v) -> R^3 on a grid of nu x nv cells. The cells are drawn from back to front by the depth of
their centres (the painter's order), with a tint that follows the angle between the normal and a fixed light. For a
closed surface the cells that face away from the eye are left out. Curves on the surface are cut into short pieces
that join the same order, so that the near cells cover the far pieces.
"""

import numpy as np

LIGHT = np.array([0.35, -0.45, 0.82]) / np.linalg.norm([0.35, -0.45, 0.82])


def torus(R=1.0, r=0.42):
    def F(u, v):
        return np.array([(R + r * np.cos(v)) * np.cos(u), (R + r * np.cos(v)) * np.sin(u), r * np.sin(v)])
    return F


def mobius(R=1.0, w=0.38):
    def F(u, v):          # u in [0, 2 pi], v in [-1, 1]
        s = w * v * np.cos(u / 2)
        return np.array([(R + s) * np.cos(u), (R + s) * np.sin(u), w * v * np.sin(u / 2)])
    return F


def torus_inside(R=1.0):
    def inside(m):        # the point of the core circle nearest to m
        return R * np.array([m[0], m[1], 0.0]) / np.hypot(m[0], m[1])
    return inside


def sphere(rad=1.0):
    def F(u, v):          # u the longitude, v the angle from the south pole
        return rad * np.array([np.sin(v) * np.cos(u), np.sin(v) * np.sin(u), -np.cos(v)])
    return F


def surface(c, F, u0, u1, v0, v1, nu, nv, inside=None, curves=(), color="accent", lo=0.25, hi=0.9,
            edge="muted", width=0.25, bias=0.08):
    """Draw the surface F on [u0, u1] x [v0, v1]. curves is a list of (pts, style) with pts an array of points in
    space on the surface; style is a dict for c.path. For a closed surface, inside(m) is a point inside the solid near
    the point m, which fixes the outward normal; the cells whose outward normal points away from the eye are left out.
    Returns the number of cells drawn."""
    cam = c.camera
    us = np.linspace(u0, u1, nu + 1)
    vs = np.linspace(v0, v1, nv + 1)
    P = np.array([[F(u, v) for v in vs] for u in us])
    items = []
    for i in range(nu):
        for j in range(nv):
            q = np.array([P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]])
            n = np.cross(q[2] - q[0], q[3] - q[1])
            if np.linalg.norm(n) < 1e-12:
                continue
            n /= np.linalg.norm(n)
            m = q.mean(axis=0)
            if inside is not None:
                if n @ (m - inside(m)) < 0:
                    n = -n
                if n @ cam.eye <= 0:
                    continue
            k = hi - (hi - lo) * abs(n @ LIGHT)
            items.append((float(cam.depth(m)), "cell", q, k))
    for pts, sty in curves:
        pts = np.asarray(pts, float)
        for a, b in zip(pts[:-1], pts[1:]):
            items.append((float(cam.depth((a + b) / 2)) + bias, "seg", (a, b), sty))
    items.sort(key=lambda t: t[0])
    cells = 0
    for _, kind, geo, s in items:
        if kind == "cell":
            c.path(geo, color=edge, width=width, closed=True, fill=f"{color}!{round(100 * (1 - s))}")
            cells += 1
        else:
            c.path(list(geo), **s)
    return cells
