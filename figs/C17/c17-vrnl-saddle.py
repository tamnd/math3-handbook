"""C17, Chapter 6, fig:vrnl-saddle. The function |x_1| - |x_2| and its two subdifferentials at 0.

Left: the square [-1, 1]^2 of the plane of x with the level lines f = c of f(x) = |x_1| - |x_2|, the region f < 0, that
is |x_2| > |x_1|, and one gradient for each open quadrant. The program checks the ends of the level lines, that f is
linear with the gradient (s_1, -s_2) on each quadrant, and that f(0, t) = -|t| < 0 for t != 0. Right: in the plane of
slopes the Clarke subdifferential [-1, 1]^2 and the limiting subdifferential [-1, 1] x {-1, 1}. The program checks that
the four gradients are the corners of the square, and that 0 is in the square but not on the two segments.
"""

import numpy as np

from mhb.figlib import FULL, figure


def f(x1, x2):
    return abs(x1) - abs(x2)


SIGNS = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
GRID = np.linspace(0, 1, 11)
for s1, s2 in SIGNS:
    for a in GRID:
        for b in GRID:
            assert abs(f(s1 * a, s2 * b) - (s1 * s1 * a - s2 * s2 * b)) < 1e-12   # linear piece, gradient (s1, -s2)
assert all(f(0, t) < 0 for t in (-1, -0.5, 0.5, 1))
GRADS = {(s1, -s2) for s1, s2 in SIGNS}
assert GRADS == {(1, 1), (1, -1), (-1, 1), (-1, -1)}
assert max(abs(0), abs(0)) <= 1 and abs(0) != 1                               # 0 in the square, not on y = +-1

LEVELS = (0.25, 0.5, 0.75)


def branch(c, s):
    """One of the two branches of f = c in the square, on the side s; for c < 0 the roles of the axes change."""
    m = 1 - abs(c)
    pts = [(1.0, m), (abs(c), 0.0), (1.0, -m)]
    pts = [(s * a, b) if c > 0 else (b, s * a) for a, b in pts]
    assert all(abs(f(*p) - c) < 1e-12 for p in pts)
    return pts


STEP = 0.3                              # the drawn length of a gradient is STEP times its length

ALT = ("Two panels. Left: a square with two crossing axes and its two diagonals. The upper and lower triangles are "
       "tinted. V-shaped level lines open to the four sides. In each quadrant an arrow crosses the diagonal, away "
       "from the vertical axis and toward the horizontal one. Right: a plane of slopes with a shaded square around "
       "the origin, whose top and bottom edges are drawn thick; the origin is inside the square and off the edges.")


@figure("c17-vrnl-saddle", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def saddle(left, right):
    left.view(-1.6, 1.75, -1.6, 1.75)
    for s in (1, -1):
        left.region([(0, 0), (1, s), (-1, s)], color="accent")
    for c in LEVELS:
        for s in (1, -1):
            for v in (c, -c):
                left.path(branch(v, s), color="muted", width=0.4)
    left.segment((-1, -1), (1, 1), color="muted", width=0.8)
    left.segment((-1, 1), (1, -1), color="muted", width=0.8)
    left.axes(-1.25, 1.35, -1.25, 1.35, xlabel="x_1", ylabel="x_2", xticks=(), yticks=(), over=0.0, zero="")
    for s1, s2 in SIGNS:
        p = np.array([0.5 * s1, 0.5 * s2])
        g = STEP * np.array([s1, -s2])
        left.arrow(tuple(p - g / 2), tuple(p + g / 2), color="ink", width=1.1)
    left.point((0, 0), r=1.6)
    left.label((0.55, 1), "f < 0", pos="above", size="footnotesize", gap=3)
    left.label((1, 0.45), "f > 0", pos="right", size="footnotesize", gap=3)
    left.caption = "level lines and gradients of $f$"
    right.view(-1.75, 1.75, -1.6, 1.75)
    right.axes(-1.4, 1.4, -1.4, 1.4, xlabel="v_1", ylabel="v_2", xticks=(), yticks=(), over=0.0, zero="")
    right.region([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="accent", edge="muted")
    right.segment((-1, 1), (1, 1), color="ink", width=2.4)
    right.segment((-1, -1), (1, -1), color="ink", width=2.4)
    right.point((0, 0), r=1.6)
    right.label((0, 0), "0", pos="below right", size="footnotesize", gap=3)
    right.point((1, 1), r=1.2)
    right.point((-1, -1), r=1.2)
    right.label((1, 1), "(1, 1)", pos="above right", size="footnotesize", gap=3)
    right.label((-1, -1), "(-1, -1)", pos="below left", size="footnotesize", gap=3)
    right.caption = "slopes at $0$"
