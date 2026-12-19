"""T4, Chapter 2, fig:glaw-real.

Top left: the real points of y^2 = x^3 - 2, with Delta = -1728 < 0, one piece through the 2-torsion point
(cbrt 2, 0). Top right: the group drawn as one circle, with O at the top and the point of order 2 opposite it.
Bottom left: the real points of y^2 = x^3 - x, with Delta = 64 > 0, the branch E^0(R) through (1, 0) and O, and the
oval through (-1, 0) and (0, 0). Bottom right: the group drawn as two circles, the first with O and (1, 0), the second
with (-1, 0) and (0, 0), each pair opposite.

The method: the program checks the sign of Delta = -16(4a^3 + 27b^2) for both curves, and the real roots of the cubics.
"""

import math

from mhb.figlib import FULL, figure


def delta(a, b):
    return -16 * (4 * a ** 3 + 27 * b ** 2)


assert delta(0, -2) == -1728 and delta(-1, 0) == 64
C2 = 2 ** (1 / 3)
assert abs(C2 ** 3 - 2) < 1e-12


def branch(g, x0, x1, n=300):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(g(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


def oval(g, x0, x1, n=200):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    top = [(x, math.sqrt(max(g(x), 0))) for x in xs]
    return top + [(x, -y) for x, y in reversed(top)][1:]


ALT = ("Four panels in two rows. Top row: a curve in one piece that opens to the right, with its point on the x-axis "
       "marked, and beside it one circle with O at the top and the point of order 2 at the bottom. Bottom row: a "
       "curve in two pieces, a closed oval on the left through (-1, 0) and (0, 0) and a branch on the right through "
       "(1, 0); beside it two circles, the first with O and (1, 0), the second with (-1, 0) and (0, 0).")


@figure("t4-glaw-real", size=(FULL, 3.5), panels=4, cols=2, share=False, ratios=(1.3, 1), alt=ALT)
def real(a, b, c, d):
    g1 = lambda x: x ** 3 - 2  # noqa: E731
    g2 = lambda x: x ** 3 - x  # noqa: E731
    a.view(-1.5, 2.9, -2.0, 2.0)
    a.axes(-1.3, 2.5, -1.9, 1.9, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.15, zero="")
    a.curve(branch(g1, C2, 1.78))
    a.point((C2, 0), r"(\sqrt[3]{2}, 0)", pos="above left")
    a.caption = "One piece"
    b.view(-1.8, 1.8, -1.5, 1.5)
    b.circle((0, 0), 1.0, color="accent", width=1.2)
    b.point((0, 1), "O", pos="above")
    b.point((0, -1), r"(\sqrt[3]{2}, 0)", pos="below")
    b.caption = "One circle"
    c.view(-1.5, 2.9, -2.0, 2.0)
    c.axes(-1.3, 2.5, -1.9, 1.9, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.15, zero="")
    c.curve(branch(g2, 1.0, 1.7))
    c.curve(oval(g2, -1.0, 0.0))
    c.point((-1, 0), "(-1, 0)", pos="below left")
    c.point((0, 0), "(0, 0)", pos="above right")
    c.point((1, 0))
    c.label((1, 0), "(1, 0)", pos="below right", gap=6)
    c.caption = "Two pieces"
    d.view(-2.4, 2.4, -1.5, 1.5)
    d.circle((-1.15, 0), 0.8, color="accent", width=1.2)
    d.circle((1.15, 0), 0.8, color="accent", width=1.2)
    d.point((-1.15, 0.8), "O", pos="above")
    d.point((-1.15, -0.8), "(1, 0)", pos="below")
    d.point((1.15, 0.8), "(-1, 0)", pos="above")
    d.point((1.15, -0.8), "(0, 0)", pos="below")
    d.caption = "Two circles"
