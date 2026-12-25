"""G6, Chapter 7, fig:ajac-symmetric-square. Pairs of points and the coordinates s_1 = x_1 + x_2, s_2 = x_1 x_2.

(a) The square -1 <= x_1, x_2 <= 1 with the diagonal and three pairs of mirror points. The half below the diagonal is
shaded. (b) The image of the square: the region between the parabola s_1^2 = 4 s_2 and the two lines
s_2 = s_1 - 1 and s_2 = -s_1 - 1, the images of the sides x_i = 1 and x_i = -1. The program checks that mirror points
have the same image, that the image lies in this region, and that the diagonal goes to the parabola.
"""

import numpy as np

from mhb.figlib import FULL, figure

PAIRS = [(0.8, 0.2), (0.45, -0.7), (-0.25, -0.75)]


def image(x, y):
    return (x + y, x * y)


for x in np.linspace(-1, 1, 21):
    assert abs(image(x, x)[0] ** 2 - 4 * image(x, x)[1]) < 1e-12
    for y in np.linspace(-1, 1, 21):
        s, p = image(x, y)
        assert image(y, x) == (s, p) and s * s >= 4 * p - 1e-12 and p >= abs(s) - 1 - 1e-12

ALT = ("Two panels. (a) A square with axes x 1 and x 2 and its diagonal. Three pairs of dots lie at mirror positions "
       "on the two sides of the diagonal, joined by dashed lines. (b) The plane of s 1 and s 2 with a shaded region "
       "between a parabola above and two lines that meet below. Three dots lie in the region.")


@figure("g6-ajac-symmetric-square", size=(FULL * 0.9, 2.35), panels=2, ratios=(1.0, 1.35), share=False, alt=ALT)
def plot(a, b):
    a.region([(-1, -1), (1, -1), (1, 1)], color="accent", k=0.84)
    a.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="ink", width=0.8, closed=True)
    a.segment((-1, -1), (1, 1), color="accent", width=1.3)
    a.path([(-1, -1.0), (1.3, -1.0)], color="ink", width=0.5, arrow="->")
    a.path([(-1.0, -1), (-1.0, 1.3)], color="ink", width=0.5, arrow="->")
    a.label((1.3, -1), "x_1", pos="right", size="footnotesize")
    a.label((-1, 1.3), "x_2", pos="above", size="footnotesize")
    for x, y in PAIRS:
        a.helper((x, y), (y, x))
        a.point((x, y), r=1.8)
        a.point((y, x), r=1.8, hollow=True)

    t = np.linspace(-1, 1, 121)
    par = [(2 * x, x * x) for x in t]
    b.region(par + [(0, -1)], color="accent", k=0.84)
    b.segment((-2, 1), (0, -1), color="ink", width=0.8)
    b.segment((0, -1), (2, 1), color="ink", width=0.8)
    b.curve(par, color="accent", width=1.3)
    b.path([(-2.2, 0), (2.35, 0)], color="ink", width=0.5, arrow="->")
    b.path([(0, -1.25), (0, 1.4)], color="ink", width=0.5, arrow="->")
    b.label((2.35, 0), "s_1", pos="right", size="footnotesize")
    b.label((0, 1.4), "s_2", pos="above", size="footnotesize")
    b.label(par[100], "s_1^2 = 4 s_2", pos="above left", color="accent", size="footnotesize", gap=4)
    for x, y in PAIRS:
        b.point(image(x, y), r=1.8)
