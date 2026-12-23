"""G8, Chapter 12, fig:boch-opening.

(a) The level lines 2x + y = c, c a multiple of 1/4, on the unit square with opposite sides glued. Along them the form 2 dx + dy
is 0.

(b) The surface q(x, y)^2 + (z/2.5)^2 = 0.1^2 with q = x(x - 1)^2(x - 2) + y^2 is closed and has genus 2. It is seen from the
direction of the z-axis, in the projection (x, y, z) -> (x, y), and it is lighter where z is larger. On the upper half let u be
the harmonic function with u = 0 on the outer curve q = 0.1, z = 0, and u = 1 on the two inner curves q = -0.1, z = 0. The form
that is du on the upper half and minus the mirror image of du on the lower half is a harmonic 1-form of the whole surface,
since u is constant on the three curves. The figure has the level lines of u at the heights c + k/12, where c = u(1, 0) is
the value at the saddle.

The upper half is cut into triangles: a grid of cubes is cut into tetrahedra, and the function q^2 + (z/2.5)^2 - 0.01 is linear on
each edge. u is the minimum of the Dirichlet integral of the metric of R^3 over the functions that are linear on the triangles. The program checks
that the triangles have the Euler characteristic -1, that u is symmetric in x -> 2 - x and y -> -y, and that a coarser grid gives
the same c up to 0.01.
"""

import itertools

import numpy as np

from g8bochkit import conjugate, cut_out, grid_triangles, levels, thin
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

R, S = 0.1, 2.5


def q(x, y):
    return x * (x - 1) ** 2 * (x - 2) + y * y


def surface(h, nz):
    """Points and triangles of the upper half, from cubes with the sides h, h and S R/(nz - 1/2)."""
    m, n = round(1.12 / h), round(0.68 / h)
    xs, ys = 1 + h * (np.arange(-m, m) + 0.5), h * (np.arange(-n, n) + 0.5)
    zs = S * R / (nz - 0.5) * np.arange(nz + 1)
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    P = np.stack([X, Y, Z], axis=-1).reshape(-1, 3)
    F = q(P[:, 0], P[:, 1]) ** 2 + (P[:, 2] / S) ** 2 - R * R
    shape = X.shape
    corner = np.arange(len(P)).reshape(shape)[:-1, :-1, :-1].ravel()
    step = (shape[1] * shape[2], shape[2], 1)
    names, points, triangles = {}, [], []

    def cut(a, b):
        k = (a, b) if a < b else (b, a)
        if k not in names:
            w = F[k[0]] / (F[k[0]] - F[k[1]])
            names[k] = len(points)
            points.append(P[k[0]] + w * (P[k[1]] - P[k[0]]))
        return names[k]

    for perm in itertools.permutations(step):
        T = np.stack([corner, corner + perm[0], corner + perm[0] + perm[1], corner + sum(perm)], axis=1)
        inside = F[T] < 0
        k = inside.sum(axis=1)
        for t, s in zip(T[(k > 0) & (k < 4)], inside[(k > 0) & (k < 4)]):
            a, b = [int(x) for x in t[s]], [int(x) for x in t[~s]]
            if len(a) == 1 or len(b) == 1:
                one, three = (a[0], b) if len(a) == 1 else (b[0], a)
                triangles.append([cut(one, x) for x in three])
            else:
                c = [cut(a[0], b[0]), cut(a[0], b[1]), cut(a[1], b[1]), cut(a[1], b[0])]
                triangles += [[c[0], c[1], c[2]], [c[0], c[2], c[3]]]
    return np.array(points), np.array(triangles)


def harmonic(P, T):
    """The function u: 0 on the outer curve, 1 on the inner curves, and harmonic between them."""
    edge = P[:, 2] == 0
    outer = q(P[:, 0], P[:, 1]) > 0
    i, j, w = [], [], []
    for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        x, y = P[T[:, a]] - P[T[:, c]], P[T[:, b]] - P[T[:, c]]
        area = np.linalg.norm(np.cross(x, y), axis=1)
        i.append(T[:, a])
        j.append(T[:, b])
        w.append((x * y).sum(axis=1) / np.maximum(area, 1e-14) / 2)
    i, j, w = np.concatenate(i), np.concatenate(j), np.concatenate(w)
    n = len(P)

    def A(u):
        d = w * (u[i] - u[j])
        return np.bincount(i, d, n) - np.bincount(j, d, n)

    u0 = np.where(edge & ~outer, 1.0, 0.0)
    diag = np.maximum(np.bincount(i, w, n) + np.bincount(j, w, n), 1e-9) ** -0.5 * ~edge
    v, steps = conjugate(lambda x: diag * A(diag * x) + edge * x, -diag * A(u0), 1e-9)
    return u0 + diag * v, steps


