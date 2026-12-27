"""N15, Chapter 3, fig:dhol-radius. The radius of convergence moves from a compact set to its hull.

The program checks that the bidisc of radius 0.2 around the points of K lies in the Hartogs figure, and that the bidisc
of the same radius around the point of the hull does not.
"""

import numpy as np

from mhb.figlib import WIDE, figure

A, B, R = 0.4, 0.6, 0.2
SHAPE = [(0, 0), (A, 0), (A, B), (1, B), (1, 1), (0, 1)]
K, Q = (0.7, 0.8), (0.7, 0.65)


def inside(x, y):
    return (x < 1) & (y < 1) & ((x < A) | (y > B))


g = np.stack(np.meshgrid(np.linspace(-0.999, 0.999, 41), np.linspace(-0.999, 0.999, 41)), axis=-1).reshape(-1, 2)
assert np.all(inside(K[0] + R * g[:, 0], K[1] + R * g[:, 1]))
assert not np.all(inside(Q[0] + R * g[:, 0], Q[1] + R * g[:, 1])) and inside(*Q)

ALT = ("Two charts with the axes |z| and |w|. In both an L-shaped region is filled: the part left of 0.4 and the part "
       "above 0.6. Left: the dot K at (0.7, 0.8) is the center of a square with the half side 0.2, which touches the "
       "lower edge of the upper part. Right: the dot a at (0.7, 0.65) lies on a short segment below K. The square of "
       "the same size around it leaves the region at the bottom.")


@figure("n15-dhol-radius", size=(WIDE, 2.2), panels=2, alt=ALT)
def radius(a, b):
    for c, m in ((a, K), (b, Q)):
        c.view(-0.2, 1.25, -0.2, 1.22)
        c.region(SHAPE, k=0.84, edge="accent", width=0.8)
        c.region([(m[0] + R * s, m[1] + R * t) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], k=0.6, edge="ink",
                 width=0.9)
        c.axes(0, 1.1, 0, 1.08, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(), yticks=(), zero="",
               over=0.06)
        for x, s in ((A, "0.4"), (1, "1")):
            c.label((x, 0), s, pos="below", size="footnotesize")
        for y, s in ((B, "0.6"), (1, "1")):
            c.label((0, y), s, pos="left", size="footnotesize")
        c.label((0.2, 0.3), "H", pos="center", color="accent")
    b.path([(A, B), (1, B)], color="accent", width=0.8)
    b.segment((0.7, B), K, color="ink", width=1.4)
    a.point(K, "K", pos="right", r=2.4, size="footnotesize")
    b.point(K, "K", pos="right", r=2.0, size="footnotesize")
    b.point(Q, "a", pos="left", r=2.4, size="footnotesize")
    a.caption, b.caption = "a point of the circle", "a point of the hull"
