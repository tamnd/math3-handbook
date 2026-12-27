"""G16, Chapter 12, fig:genf-quadratic. Level lines of a quadratic form and of the form plus a bounded function.

(a) Q = x^2 - y^2. (b) Q + g with g = 1.2 cos 3x cos 3y. The set where the function is less than -3 is shaded. The
program asserts that this set has two parts in both pictures, one above and one below the axis y = 0, and that each
vertical line meets each part in a ray, so that the shaded polygons are right.
"""

import numpy as np

from mhb.figlib import figure, style

R, B = 3.0, -3.0


def q(x, y):
    return x**2 - y**2


def e(x, y):
    return x**2 - y**2 + 1.2 * np.cos(3 * x) * np.cos(3 * y)


def contour(f, level, box, n=80):
    """The level line of f in the box, as polylines: linear crossings on the edges of a triangulated grid."""
    x0, x1, y0, y1 = box
    v = f(np.linspace(x0, x1, n + 1)[:, None], np.linspace(y0, y1, n + 1)[None, :]) - level
    v = np.where(v == 0, 1e-12, v)
    link, where = {}, {}

    def cut(p, q):
        if v[p] * v[q] >= 0:
            return None
        s, t = sorted((p, q))
        r = v[s] / (v[s] - v[t])
        g = (np.array(s) + r * (np.array(t) - np.array(s))) / n
        return (s, t), (x0 + g[0] * (x1 - x0), y0 + g[1] * (y1 - y0))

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
        k = next((k for k in link if len(link[k]) == 1), next(iter(link)))
        run = [k]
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


def edge(f):
    """The heights h(x) > 0 with f(x, y) < B exactly for |y| > h(x), for x with h(x) < R."""
    xs, ys = np.linspace(-R, R, 401), np.linspace(0, 6, 6001)
    below = f(xs[:, None], ys[None, :]) < B
    k = np.argmax(below, axis=1)
    assert below[:, -1].all() and all(row[i:].all() for row, i in zip(below, k)) and k.min() > 0
    assert np.allclose(f(xs, ys[k]), B, atol=0.02) and np.allclose(f(xs, -ys[k]), B, atol=0.02)
    return xs[ys[k] < R], ys[k][ys[k] < R]


ALT = (
    "Two squares with gray level lines. (a) The level lines are smooth hyperbolas that open to the left, to the "
    "right, to the top and to the bottom. The regions at the top and at the bottom are shaded blue and have a "
    "thick blue boundary. (b) The level lines are wavy, and one more small closed line goes around the center. "
    "Again there is one shaded region at the top and one at the bottom, now with wavy boundaries."
)


@figure("g16-genf-quadratic", size=(5.0, 2.6), panels=2, alt=ALT)
def quadratic(a, b):
    for c, f in ((a, q), (b, e)):
        c.view(-R - 0.2, R + 0.2, -R - 0.2, R + 0.6)
        xs, hs = edge(f)
        for s in (1, -1):
            c.region([(xs[0], s * R), *zip(xs, s * hs), (xs[-1], s * R)], color="series1", k=0.72)
        for lev in (-6, B, -1.2, 0.4, 1.8, 3.6, 6):
            for run in contour(f, lev, (-R, R, -R, R)):
                assert np.allclose(f(run[:, 0], run[:, 1]), lev, atol=0.03)
                c.path(run, color="series1" if lev == B else "muted", width=1.2 if lev == B else 0.7)
        c.polygon([(-R, -R), (R, -R), (R, R), (-R, R)], color="ink", width=style.AXIS)
    a.caption = "the form $Q$"
    b.caption = "the function $Q + g$"
