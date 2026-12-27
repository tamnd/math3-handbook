"""N15, Chapter 8, fig:aset-injective. The map (u, v) -> (u, H(u, v)) with H = v + u/2 + uv/2 on a grid.

For each u the map v -> H(u, v) is injective, since its derivative 1 + u/2 is not 0.
"""

import numpy as np

from mhb.figlib import FULL, figure

S = 0.8
GRID = np.linspace(-S, S, 5)
MARK = (0.4, 0.4)


def image(u, v):
    return u, v + u / 2 + u * v / 2


assert min(1 + GRID / 2) > 0
assert all(np.isclose(image(u, S)[1] - image(u, -S)[1], 2 * S * (1 + u / 2)) for u in GRID)
ALT = ("On the left, a square with five vertical lines and five thin horizontal lines, and one point on the fourth "
       "vertical line. On the right, the same five vertical lines have other lengths and other heights, and the thin "
       "lines are slanted. The image of the point is on the fourth vertical line again, but higher.")


@figure("n15-aset-injective", size=(FULL, 2.4), panels=2, alt=ALT)
def draw(a, b):
    for c, f, name in ((a, lambda u, v: (u, v), r"\zeta_2"), (b, image, "H")):
        c.axes(-1.1, 1.2, -1.05, 1.6, xlabel=r"\zeta_1", ylabel=name, xticks=[], yticks=[], over=0.2, zero="")
        for v in GRID:
            c.segment(f(-S, v), f(S, v), color="muted", width=0.5)
        for u in GRID:
            here = np.isclose(u, MARK[0])
            c.segment(f(u, -S), f(u, S), color="accent", width=1.8 if here else 0.9)
        c.point(f(*MARK), color="ink", r=2.4)
    a.caption = "vertical lines"
    b.caption = "their images"
