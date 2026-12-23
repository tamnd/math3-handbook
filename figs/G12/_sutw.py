"""Shared by the pictures of G12, Chapter 6: spheres with shaded regions, seen from a fixed direction.

The visible half of the unit sphere is the unit disk of the page. The map (s, t) -> (s sqrt(1 - t^2/2),
t sqrt(1 - s^2/2)) takes a square onto this disk. On a grid in the square the program finds the closed curves round the
region where a function is above a level, and maps them to the disk.
"""

import math

import numpy as np


class Eye:
    """The direction from the center to the eye, and the two axes of the page."""

    def __init__(self, azimuth=30.0, elevation=20.0):
        a, e = math.radians(azimuth), math.radians(elevation)
        self.eye = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
        self.right = np.array([-math.sin(a), math.cos(a), 0.0])
        self.up = np.cross(self.eye, self.right)
        assert np.allclose([self.eye @ self.right, self.up @ self.up, self.up @ self.eye], [0, 1, 0])

    def page(self, v):
        v = np.asarray(v, float)
        return np.stack([v @ self.right, v @ self.up], axis=-1)

    def sphere(self, u, w):
        """The visible point of the sphere over the point (u, w) of the page."""
        d = np.sqrt(np.maximum(0.0, 1 - u * u - w * w))
        return u[..., None] * self.right + w[..., None] * self.up + d[..., None] * self.eye


def disk(s, t):
    return s * np.sqrt(1 - t * t / 2), t * np.sqrt(1 - s * s / 2)


def area(p):
    x, y = p[:, 0], p[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - y * np.roll(x, -1)))


def loops(f, eye, n=60):
    """The closed curves round {f > 0} on the visible half, as page points: positive area round the region, negative
    area round a hole in it. The largest comes first."""
    g = np.linspace(-1, 1, n + 1)
    g = np.concatenate([[-1.0], g, [1.0]])          # the outer ring repeats the edge, with a negative value
    s, t = np.meshgrid(g, g, indexing="ij")
    v = f(np.moveaxis(eye.sphere(*disk(s, t)), -1, 0)) + 1e-9 * np.ones_like(s)
    ring = np.zeros_like(v, bool)
    ring[[0, -1], :] = ring[:, [0, -1]] = True
    v = np.where(ring, -1.0, v)
    nxt = {}

    def cut(p, q):
        """The key of the cut between two neighbor nodes."""
        return (p, q) if p < q else (q, p)

    m = len(g)
    for i in range(m - 1):
        for j in range(m - 1):
            c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            up = [v[p] > 0 for p in c]
            if all(up) or not any(up):
                continue
            # walk round the cell counterclockwise; the region is on the left of each piece
            leave = [k for k in range(4) if up[k] and not up[(k + 1) % 4]]
            enter = [k for k in range(4) if not up[k] and up[(k + 1) % 4]]
            joined = sum(v[p] for p in c) > 0
            for k in leave:
                if len(enter) == 1:
                    e = enter[0]
                else:
                    e = next(x for x in enter if (x - k) % 4 == (1 if joined else 3))
                nxt[cut(c[k], c[(k + 1) % 4])] = cut(c[e], c[(e + 1) % 4])
    out = []
    while nxt:
        k0, k = next(iter(nxt.items()))
        del nxt[k0]
        ks = [k0]
        while k != k0:
            ks.append(k)
            k = nxt.pop(k)
        pts = []
        for p, q in ks:
            x = v[p] / (v[p] - v[q])
            a = np.array([g[p[0]], g[p[1]]])
            b = np.array([g[q[0]], g[q[1]]])
            z = np.array(disk(*(a + x * (b - a))))
            if not pts or np.linalg.norm(z - pts[-1]) > 2e-3:
                pts.append(z)
        if len(pts) > 2:
            out.append(np.array(pts))
    return sorted(out, key=lambda p: -abs(area(p)))


def share(ls):
    """The share of the disk that the loops of a region cover."""
    return sum(area(p) for p in ls) / math.pi


def signs(c, f, eye, center=(0.0, 0.0), r=1.0, k=0.5, n=60):
    """A sphere on the canvas c, shaded where f > 0, with the zero curves of f."""
    o = np.asarray(center, float)
    ls = loops(f, eye, n)
    # compare the area with a count on the page
    x = np.linspace(-1, 1, 201)
    u, w = np.meshgrid(x, x)
    inside = u * u + w * w < 1
    val = f(eye.sphere(u, w)[inside].T) + 1e-9
    assert abs(share(ls) - np.mean(val > 0)) < 0.02, (share(ls), np.mean(val > 0))
    from mhb.figlib import tint
    for p in ls:
        c.path(o + r * p, closed=True, color="muted", width=0.45,
               fill=tint("accent", k) if area(p) > 0 else "white", layer=1)
    c.circle(o, r, color="ink", width=0.8, layer=2)
