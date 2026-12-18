"""N10, Chapter 10, fig:chao-henon-zoom. The Henon attractor of (x, y) -> (1 - 1.4 x^2 + y, 0.3 x) and two
magnifications around its fixed point p = (0.6314, 0.1894).

The program follows the orbit of (0, 0) for 2 x 10^6 steps after 1000 steps of transient and marks the cells of a
grid of 200 by 110 cells in each window that hold a point of the orbit: (a) [-1.5, 1.5] x [-0.45, 0.45]; (b)
[0.55, 0.70] x [0.15, 0.21], the box drawn in (a); (c) [0.625, 0.64] x [0.186, 0.192], the box drawn in (b), as in
Henon's paper. What looks like one curve in (a) is a band of strands in (b), and each strand of (b) is again
several in (c). The program checks the fixed point, that every point stays in the window of (a), that the windows
of (b) and (c) hold at least 50000 and 2500 points, and that the middle column of the grid of (b) and of (c) meets
at least 3 separate runs of marked cells.
"""

import math

from chaokit import cells, draw_cells, henon

from mhb.figlib import FULL, figure, style

A, B = 1.4, 0.3
XF = (-(1 - B) + math.sqrt((1 - B) ** 2 + 4 * A)) / (2 * A)
P = (XF, B * XF)
assert abs(1 - A * P[0] ** 2 + P[1] - P[0]) < 1e-15
XS, YS = henon(2000000)
WINDOWS = [(-1.5, 1.5, -0.45, 0.45), (0.55, 0.70, 0.15, 0.21), (0.625, 0.64, 0.186, 0.192)]
NX, NY = 200, 110
assert ((XS >= -1.5) & (XS < 1.5) & (YS >= -0.45) & (YS < 0.45)).all()
CELLS = [cells(XS, YS, *w, NX, NY) for w in WINDOWS]


def inside(w):
    return int(((XS >= w[0]) & (XS < w[1]) & (YS >= w[2]) & (YS < w[3])).sum())


def runs(marked):
    js = sorted(j for i, j in marked if i == NX // 2)
    return sum(1 for k, j in enumerate(js) if k == 0 or j != js[k - 1] + 1)


assert inside(WINDOWS[1]) >= 50000 and inside(WINDOWS[2]) >= 2500
assert runs(CELLS[1]) >= 3 and runs(CELLS[2]) >= 3

ALT = ("Three panels. Left: the Henon attractor, a thin curved boomerang shape across the plane, with a small box "
       "drawn near its right-hand fold around the fixed point. Middle: that box enlarged, showing six nearly "
       "parallel strands in three groups. Right: a smaller box of the middle panel enlarged, where each strand is again "
       "several thinner strands.")


@figure("n10-chao-henon-zoom", size=(FULL, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def henon_zoom(*cs):
    for k, (c, w, m) in enumerate(zip(cs, WINDOWS, CELLS)):
        x0, x1, y0, y1 = w
        c.view(x0, x1, y0, y1)
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", width=style.AXIS, closed=True)
        draw_cells(c, m, x0, x1, y0, y1, NX, NY)
        c.point(P, color="ink", r=1.6, hollow=True)
        if k < 2:
            u0, u1, v0, v1 = WINDOWS[k + 1]
            c.path([(u0, v0), (u1, v0), (u1, v1), (u0, v1)], color="ink", width=style.CTRL, closed=True)
        c.caption = rf"$[{x0:g}, {x1:g}] \times [{y0:g}, {y1:g}]$"
