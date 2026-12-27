"""G16, Chapter 12, fig:genf-three. The function f = sin pi x sin pi y sin pi (x + y) on the torus.

(a) Level lines on the square from -1/2 to 1/2. (b) The directions of the gradient on two circles around 0, where f is
close to pi^3 x y (x + y). The program asserts the three critical points with their values, that Newton's method from a
grid finds no other one, and that the gradient turns by -4 pi along a small circle.
"""

import math

import numpy as np

from mhb.figlib import figure, style

PI = math.pi


def f(x, y):
    return np.sin(PI * x) * np.sin(PI * y) * np.sin(PI * (x + y))


def grad(x, y):
    return PI * np.sin(PI * y) * np.sin(PI * (2 * x + y)), PI * np.sin(PI * x) * np.sin(PI * (x + 2 * y))


def small(x, y):
    """The gradient of pi^3 x y (x + y)."""
    return PI**3 * (2 * x * y + y * y), PI**3 * (x * x + 2 * x * y)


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


for p, value in (((0, 0), 0), ((1 / 3, 1 / 3), 3 * math.sqrt(3) / 8), ((-1 / 3, -1 / 3), -3 * math.sqrt(3) / 8)):
    assert math.isclose(f(*p), value, abs_tol=1e-12) and np.allclose(grad(*p), 0, atol=1e-12)
G = np.stack(np.meshgrid(np.arange(-60, 60) / 120, np.arange(-60, 60) / 120), axis=-1).reshape(-1, 2)
D = np.minimum.reduce([np.hypot(*((G - q + 0.5) % 1 - 0.5).T) for q in (0, 1 / 3, -1 / 3)])
assert np.hypot(*grad(G[:, 0], G[:, 1]))[D > 0.04].min() > 0.02
th = np.linspace(0, 2 * PI, 2001)
turn = np.unwrap(np.arctan2(*grad(0.05 * np.cos(th), 0.05 * np.sin(th))[::-1]))
assert math.isclose(turn[-1] - turn[0], -4 * PI, abs_tol=1e-9)
assert np.allclose(np.array(small(0.01, 0.007)), grad(0.01, 0.007), rtol=2e-3)

ALT = (
    "(a) A square with three black lines through its center: a horizontal one, a vertical one and a falling "
    "diagonal. They cut it into six sectors with solid blue and dashed orange level lines in turn. Black dots "
    "mark the center, a point in the upper right with closed solid lines around it, and a point in the lower left "
    "with closed dashed lines around it. (b) Three gray lines through a black dot, and blue arrows at sixteen "
    "points of a circle around it and at eight points of a smaller circle."
)


@figure("g16-genf-three", size=(5.0, 2.6), panels=2, share=False, alt=ALT)
def three(a, b):
    a.view(-0.56, 0.56, -0.56, 0.56)
    for lev in (0.03, 0.12, 0.27, 0.43, 0.57):
        for s, color, dash in ((1, "series1", "solid"), (-1, "series2", "dashed")):
            for run in contour(f, s * lev, (-0.5, 0.5, -0.5, 0.5)):
                a.path(run, color=color, width=0.9, dash=dash)
    a.polygon([(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)], color="ink", width=style.AXIS)
    for p, q in (((-0.5, 0), (0.5, 0)), ((0, -0.5), (0, 0.5)), ((-0.5, 0.5), (0.5, -0.5))):
        assert np.allclose(f(*(np.array(p)[:, None] + (np.array(q) - p)[:, None] * np.linspace(0, 1, 9))), 0,
                           atol=1e-12)
        a.segment(p, q, color="ink", width=0.9)
    a.point((1 / 3, 1 / 3), r=2.2)
    a.point((-1 / 3, -1 / 3), r=2.2)
    a.point((0, 0), r=2.2)
    b.view(-1.45, 1.45, -1.45, 1.45)
    for p, q in (((-1.4, 0), (1.4, 0)), ((0, -1.4), (0, 1.4)), ((-1, 1), (1, -1))):
        b.segment(p, q, color="light", width=0.9)
    b.circle((0, 0), 1.0, color="muted", width=0.5)
    for r, n in ((1.0, 16), (0.5, 8)):
        for k in range(n):
            t = 2 * PI * k / n
            p = np.array([r * math.cos(t), r * math.sin(t)])
            u = np.array(small(*p))
            u *= (0.17 if r == 1 else 0.13) / np.hypot(*u)
            b.arrow(p - u, p + u, color="series1", width=1.0)
    b.point((0, 0), r=2.2)
