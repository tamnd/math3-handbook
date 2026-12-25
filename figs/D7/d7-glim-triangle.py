"""D7, Chapter 11, fig:glim-triangle. The edge density and the triangle density of all graphs with 2 to 6 vertices, and
of the three sequences of the opening near the edge density 1/2.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from glimkit import edge_density, folded, growing, sample, triangle_density  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402


def small(n):
    """All pairs (edges, triangles) of graphs with n vertices."""
    pairs = list(combinations(range(n), 2))
    place = {p: 1 << k for k, p in enumerate(pairs)}
    masks = [place[a, b] | place[a, c] | place[b, c] for a, b, c in combinations(range(n), 3)]
    return {(m.bit_count(), sum(m & t == t for t in masks)) for m in range(1 << len(pairs))}


CLOUD = sorted({(2 * e / n ** 2, 6 * t / n ** 3) for n in range(2, 7) for e, t in small(n)})
assert all(t <= p ** 1.5 + 1e-12 for p, t in CLOUD)
SIZES = (10, 20, 40, 80, 160)
SEQUENCES = [[sample(lambda x, y: 0.5, n, 1)[0] for n in SIZES], [folded(n) for n in SIZES],
             [growing(n, 1) for n in SIZES]]
DOTS = [[(edge_density(g), triangle_density(g)) for g in s] for s in SEQUENCES]
LIMITS = [(0.5, 1 / 8), (0.5, 1 / 4), (0.5, 1 / 6)]
assert all(abs(s[-1][0] - p) < 0.02 and abs(s[-1][1] - t) < 0.02 for s, (p, t) in zip(DOTS, LIMITS, strict=True))
X0, X1, Y0, Y1 = 0.38, 0.62, 0.04, 0.28
assert all(X0 < p < X1 and Y0 < t < Y1 for s in DOTS for p, t in s)

ALT = ("Left: a square with the edge density to the right and the triangle density upward. Small gray dots lie below a "
       "curve that rises from the origin to the upper right corner, many of them on the lower axis for edge densities "
       "up to one half. Right: a small part of the square with three red rings above each other. Black dots come "
       "close to each ring; those of the highest ring are on a vertical line below it.")


@figure("d7-glim-triangle", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def draw(a, b):
    a.axes(0, 1, 0, 1, xlabel="", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.05)
    a.function(lambda t: t ** 1.5, 0, 1, color="ink", width=style.VECTOR)
    a.scatter(CLOUD, color="muted", r=1.0)
    a.path([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], closed=True, width=style.AXIS)
    a.label((0.72, 0.72 ** 1.5), "t^{3/2}", pos="above left", size="footnotesize")
    size = X1 - X0

    def at(p, t):
        return (p - X0) / size, (t - Y0) / size
    b.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, width=style.AXIS)
    for p in (0.4, 0.5, 0.6):
        b.tick(at(p, Y0))
        b.label(at(p, Y0), f"{p:g}", pos="below", size="footnotesize")
    for t in (0.05, 0.1, 0.15, 0.2, 0.25):
        b.tick(at(X0, t), (1, 0))
        b.label(at(X0, t), f"{t:g}", pos="left", size="footnotesize")
    for s in DOTS:
        b.points([at(p, t) for p, t in s], r=1.5)
    for p, t in LIMITS:
        x, y = at(p, t)
        b.circle((x, y), 0.03, color="series5", width=style.CURVE)
