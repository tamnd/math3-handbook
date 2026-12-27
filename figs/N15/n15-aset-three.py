"""N15, Chapter 8, fig:aset-three. Real points of w^2 = z^3, of zw = 0 and of x^2 = y^2 z.

The umbrella has the points (ys, y, s^2). The program draws small pieces of it from back to front.
"""

import numpy as np

from mhb.figlib import FULL, Camera, figure, tint

T = np.linspace(-1, 1, 81)
CUSP = np.column_stack([T**2, T**3])
assert np.allclose(CUSP[:, 1] ** 2, CUSP[:, 0] ** 3)
CAM = Camera(-80, 18)
S, Y = np.linspace(-1, 1, 17), np.linspace(-1, 1, 9)


def umbrella(y, s):
    p = np.array([y * s, y, s * s])
    assert np.isclose(p[0] ** 2, p[1] ** 2 * p[2])
    return p


ALT = ("Three panels. On the left, a curve with a sharp corner at 0 that opens to the right: a cusp. In the middle, "
       "two lines that cross at 0. On the right, a surface in space: two sheets rise from a line, cross each other "
       "along the vertical z-axis and bend apart. Below the surface only the vertical line goes on.")


@figure("n15-aset-three", size=(FULL, 2.2), panels=3, share=False, alt=ALT)
def draw(a, b, c):
    a.axes(-0.5, 1.0, -1, 1, xlabel="z", ylabel="w", xticks=[], yticks=[], over=0.2, zero="")
    a.curve(CUSP, width=1.4)
    b.axes(-1, 1, -1, 1, xlabel="z", ylabel="w", xticks=[], yticks=[], over=0.2, zero="")
    b.segment((-1, 0), (1, 0), color="accent", width=1.6)
    b.segment((0, -1), (0, 1), color="accent", width=1.6)
    cells = [np.array([umbrella(y, s) for y, s in ((y0, s0), (y1, s0), (y1, s1), (y0, s1))])
             for y0, y1 in zip(Y, Y[1:]) for s0, s1 in zip(S, S[1:])]
    c.segment(CAM.project((0, 0, -0.6)), CAM.project((0, 0, 0)), color="accent", width=1.6)
    for q in sorted(cells, key=lambda q: CAM.depth(q.mean(axis=0))):
        c.path(CAM.project(q), closed=True, color="muted", width=0.3, fill=tint("accent", 0.75))
    c.segment(CAM.project((0, 0, 0)), CAM.project((0, 0, 1.0)), color="accent", width=1.6)
    c.arrow(CAM.project((0, 0, 1)), CAM.project((0, 0, 1.45)), color="ink", width=0.6)
    c.label(CAM.project((0, 0, 1.45)), "z", pos="above")
    a.caption = "a corner"
    b.caption = "a crossing"
    c.caption = "a line of crossings"
