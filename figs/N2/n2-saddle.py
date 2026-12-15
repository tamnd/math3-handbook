"""N2, Chapter 7, fig:ext-saddle.

The saddle f(x, y) = x^2 - y^2 over the square |x|, |y| <= 1. Along the x-axis the graph is the parabola z = x^2,
which has a minimum at 0; along the y-axis it is z = -y^2, which has a maximum at 0. The two parabolas are drawn on
the surface.

The method: the program checks that f is 0 at the origin, positive at (t, 0) and negative at (0, t) for t != 0.
"""

import numpy as np

from mhb.figlib import figure

f = lambda x, y: x * x - y * y
for t in (-0.5, -0.1, 0.1, 0.5):
    assert f(t, 0) > 0 > f(0, t)
assert f(0, 0) == 0

ALT = ("A saddle surface over a square. A curve along the x-direction runs up on both sides of the centre, like the "
       "seat of a saddle seen from the side; a curve along the y-direction runs down on both sides. The centre point "
       "is lowest on the first curve and highest on the second.")

N = 12


@figure("n2-saddle", size=(3.4, 2.4), view=(35, 24), alt=ALT)
def saddle(a):
    a.axes3((1.5, 1.5, 1.3))
    g = np.linspace(-1, 1, N + 1)
    for i in range(N):
        for j in range(N):
            quad = [(g[i], g[j]), (g[i + 1], g[j]), (g[i + 1], g[j + 1]), (g[i], g[j + 1])]
            a.polygon3([(x, y, f(x, y)) for x, y in quad], fill="accent", k=0.45, opacity=0.85, width=0.3)
    ts = np.linspace(-1, 1, 41)
    for p, q in zip(ts[:-1], ts[1:]):
        a.segment3((p, 0, f(p, 0)), (q, 0, f(q, 0)), color="accent", width=1.4)
        a.segment3((0, p, f(0, p)), (0, q, f(0, q)), color="ink", width=1.4)
    a.point((0, 0, 0))
    a.label((1, 0, 1), "z = x^2", pos="right", size="footnotesize", color="accent")
    a.label((0, 1, -1), "z = -y^2", pos="right", size="footnotesize")
