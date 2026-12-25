"""N20, Chapter 11, fig:mnsr-newton. The minimal graph on [-1, 1]^2 with the edge values x^2 - y^2, for the step 1/16.

The program solves the difference equations with Newton's method, as the Go package of the chapter does, and checks
the residual, the symmetry u(y, x) = -u(x, y) and the height 0.167 at (1/2, 0).
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import FILL, tint

N = 32
H = 2 / N
G = np.linspace(-1, 1, N + 1)


def jet(u):
    p = (u[2:, 1:-1] - u[:-2, 1:-1]) / (2 * H)
    q = (u[1:-1, 2:] - u[1:-1, :-2]) / (2 * H)
    r = (u[2:, 1:-1] - 2 * u[1:-1, 1:-1] + u[:-2, 1:-1]) / H ** 2
    s = (u[2:, 2:] - u[2:, :-2] - u[:-2, 2:] + u[:-2, :-2]) / (4 * H * H)
    t = (u[1:-1, 2:] - 2 * u[1:-1, 1:-1] + u[1:-1, :-2]) / H ** 2
    return p, q, r, s, t


def step(u):
    p, q, r, s, t = jet(u)
    res = (1 + q * q) * r - 2 * p * q * s + (1 + p * p) * t
    m = N - 1
    k = np.arange(m * m).reshape(m, m)
    M = np.zeros((m * m, m * m))
    a, b, c, d, e = 1 + q * q, -2 * p * q, 1 + p * p, 2 * p * t - 2 * q * s, 2 * q * r - 2 * p * s
    w = {(0, 0): -2 * (a + c) / H ** 2, (1, 0): a / H ** 2 + d / (2 * H), (-1, 0): a / H ** 2 - d / (2 * H),
         (0, 1): c / H ** 2 + e / (2 * H), (0, -1): c / H ** 2 - e / (2 * H)}
    for i, j in ((1, 1), (-1, -1)):
        w[i, j], w[i, -j] = b / (4 * H * H), -b / (4 * H * H)
    for i in range(m):
        for j in range(m):
            for (di, dj), z in w.items():
                if 0 <= i + di < m and 0 <= j + dj < m:
                    M[k[i, j], k[i + di, j + dj]] += z[i, j]
    x = np.linalg.solve(M, -res.ravel()).reshape(m, m)
    new = u.copy()
    new[1:-1, 1:-1] += x
    return new, abs(x).max()


U = G[:, None] ** 2 - G[None, :] ** 2
for _ in range(12):
    U, change = step(U)
    if change < 1e-10:
        break
p, q, r, s, t = jet(U)
assert abs((1 + q * q) * r - 2 * p * q * s + (1 + p * p) * t).max() < 1e-8
assert abs(U + U.T).max() < 1e-10 and round(U[24, 16], 3) == 0.167, U[24, 16]


def level(z):
    """The points with x >= 0 and u = z > 0, one for each grid line in y, and the two ends on the edge."""
    e = (1 - z) ** 0.5
    out = [(1.0, -e)]
    for j, y in enumerate(G):
        c = U[16:, j]
        if abs(y) < e:
            i = int(np.argmax(c >= z))
            assert i > 0 and np.all(np.diff(c) > 0)
            out.append((G[16 + i - 1] + H * (z - c[i - 1]) / (c[i] - c[i - 1]), y))
    return out + [(1.0, e)]


ALT = ("(a) A saddle surface over a square that is drawn with dashed lines on the floor. Its edge is highest in the "
       "middle of two opposite sides and lowest in the middle of the other two. (b) The square with the level lines of"
       " the surface. The two diagonals have the level 0. Four solid curves on the left and four on the right, four "
       "dashed ones above and four below bend towards the center. The point one half on the first axis is marked, "
       "between the center and the innermost solid curve on the right.")


@figure("n20-mnsr-newton", size=(FULL * 0.95, 2.5), panels=2, share=False, view=(-60, 28), alt=ALT)
def draw(a, b):
    low = -1.25
    floor = [(-1, -1, low), (1, -1, low), (1, 1, low), (-1, 1, low)]
    a.path(floor, closed=True, color="muted", width=0.5, dash="dashed", layer=FILL)
    P = np.array([[(G[i], G[j], U[i, j]) for j in range(0, N + 1, 2)] for i in range(0, N + 1, 2)])
    for k in ((0, 0), (16, 0), (16, 16)):
        a.segment((*P[k][:2], low), P[k], color="muted", width=0.5, dash="dashed", layer=FILL)
    light = np.array([0.4, -0.5, 0.77])
    quads = [[P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]] for i in range(16) for j in range(16)]
    for z in sorted(quads, key=lambda z: float(a.camera.depth(np.mean(z, axis=0)))):
        n = np.cross(z[2] - z[0], z[3] - z[1])
        a.path(z, closed=True, color="muted", width=0.25, layer=FILL,
               fill=tint("accent", 0.95 - 0.6 * abs(float(n @ light)) / float(np.linalg.norm(n))))
    b.camera = None
    b.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], closed=True, color="ink", width=0.8)
    for s in (1, -1):
        b.segment((-1, -s), (1, s), color="accent", width=1.1)
    for z in (0.2, 0.4, 0.6, 0.8):
        for s in (1, -1):
            b.path([(s * x, y) for x, y in level(z)], color="accent", width=0.8)
            b.path([(y, s * x) for x, y in level(z)], color="ink", width=0.7, dash="densely dashed")
    b.point((0.5, 0), r"(\tfrac12, 0)", pos="left", gap=3, size="footnotesize")
