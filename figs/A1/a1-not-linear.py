"""A1, Chapter 6, fig:not-linear. Two maps of the plane that are not linear, drawn by the image of the square grid.

(a) The translation by (1, 0.5): the image grid is square, but the origin, marked by a dot, moves to (1, 0.5).
(b) The map (x, y) -> (x, y + x^2/4): the origin stays, the vertical lines stay vertical, and the horizontal lines
become parabolas. The method: the program samples each grid line at 40 points and applies the map to each sample;
it checks that each map fails one rule of a linear map.
"""

import numpy as np
from c6kit import grid_image, square_grid

from mhb.figlib import FULL, figure

T = np.array([1.0, 0.5])


def shift(p):
    return p + T


def bend(p):
    return np.array([p[0], p[1] + p[0] ** 2 / 4])


assert np.allclose(shift(np.zeros(2)), T)                                   # the origin moves
u, v = np.array([2.0, 0.0]), np.array([-2.0, 0.0])
assert np.allclose(bend(np.zeros(2)), 0) and not np.allclose(bend(u + v), bend(u) + bend(v))   # sums fail
WINDOW = (-2.6, 2.6, -2.2, 2.6)


ALT = ("A grey square grid lies behind both panels. (a) v to v + (1, 0.5): a square grid, shifted; an open circle "
       "at the origin, a dot at (1, 0.5). (b) (x, y) to (x, y + x squared over 4): the vertical lines stay, the "
       "horizontal lines become upward parabolas; a dot at the origin.")


@figure("a1-not-linear", size=(FULL, 2.3), panels=2, alt=ALT)
def not_linear(a, b):
    for c, f in ((a, shift), (b, bend)):
        c.view(*WINDOW)
        square_grid(c, -4, 4)
        grid_image(c, f, -4, 4)
        c.segment((WINDOW[0], 0), (WINDOW[1], 0), color="muted", width=0.5)
        c.segment((0, WINDOW[2]), (0, WINDOW[3]), color="muted", width=0.5)
        c.point((0, 0), color="ink", hollow=True)
        c.point(f(np.zeros(2)), color="accent")
    a.label(T, r"(1, 0.5)", pos="above right")
    a.caption = r"$\mathbf{v} \mapsto \mathbf{v} + (1, 0.5)$"
    b.caption = r"$(x, y) \mapsto (x, y + x^2/4)$"
