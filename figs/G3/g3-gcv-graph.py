"""G3, Chapter 6, fig:gcv-graph.

Left: the graph of h(x, y) = x^2/2 - y^2/2 + x^3/3 over [-1, 1]^2. The origin is a critical point, the tangent plane
there is z = 0, and the thick curve is where the graph meets that plane, the set h = 0. Right: the level curves
h = c (solid) and the level curves of the quadratic part q(x, y) = x^2/2 - y^2/2 of Taylor's formula (dashed), for
c = -0.3, -0.15, 0, 0.15, 0.3. The Hessian matrix at the origin is diag(1, -1), so K = -1 there by prop:gcv-graph,
and near the origin the level curves of h look like those of q: hyperbolas and the two lines y = +-x.

The method: the level curve h = c is y = +-sqrt(x^2 + 2x^3/3 - 2c) on the intervals of x where the root is real.
The program finds the ends of the intervals by bisection, joins the upper and the lower halves where they meet on
y = 0, and checks that h = c at sample points of each curve.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

LEVELS = [-0.3, -0.15, 0.0, 0.15, 0.3]


def h(x, y):
    return x * x / 2 - y * y / 2 + x ** 3 / 3


def curves(expr, a=-1.0, b=1.0, n=400):
    """The curves y = +-sqrt(expr(x)) over [a, b], clipped to |y| <= 1, joined where expr = 0 inside [a, b]."""
    xs = np.linspace(a, b, n + 1)
    pieces, cur = [], []
    for x0, x1 in zip(xs[:-1], xs[1:]):
        s0, s1 = expr(x0) >= 0, expr(x1) >= 0
        if s0:
            cur.append(x0)
        if s0 != s1:
            lo, hi = (x0, x1)
            for _ in range(60):
                mid = (lo + hi) / 2
                if (expr(mid) >= 0) == s0:
                    lo = mid
                else:
                    hi = mid
            cur.append(lo)
            if s0:
                pieces.append(cur)
                cur = []
    if expr(b) >= 0:
        cur.append(b)
    if cur:
        pieces.append(cur)
    out = []
    for p in pieces:
        up = [(x, math.sqrt(max(expr(x), 0))) for x in p]
        down = [(x, -y) for x, y in up]
        if abs(expr(p[0])) < 1e-9 or abs(expr(p[-1])) < 1e-9:      # a turning point: one curve through it
            if abs(expr(p[0])) < 1e-9:
                pts = up[::-1] + down[1:]
            else:
                pts = up + down[::-1][1:]
            out.append(pts)
        else:
            out += [up, down]
    res = []
    for pts in out:                                                 # clip to |y| <= 1
        seg = []
        for q in pts:
            if abs(q[1]) <= 1:
                seg.append(q)
            elif seg:
                res.append(seg)
                seg = []
        if len(seg) > 1:
            res.append(seg)
    return res


H_LINES = {c: curves(lambda x, c=c: x * x + 2 * x ** 3 / 3 - 2 * c) for c in LEVELS}
Q_LINES = {c: curves(lambda x, c=c: x * x - 2 * c) for c in LEVELS}
for c in LEVELS:
    for seg in H_LINES[c]:
        assert all(abs(h(x, y) - c) < 1e-6 for x, y in seg)
    for seg in Q_LINES[c]:
        assert all(abs(x * x / 2 - y * y / 2 - c) < 1e-6 for x, y in seg)
ALT = ("Two panels. Left: a saddle-shaped sheet over a square, with a thick curve on it shaped like a slanted X "
       "where the sheet crosses its tangent plane at the centre. Right: a square map of level curves, solid for the "
       "sheet and dashed for its quadratic part: the dashed ones are hyperbolas around a cross of two straight "
       "lines, the solid ones are bent hyperbolas around a cross with curved arms, and the two families agree near "
       "the centre and drift apart near the edges.")


@figure("g3-gcv-graph", size=(FULL, 2.3), panels=2, share=False, view=(-55, 30), alt=ALT)
def graph(a, b):
    s = Scene(a)
    s.surface(grid(lambda x, y: np.array([x, y, h(x, y)]), -1, 1, -1, 1, 20, 20), color="accent", edge="accent",
              width=0.03, k=(0.3, 0.85))
    for seg in H_LINES[0.0]:
        s.curve([np.array([x, y, 0.0]) for x, y in seg], color="ink", width=1.1, bias=0.05)
    s.dot(np.zeros(3), r=0.04, color="ink", bias=0.1)
    s.draw()
    b.camera = None
    b.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="muted", width=0.4)
    for c in LEVELS:
        for seg in Q_LINES[c]:
            b.path(seg, color="muted", width=0.7, dash="dashed")
        for seg in H_LINES[c]:
            b.path(seg, color="ink", width=0.8)
    b.label((1, -1), "x", pos="right", size="footnotesize")
    b.label((-1, 1), "y", pos="left", size="footnotesize")
