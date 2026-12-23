"""N13, Chapter 8, fig:hhs-levels. Two level sets of a maximal function on the plane with their Whitney cubes.

f is a sum of three Gaussian functions with the integral 0. The kernels are the Gaussian function and its two first partial
derivatives with the scales t = 2^(j/4), so all convolutions have closed forms. The program checks the integral, that the sets
{M > 1/4} and {M > 1/8} are nested and lie in the picture, and that the cubes satisfy dist(Q, E) >= diam Q. It draws the
cubes with sides of at least 1/16. The lemma of the text has 4 diam Q, and those cubes are too small for a picture.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

BUMPS = [(1.0, 1.7, 1.8, 0.40), (-1.0, 3.1, 2.1, 0.32), (-0.9, 2.5, 3.4, 0.8 * 0.1 ** 0.5)]
SCALES = [2 ** (j / 4) for j in range(-24, 13)]
W, HT, N = 5.0, 5.0, 48  # the box and the number of grid steps in a unit
LEVELS = (1 / 8, 1 / 4)
assert abs(sum(c * s * s for c, _, _, s in BUMPS)) < 1e-12


def conv(x, y, t):
    """f * phi_t and the two convolutions with the partial derivatives."""
    out = [0 * x, 0 * x, 0 * x]
    for c, px, py, s in BUMPS:
        v = s * s + t * t
        g = c * s * s / v * np.exp(-((x - px) ** 2 + (y - py) ** 2) / (2 * v))
        out = [out[0] + g, out[1] - t * (x - px) / v * g, out[2] - t * (y - py) / v * g]
    return out


def maximal(x, y):
    m = 0 * x
    for t in SCALES:
        for u in conv(x, y, t):
            m = np.maximum(m, np.abs(u))
    return m


def contour(z, c):
    """The closed level lines z = c on the grid, by triangles, so that no cell is ambiguous."""
    nx, ny = z.shape
    link = {}

    def cut(p, q):
        a, b = z[p] - c, z[q] - c
        if (a > 0) == (b > 0):
            return None
        key = (min(p, q), max(p, q))
        s = a / (a - b)
        return key, ((p[0] + s * (q[0] - p[0])) / N, (p[1] + s * (q[1] - p[1])) / N)

    pos = {}
    above = z > c
    for i in range(nx - 1):
        for j in range(ny - 1):
            k = int(above[i:i + 2, j:j + 2].sum())
            if k in (0, 4):
                continue
            a, b, d, e = (i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)
            for tri in ((a, b, d), (a, d, e)):
                hits = [h for h in (cut(tri[0], tri[1]), cut(tri[1], tri[2]), cut(tri[2], tri[0])) if h]
                if hits:
                    (k1, p1), (k2, p2) = hits
                    pos[k1], pos[k2] = p1, p2
                    link.setdefault(k1, []).append(k2)
                    link.setdefault(k2, []).append(k1)
    assert all(len(v) == 2 for v in link.values())
    lines = []
    while link:
        start = next(iter(link))
        line, at, back = [], start, None
        while at in link:
            nxt = link.pop(at)
            line.append(pos[at])
            back, at = at, nxt[0] if nxt[0] != back else nxt[1]
        lines.append(line[::3])
    return lines


X, Y = np.meshgrid(np.arange(int(W * N) + 1) / N, np.arange(int(HT * N) + 1) / N, indexing="ij")
F = sum(c * np.exp(-((X - px) ** 2 + (Y - py) ** 2) / (2 * s * s)) for c, px, py, s in BUMPS)
M = maximal(X, Y)
SETS = [contour(M, c) for c in LEVELS]


def cubes(lines, z, c):
    """The maximal dyadic squares with dist(Q, E) >= diam Q and a side of at least 1/16. E is the complement."""
    edge = np.array([p for line in lines for p in line])

    def good(x, y, s):
        i, j = min(int(round((x + s / 2) * N)), z.shape[0] - 1), min(int(round((y + s / 2) * N)), z.shape[1] - 1)
        if z[i, j] <= c:
            return False
        dx = np.maximum(np.maximum(x - edge[:, 0], edge[:, 0] - x - s), 0)
        dy = np.maximum(np.maximum(y - edge[:, 1], edge[:, 1] - y - s), 0)
        return np.min(np.hypot(dx, dy)) >= math.sqrt(2) * s

    out, todo = [], [(float(x), float(y), 1.0) for x in range(int(W)) for y in range(int(HT))]
    while todo:
        x, y, s = todo.pop()
        if good(x, y, s):
            out.append((x, y, s))
        elif s > 1 / 16:
            todo += [(x + a * s / 2, y + b * s / 2, s / 2) for a in (0, 1) for b in (0, 1)]
    return out


assert max(M[0].max(), M[-1].max(), M[:, 0].max(), M[:, -1].max()) < LEVELS[0]
assert [len(s) for s in SETS] == [1, 2]
CUBES = [cubes(lines, M, c) for lines, c in zip(SETS, LEVELS)]

ALT = ("Three panels. Left: level lines of f around three centers, solid for positive and dashed for negative values. Middle: a large "
       "shaded set, filled with squares that become smaller toward its boundary. Right: the set of the higher level, which is smaller, "
       "with its own squares.")


@figure("n13-hhs-levels", size=(FULL * 0.95, 2.0), panels=3, share=True, aspect="equal", alt=ALT)
def levels(left, *right):
    x0, x1, y0, y1 = 0.55, 4.05, 0.65, 4.1
    left.view(x0, x1, y0, y1)
    for v in (0.1, 0.3, 0.5, 0.7):
        for line in contour(F, v):
            left.path(line, color="accent", width=0.9, closed=True)
        for line in contour(-F, v):
            left.path(line, color="ink", width=0.8, dash="dashed", closed=True)
    left.caption = "level lines of $f$"
    for c, lines, sq, name in zip(right, SETS, CUBES, (r"the set above $\frac18$", r"the set above $\frac14$")):
        c.view(x0, x1, y0, y1)
        for line in lines:
            c.region(line, color="accent", k=0.85)
        for x, y, s in sq:
            c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="ink", width=0.35, closed=True)
        for line in lines:
            c.path(line, color="accent", width=1.0, closed=True)
        c.caption = name
