"""T4, Chapter 3, fig:tors-division.

Left: the torus C/Lambda for the square lattice Lambda = Z + Zi, drawn as its unit square, with the nine points
(a + bi)/3 for a, b = 0, 1, 2. They form the group (1/3)Lambda/Lambda of order 9, the image of E[3]. Right: the
graphs of psi_3(x) = 3x^4 - 6x^2 - 1 and f(x) = x^3 - x for y^2 = x^3 - x. The roots of psi_3 are
x = +-sqrt(1 + 2/sqrt 3), about +-1.468. Only the positive one has f(x) > 0, so it gives the two real points of
order 3, about (1.468, +-1.302); the other six points of order 3 are not real.

The method: the program checks the roots of psi_3 and the signs of f there, and computes y at the real root.
"""

import math

from mhb.figlib import FULL, figure

psi3 = lambda x: 3 * x ** 4 - 6 * x ** 2 - 1  # noqa: E731
f = lambda x: x ** 3 - x  # noqa: E731
R = math.sqrt(1 + 2 / math.sqrt(3))
assert abs(psi3(R)) < 1e-12 and abs(psi3(-R)) < 1e-12 and abs(R - 1.4679) < 1e-4
assert f(R) > 0 and f(-R) < 0
Y = math.sqrt(f(R))
assert abs(Y - 1.3017) < 1e-3
# psi_3 = 3(x^2 - (1 + 2/sqrt3))(x^2 - (1 - 2/sqrt3)) and 1 - 2/sqrt3 < 0: two real roots only
assert 1 - 2 / math.sqrt(3) < 0

ALT = ("Two panels. Left: a unit square with corners 0, 1, i and 1 + i, and a three by three grid of dots at the "
       "points (a + bi)/3, the dot at 0 labelled O. Right: two graphs, a quartic psi_3 shaped like a W that crosses "
       "the x-axis near -1.47 and 1.47, and the cubic x^3 - x; the crossing near 1.47 is marked where the cubic is "
       "positive.")


@figure("t4-tors-division", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.4), alt=ALT)
def division(a, b):
    a.view(-0.3, 1.3, -0.3, 1.3)
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5)
    for i in range(3):
        for j in range(3):
            a.point((i / 3, j / 3), r=1.8, color="series1")
    a.label((0, 0), "O", pos="below left")
    a.label((1, 0), "1", pos="below right")
    a.label((0, 1), "i", pos="above left")
    a.caption = r"$E[3]$ on the torus"
    b.aspect = "auto"
    b.view(-2.0, 2.5, -4.5, 4.5)
    b.axes(-1.9, 2.3, -4.2, 4.2, xticks=(-1, 1), yticks=(), over=0.2)
    b.function(psi3, -1.75, 1.75, ymax=4.2, color="series1")
    b.function(f, -1.85, 1.85, ymax=4.2, color="series2", width=0.8, dash="dashed")
    b.point((R, 0), r"x_0", pos="above left")
    b.point((-R, 0), hollow=True)
    b.label((1.25, 3.6), r"\psi_3", pos="left")
    b.label((1.85, 2.6), "f", pos="right")
    b.caption = r"$y^2 = x^3 - x$"
