"""G9, Chapter 9, fig:hcob-field. A gradient-like field with two zeros, and the field after a change near the line between them.

Before: xi = (x^2 - 1, y), the gradient of x^3/3 - x + y^2/2. Its zeros are p = (1, 0) of index 0 and p' = (-1, 0) of index 1.
After: xi + (1.6 b, 0) with a function b that is 0 outside of the dashed ellipse. The program checks the zeros, that the new
field has none, and that each drawn line of the new field leaves the picture on both sides.
"""

import numpy as np

from mhb.figlib import FULL, figure

X, Y, AX, AY = 2.3, 1.5, 1.75, 0.62


def bump(p):
    r = (p[0] / AX) ** 2 + (p[1] / AY) ** 2
    return 1 - 3 * (r * r) + 2 * r ** 3 if r < 1 else 0.0


def before(p):
    return np.array([p[0] ** 2 - 1, p[1]])


def after(p):
    return before(p) + np.array([1.6 * bump(p), 0])


assert np.allclose(before((1, 0)), 0) and np.allclose(before((-1, 0)), 0)
grid = [(x, y) for x in np.linspace(-X, X, 231) for y in np.linspace(-Y, Y, 151)]
assert min(np.hypot(*after(p)) for p in grid) > 0.04 and min(after((x, 0))[0] for x in np.linspace(-X, X, 2001)) > 0.1


def inside(p):
    return abs(p[0]) <= X + 1e-9 and abs(p[1]) <= Y + 1e-9


def line(f, p, sign, steps=4000, h=0.02):
    """The line of the field through p, up to the edge of the picture or to a zero, with steps of the length h."""
    out = [np.array(p, float)]
    for _ in range(steps):
        q = out[-1]
        def g(z):
            v = f(z)
            return sign * v / (np.hypot(*v) + 1e-6)
        k1 = g(q)
        k2 = g(q + h / 2 * k1)
        n = q + h * k2
        if not inside(n):
            return np.array(out), True
        if np.hypot(*f(n)) < 0.03:
            return np.array(out), False
        out.append(n)
    return np.array(out), False


SEEDS = [(s * x, t * Y) for x in (0.55, 1.35, 2.05) for s in (-1, 1) for t in (-1, 1)] + \
        [(X, y) for y in (-0.95, -0.45, 0.45, 0.95)]

ALT = ("Two panels with flow lines in a rectangle. In the first there are two marked points on the horizontal axis. Lines start at "
       "the right one in all directions, and one of them runs to the left one. In the second, inside a dashed ellipse the lines "
       "pass from left to right, and there is no marked point.")


def draw(ax, f):
    ax.view(-X - 0.05, X + 0.05, -Y - 0.05, Y + 0.05)
    for seed in SEEDS:
        pts, out = line(f, seed, -1)
        assert out or f is before
        pts = pts[::-1]
        if len(pts) < 12:
            continue
        ax.path(pts[::3] if len(pts) > 30 else pts, color="series1", width=0.8)
        k = int(0.62 * len(pts))
        ax.path(pts[k - 4:k + 1:4], color="series1", width=0.8, arrow="->")
    t = np.linspace(0, 2 * np.pi, 91)
    ax.path(np.stack([AX * np.cos(t), AY * np.sin(t)], axis=1), color="muted", width=0.9, dash="dashed", closed=True)


@figure("g9-hcob-field", size=(FULL, 1.8), panels=2, share=True, alt=ALT)
def field(a, b):
    draw(a, before)
    a.path([(1, 0), (0.05, 0)], color="series2", width=1.5, arrow="->")
    a.path([(0.1, 0), (-1, 0)], color="series2", width=1.5)
    a.path([(1, 0), (1.75, 0)], color="series1", width=0.8, arrow="->")
    a.path([(1.7, 0), (X, 0)], color="series1", width=0.8)
    a.path([(-X, 0), (-1.55, 0)], color="series1", width=0.8, arrow="->")
    a.path([(-1.6, 0), (-1, 0)], color="series1", width=0.8)
    for s in (-1, 1):
        a.path([(-1, 0), (-1, s * 0.85)], color="series1", width=0.8, arrow="->")
        a.path([(-1, s * 0.8), (-1, s * Y)], color="series1", width=0.8)
    a.point((1, 0), r=2.4)
    a.label((0.6, 0), "p", pos="below", gap=3)
    a.point((-1, 0), "p'", pos="below right", r=2.4, gap=4)
    draw(b, after)
    b.path([(-X, 0), (0.05, 0)], color="series2", width=1.5, arrow="->")
    b.path([(0, 0), (X, 0)], color="series2", width=1.5)
