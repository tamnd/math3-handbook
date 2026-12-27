"""N15, Chapter 2, fig:hart-log. The union of two bidiscs and its hull, in two coordinates.

The program checks with random points that the hull {|z| < 2, |w| < 2, |zw| < 2} is the convex hull in the logarithms.
"""

import numpy as np

from mhb.figlib import WIDE, figure

L2 = np.log(2)
rng = np.random.default_rng(4)
p = 2 * rng.random((2000, 2))
q = np.log(p)
hull = p[:, 0] * p[:, 1] < 2
line = q[:, 0] + q[:, 1] < L2
assert np.array_equal(hull, line)
union = ((p[:, 0] < 1) & (p[:, 1] < 2)) | ((p[:, 0] < 2) & (p[:, 1] < 1))
assert np.all(hull[union]) and np.any(hull & ~union)
x = np.linspace(1, 2, 60)
CURVE = np.column_stack([x, 2 / x])
assert np.allclose(np.log(CURVE).sum(axis=1), L2)

ALT = ("Two pictures. Left: axes |z| and |w| from 0 to 2. An L-shaped region, the union of two rectangles, is filled. A "
       "darker region between the inner corner (1, 1) and a curve from (1, 2) to (2, 1) is added. Right: the same sets in "
       "the plane of the logarithms. The union of two quarter planes is filled, and the darker part is a triangle under a "
       "straight line.")


@figure("n15-hart-log", size=(WIDE, 2.2), panels=2, alt=ALT)
def log(a, b):
    a.view(-0.35, 2.75, -0.35, 2.55)
    a.region([(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)], k=0.84)
    a.region([(1, 1), *map(tuple, CURVE[::-1])], k=0.45)
    a.path(CURVE, color="accent", width=1.5)
    a.path([(1, 2), (1, 1), (2, 1)], color="ink", width=0.7)
    a.path([(0, 2), (1, 2)], color="accent", width=0.9)
    a.path([(2, 0), (2, 1)], color="accent", width=0.9)
    a.axes(0, 2.25, 0, 2.2, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(1, 2), yticks=(1, 2), zero="",
           over=0.1)
    a.label((1.42, 1.42), r"\lvert zw \rvert = 2", pos="above right", size="footnotesize", color="accent")
    m = -1.35
    b.view(-1.4, 1.75, -1.4, 1.5)
    b.region([(m, m), (L2, m), (L2, 0), (0, 0), (0, L2), (m, L2)], k=0.84)
    b.region([(0, 0), (L2, 0), (0, L2)], k=0.45)
    b.path([(0, L2), (0, 0), (L2, 0)], color="ink", width=0.7)
    b.path([(m, L2), (0, L2), (L2, 0), (L2, m)], color="accent", width=1.5)
    b.axes(m, 1.05, m, 1.05, xlabel="", ylabel=r"\log \lvert w \rvert", xticks=(), yticks=(),
           zero="", over=0.1)
    b.point((0, L2), r=2.0)
    b.point((L2, 0), r=2.0)
    b.label((0, L2), r"\log 2", pos="above right", size="footnotesize")
    b.label((L2, 0), r"\log 2", pos="above right", size="footnotesize")
    b.label((1.18, 0), r"\log \lvert z \rvert", pos="below", size="footnotesize")
    a.caption, b.caption = "absolute values", "logarithms"
