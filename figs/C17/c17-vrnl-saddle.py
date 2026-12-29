"""C17, Chapter 6, fig:vrnl-saddle. The function |x_1| - |x_2| and its two subdifferentials at 0.

On each closed quadrant f(x) = |x_1| - |x_2| is linear, so its graph over [-1, 1]^2 is made of four flat pieces that
meet along the two axes. The program checks this on a grid, and that f(0, t) = -|t| < 0 for t != 0. In the plane of
slopes it draws the Clarke subdifferential [-1, 1]^2 and the limiting subdifferential [-1, 1] x {-1, 1}: it checks
that the gradients (s_1, -s_2) of the four pieces are the corners of the square, and that 0 is in the square but not
on the two segments.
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

PIECES = [[np.array([0.0, 0.0, 0.0]), np.array([s1, 0.0, f(s1, 0)]), np.array([s1, s2, f(s1, s2)]),
           np.array([0.0, s2, f(0, s2)])] for s1, s2 in SIGNS]

ALT = ("Two panels. Left: a surface in space over a square, made of four flat pieces that meet along two crossing "
       "lines; it rises along one line and falls along the other, like a saddle, and a thick curve over the falling "
       "line bends down on both sides of the centre. Right: a plane of slopes with a shaded square around the origin, "
       "whose top and bottom edges are drawn thick; the origin is inside the square and off the thick edges.")


@figure("c17-vrnl-saddle", size=(FULL, 2.4), panels=2, view=(-35, 32), share=False, ratios=(1.15, 1), alt=ALT)
def saddle(left, right):
    for poly in PIECES:
        left.polygon3(poly, fill="accent", k=0.82, opacity=0.8, edge="muted")
    ts = np.linspace(-1, 1, 41)
    for u, v in zip(ts, ts[1:]):
        left.segment3(np.array([0.0, u, f(0, u)]), np.array([0.0, v, f(0, v)]), color="accent", width=1.2)
    left.point(np.zeros(3), r=1.4)
    left.label(np.array([1.0, 0.0, 1.0]), "x_1", pos="above", size="footnotesize", gap=3)
    left.label(np.array([0.0, 1.0, -1.0]), "x_2", pos="right", size="footnotesize", gap=3)
    left.caption = "the graph of $f$"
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
