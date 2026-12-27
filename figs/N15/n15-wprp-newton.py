"""N15, Chapter 7, fig:wprp-newton. The Newton polygons of two polynomials in w over the power series in z.

The program computes the lower hull of the points (i, ord b_i), and it checks the orders of the zeros from the numbers of
the zeros at two small values of z.
"""

import numpy as np

from mhb.figlib import FULL, figure


def polygon(points):
    """The corners of the lower hull of the points, from the left to the right."""
    hull = []
    for p in sorted(points):
        while len(hull) > 1 and (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-1][0]) >= \
                (p[1] - hull[-1][1]) * (hull[-1][0] - hull[-2][0]):
            hull.pop()
        hull.append(p)
    return hull


def orders(coefficients):
    z = np.array([1e-7, 1e-8])
    w = [np.sort(abs(np.roots(coefficients(x)))) for x in z]
    return np.log(w[0] / w[1]) / np.log(z[0] / z[1])


ONE, TWO = [(0, 2), (1, 1), (3, 0)], [(0, 6), (1, 5), (2, 3), (4, 0)]
assert polygon(ONE) == ONE and polygon(TWO) == [(0, 6), (4, 0)]
assert np.allclose(orders(lambda z: [1, 0, -3 * z, z * z]), [1, 0.5, 0.5], atol=0.01)
assert np.allclose(orders(lambda z: [1, 0, -2 * z**3, -4 * z**5, z**6 - z**7]), 1.5, atol=0.02)
assert 5 > 6 - 1.5   # the point (1, 5) is above the edge
ALT = ("Two panels with the number i on the horizontal axis and the order of the coefficient of w to the power i on the "
       "vertical axis. On the left, the points (0, 2), (1, 1) and (3, 0) with two edges between them, of slope minus 1 "
       "and minus one half. On the right, the points (0, 6), (2, 3) and (4, 0) on one edge of slope minus three halves, "
       "and the point (1, 5) as a ring above the edge.")


@figure("n15-wprp-newton", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    a.axes(0, 3, 0, 2, xlabel="i", ylabel=r"\operatorname{ord} b_i", xticks=[1, 2, 3], yticks=[1, 2], over=0.4)
    b.axes(0, 4, 0, 6, xlabel="i", ylabel=r"\operatorname{ord} b_i", xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4, 5, 6],
           over=0.6)
    for c, points in ((a, ONE), (b, TWO)):
        hull = polygon(points)
        c.curve(hull, color="accent", width=1.2)
        for p in points:
            on = p in hull or p == (2, 3)
            c.point(p, color="ink", r=2.2, hollow=not on)
    a.label((0.5, 1.5), "-1", pos="above right", size="footnotesize", gap=3)
    a.label((2, 0.5), r"-\tfrac12", pos="above right", size="footnotesize", gap=3)
    b.label((3, 1.5), r"-\tfrac32", pos="above right", size="footnotesize", gap=3)
    b.label((1, 5), "(1, 5)", pos="above right", size="footnotesize", gap=4)
    a.caption = "$w^3 - 3zw + z^2$"
    b.caption = "$w^4 - 2z^3w^2 - 4z^5w + z^6 - z^7$"
