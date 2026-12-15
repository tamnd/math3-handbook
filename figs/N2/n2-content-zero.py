"""N2, Chapter 10, fig:mult-content-zero.

The graph of f(x) = x^2 on [0, 1] covered by n = 8 rectangles. Over the k-th piece [(k-1)/8, k/8] the rectangle has
the height f(k/8) - f((k-1)/8), the oscillation of f there, so the rectangles cover the graph and their total area is
(1/8)(f(1) - f(0)) = 1/8. With n pieces the total is 1/n, as small as we like: the graph has content zero.

The method: the program checks that each point of the graph on a fine grid lies in one of the rectangles, and that
the areas add up to 1/8.
"""

import numpy as np

from mhb.figlib import figure

N = 8
EDGES = np.linspace(0, 1, N + 1)
RECTS = [(EDGES[k], EDGES[k + 1], EDGES[k] ** 2, EDGES[k + 1] ** 2) for k in range(N)]
assert abs(sum((b - a) * (d - c) for a, b, c, d in RECTS) - 1 / N) < 1e-12
for x in np.linspace(0, 1, 2001):
    assert any(a <= x <= b and c <= x * x <= d for a, b, c, d in RECTS)
ALT = ("The curve y = x squared from x = 0 to x = 1 rises from the origin to the point (1, 1). Eight shaded "
       "rectangles of width 1/8 sit along it like a staircase, each as tall as the rise of the curve over its "
       "piece, so together they cover the curve and have total area 1/8.")


@figure("n2-content-zero", size=(2.6, 2.4), alt=ALT)
def cover(c):
    c.axes(0, 1.1, 0, 1.1, xticks=[0.5, 1], yticks=[0.5, 1], xticklabels=["", "1"], yticklabels=["", "1"])
    for a, b, lo, hi in RECTS:
        c.polygon([(a, lo), (b, lo), (b, hi), (a, hi)], fill="accent!25", color="accent", width=0.5)
    c.function(lambda x: x * x, 0, 1, color="ink", width=1.0)
    c.label((0.62, 0.62 ** 2), "y = x^2", pos="below right", size="small")
