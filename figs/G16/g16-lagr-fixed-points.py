"""G16, Chapter 4, fig:lagr-fixed-points. A function on the torus and the midpoint map that belongs to it.

(a) Level lines of f = cos 2 pi X + cos 2 pi Y + cos 2 pi (X + Y), found on a grid of squares. (b) Arrows from the
points of a grid to their images under Q = q + eps f_Y, P = p - eps f_X, where f is taken at the midpoint and eps =
0.008. The program asserts that f has exactly the six critical points, their kinds, that these points are fixed, and
that the map keeps the area.
"""

import math

import numpy as np

from mhb.figlib import figure, style

EPS = 0.008
TAU = 2 * math.pi


def f(x, y):
    return np.cos(TAU * x) + np.cos(TAU * y) + np.cos(TAU * (x + y))


def grad(z):
    x, y = z[..., 0], z[..., 1]
    s = np.sin(TAU * (x + y))
    return -TAU * np.stack([np.sin(TAU * x) + s, np.sin(TAU * y) + s], axis=-1)


def hess(z):
    x, y = z
    c = math.cos(TAU * (x + y))
    return -TAU**2 * np.array([[math.cos(TAU * x) + c, c], [c, math.cos(TAU * y) + c]])


def phi(z):
    """The midpoint map, by fixed point steps."""
    z = np.asarray(z, float)
    w = z
    for _ in range(80):
        g = EPS * grad((z + w) / 2)
        w = z + np.stack([g[..., 1], -g[..., 0]], axis=-1)
    return w


MAX, MIN = [(0.0, 0.0)], [(1 / 3, 1 / 3), (2 / 3, 2 / 3)]
SAD = [(0.5, 0.0), (0.0, 0.5), (0.5, 0.5)]
ALL = np.array(MAX + MIN + SAD)
assert np.allclose(grad(ALL), 0, atol=1e-12) and np.allclose(phi(ALL), ALL, atol=1e-12)
for pts, sign in ((MAX, (-1, -1)), (MIN, (1, 1)), (SAD, (-1, 1))):
    for z in pts:
        assert tuple(np.sign(np.linalg.eigvalsh(hess(z)))) == sign
# Newton steps from a fine grid find no other critical point.
for z in np.stack(np.meshgrid(np.arange(24) / 24 + 0.01, np.arange(24) / 24 + 0.013), axis=-1).reshape(-1, 2):
    for _ in range(60):
        s = np.linalg.lstsq(hess(z), grad(z), rcond=None)[0]
        z = z - s * min(1, 0.1 / max(np.hypot(*s), 1e-12))
    if np.hypot(*grad(z)) < 1e-9:
        assert np.abs((z - ALL + 0.5) % 1 - 0.5).max(axis=1).min() < 1e-6
U = np.stack(np.meshgrid(np.arange(20) / 20, np.arange(20) / 20), axis=-1)
e = 1e-5
du, dv = (phi(U + [e, 0]) - phi(U - [e, 0])) / (2 * e), (phi(U + [0, e]) - phi(U - [0, e])) / (2 * e)
assert np.allclose(du[..., 0] * dv[..., 1] - du[..., 1] * dv[..., 0], 1, atol=1e-7)


def contour(level, n=72):
    """The level line of f in the unit square, as polylines: linear crossings on the edges of a triangulated grid."""
    x = np.arange(n + 1) / n
    v = f(x[:, None], x[None, :]) - level
    link = {}

    def cut(p, q):
        a, b = v[p], v[q]
        if a * b >= 0:
            return None
        s, t = sorted((p, q))
        r = v[s] / (v[s] - v[t])
        return (s, t), (np.array(s) + r * (np.array(t) - np.array(s))) / n

    where = {}
    for i in range(n):
        for j in range(n):
            o, a, b, c = (i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)
            for tri in ((o, a, c), (a, b, c)):
                hit = [h for h in (cut(tri[0], tri[1]), cut(tri[1], tri[2]), cut(tri[2], tri[0])) if h]
                if len(hit) == 2:
                    for (k, p), (m, _) in (hit, hit[::-1]):
                        where[k] = p
                        link.setdefault(k, []).append(m)
    out = []
    while link:
        start = next((k for k in link if len(link[k]) == 1), next(iter(link)))
        run, k = [start], start
        while link.get(k):
            m = link[k].pop()
            link[m].remove(k)
            if not link[k]:
                del link[k]
            run.append(m)
            k = m
        link.pop(k, None)
        out.append(np.array([where[r] for r in run]))
    return out


ALT = ("Two squares with the same marks: a dot at each of the four corners, two small circles on the diagonal, and"
       " small squares at the center and at the middle of each side. In the left square three straight lines join "
       "the small squares, and gray curves run around the corner dots and around the two circles. In the right "
       "square there are many short blue arrows. They are short near the marks, longer between them, and turn "
       "around the two circles.")


def marks(c):
    for x in (0, 1):
        for y in (0, 1):
            c.point((x, y), r=2.6)
        for z in ((0.5, x), (x, 0.5)):
            square(c, z)
    square(c, (0.5, 0.5))
    for z in MIN:
        c.point(z, hollow=True, r=2.6)


def square(c, z, h=0.021):
    x, y = z
    c.path([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], color="ink", width=0.9, closed=True,
           fill="white")


@figure("g16-lagr-fixed-points", size=(5.0, 2.6), panels=2, alt=ALT)
def fixed(a, b):
    for c in (a, b):
        c.view(-0.09, 1.09, -0.12, 1.09)
    for lev in (-1.4, -1.2, -1.0001, -0.7, -0.2, 0.4, 1.1, 1.9, 2.6):
        for run in contour(lev):
            assert np.allclose(f(run[:, 0], run[:, 1]), lev, atol=0.02)
            a.path(run[::2] if len(run) % 2 else np.concatenate([run[::2], run[-1:]]), color="muted",
                   width=0.9 if lev == -1.0001 else 0.6)
    for c in (a, b):
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR)
        for x in (0, 1):
            c.label((x, -0.02), str(x), pos="below", size="footnotesize")
    for i in range(12):
        for j in range(12):
            z = np.array([(i + 0.5) / 12, (j + 0.5) / 12])
            w = phi(z)
            if np.hypot(*(w - z)) > 0.012:
                b.arrow(z, w, color="series1", width=0.7)
            else:
                b.segment(z, w, color="series1", width=0.7)
    marks(a)
    marks(b)
    a.caption = "level lines of $f$"
    b.caption = "the map"