def value(P, T, u, x, y):
    """u at the point above (x, y)."""
    a, b, c = P[T[:, 0], :2], P[T[:, 1], :2], P[T[:, 2], :2]
    det = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0])
    with np.errstate(all="ignore"):
        s = ((x - a[:, 0]) * (c[:, 1] - a[:, 1]) - (y - a[:, 1]) * (c[:, 0] - a[:, 0])) / det
        t = ((b[:, 0] - a[:, 0]) * (y - a[:, 1]) - (b[:, 1] - a[:, 1]) * (x - a[:, 0])) / det
        k = np.flatnonzero((s >= -1e-9) & (t >= -1e-9) & (s + t <= 1 + 1e-9))[0]
    return (1 - s[k] - t[k]) * u[T[k, 0]] + s[k] * u[T[k, 1]] + t[k] * u[T[k, 2]]


P0, T0 = surface(0.04, 6)
C0 = value(P0, T0, harmonic(P0, T0)[0], 1, 0)
P, T = surface(0.025, 9)
U, STEPS = harmonic(P, T)
C = value(P, T, U, 1, 0)
edges = {tuple(sorted(e)) for t in T.tolist() for e in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))}
assert len(P) - len(edges) + len(T) == -1
assert abs(C - C0) < 0.01
for x, y in ((0.4, 0.45), (0.05, 0.1), (1.2, 0.2)):
    base = value(P, T, U, x, y)
    for x1, y1 in ((2 - x, y), (x, -y), (2 - x, -y)):
        assert abs(value(P, T, U, x1, y1) - base) < 0.01
print("points", len(P), "steps", STEPS, "u at the saddle", round(C, 4), "coarse", round(C0, 4))

N = 160
GX, GY = np.linspace(-0.08, 2.08, N + 1), np.linspace(-0.62, 0.62, N + 1)
GP = np.array([(x, y) for x in GX for y in GY])
GT, GQ = grid_triangles(N, N), q(GP[:, 0], GP[:, 1])
ALT = ("Two panels. On the left a square with parallel slanted lines. On the right a closed surface with two holes, seen from above. "
       "Closed curves run around each hole and around the whole surface. Between the holes two curves cross at a marked point.")


@figure("g8-boch-opening", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.9), share=False, alt=ALT)
def opening(a, b):
    for k in range(1, 12):
        c = k / 4
        ends = [(x, c - 2 * x) for x in (0, 1) if 0 <= c - 2 * x <= 1] + [((c - y) / 2, y) for y in (0, 1) if 0 < c - y < 2]
        a.path(ends[:2], color="accent", width=0.9)
    a.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=0.8)
    bands = 10
    holes = [thin(line, 0.02) for line in levels(GP, GT, GQ, -R)]
    assert len(holes) == 2
    for k in range(2 * bands):
        c = R * (1 - k / bands)
        shade = np.sqrt(max(0.0, 1 - (c / R * (1 - 0.5 / bands)) ** 2))
        for line in levels(GP, GT, GQ, c if abs(c) > 1e-9 else 1e-6):
            b.path(cut_out(thin(line, 0.02), holes), closed=True, color=None, fill=tint("muted", 0.45 + 0.45 * shade))
    for line in holes:
        b.path(line, closed=True, color="ink", width=0.8)
    for line in levels(GP, GT, GQ, R):
        b.path(thin(line, 0.02), closed=True, color="ink", width=0.8)
    top = P[:, :2]
    for k in range(-12, 13):
        c = C + k / 12
        if not 0.02 < c < 0.98 or k == 0:
            continue
        for line in levels(top, T, U, c):
            b.path(thin(line, 0.03), color="accent", width=0.8)
    for line in levels(top, T, U, C):
        # near the saddle the four branches are drawn as segments to it
        far = np.linalg.norm(line - [1, 0], axis=1) > 0.05
        cuts = np.flatnonzero(np.diff(far.astype(int))) + 1
        for part, f in zip(np.split(line, cuts), np.split(far, cuts)):
            if f[0] and len(part) > 1:
                pts = [np.array([1.0, 0.0])] * int(np.linalg.norm(part[0] - [1, 0]) < 0.12)
                pts += list(thin(part, 0.03))
                pts += [np.array([1.0, 0.0])] * int(np.linalg.norm(part[-1] - [1, 0]) < 0.12)
                b.path(pts, color="accent", width=1.4)
    b.point((1, 0), r=1.7)
