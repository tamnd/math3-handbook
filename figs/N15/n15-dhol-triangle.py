"""N15, Chapter 3, fig:dhol-triangle. The Hartogs triangle and a neighborhood of its closure.

The program checks with random points that the Hartogs figure H_c lies in the union of the triangle and the small
bidisc.
"""

import numpy as np

from mhb.figlib import WIDE, figure

E, C = 0.25, 0.6
rng = np.random.default_rng(6)
x, y = rng.random((2, 4000))
h = (x < C) & ((x < E) | (y > C))
assert np.all((x[h] < y[h]) | ((x[h] < E) & (y[h] < E)))
assert np.any((x < C) & ~h & (x < y))

ALT = ("Two charts with the axes |z| and |w|. Left: the filled triangle with the corners (0, 0), (0, 1) and (1, 1). "
       "The origin is a hollow dot. Right: the same triangle and a small square with the side 0.25 at the origin. A "
       "darker L-shaped region is the part of the strip left of 0.6 that lies left of 0.25 or above 0.6. A dashed line "
       "closes the strip.")


@figure("n15-dhol-triangle", size=(WIDE, 2.2), panels=2, alt=ALT)
def triangle(a, b):
    for c in (a, b):
        c.view(-0.2, 1.25, -0.2, 1.22)
        c.region([(0, 0), (1, 1), (0, 1)], k=0.84, edge="accent", width=0.8)
    b.region([(0, 0), (E, 0), (E, E), (0, E)], k=0.84, edge="accent", width=0.8)
    b.region([(0, 0), (E, 0), (E, C), (C, C), (C, 1), (0, 1)], k=0.6, edge="ink", width=0.9)
    b.path([(E, 0), (C, 0), (C, C)], color="ink", width=0.9, dash="dashed")
    for c in (a, b):
        c.axes(0, 1.1, 0, 1.08, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(), yticks=(), zero="",
               over=0.06)
        c.label((1, 0), "1", pos="below", size="footnotesize")
        c.label((0, 1), "1", pos="left", size="footnotesize")
        c.tick((1, 0), (0, 1))
    a.point((0, 0), hollow=True, r=2.2)
    a.label((0.33, 0.7), "T", pos="center", color="accent")
    b.label((E, 0), r"\varepsilon", pos="below", size="footnotesize")
    b.label((C, 0), "c", pos="below", size="footnotesize")
    b.label((0, C), "c", pos="left", size="footnotesize")
    b.label((0.3, 0.8), "H_c", pos="center", color="ink")
    a.caption, b.caption = "the triangle", "a neighborhood"
