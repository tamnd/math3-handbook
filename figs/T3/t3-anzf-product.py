"""T3, Chapter 2, fig:anzf-product. The function xi(1/2 + it) and its products over the first pairs of zeros.

The product over n pairs is (1/2) times the product of (g^2 - t^2)/(g^2 + 1/4) over the first n zeros 1/2 + ig, which
the helper module finds by changes of sign of Z(t). The program checks the values at t = 10 (0.13109, 0.07777, 0.05187 and
0.03797), and that all values at t = 0 are between 0.497 and 0.499."""

import numpy as np

from mhb.figlib import WIDE, figure

from _anzf import xi, zeros

G = zeros(1, 240)
assert len(G) >= 100 and abs(G[0] - 14.134725) < 1e-6 and abs(G[99] - 236.5242) < 1e-3
T = np.linspace(0, 16, 321)


def product(t, n):
    g = G[:n]
    return 0.5 * np.prod((g ** 2 - np.asarray(t)[..., None] ** 2) / (g ** 2 + 0.25), axis=-1)


XI = xi(0.5 + 1j * T).real
for n, want in ((5, 0.13109), (20, 0.07777), (100, 0.05187)):
    assert abs(product(10.0, n) - want) < 1e-5 and 0.497 < product(0.0, n) < 0.499
assert abs(xi([0.5 + 10j])[0].real - 0.03797) < 1e-5 and 0.497 < XI[0] < 0.499

ALT = ("Four curves for t from 0 to 16 that start at height 0.498 and fall to 0 at t = 14.13. Up to there the solid "
       "curve is the lowest one, and the products with 100, 20 and 5 pairs lie above it, in this order.")


@figure("t3-anzf-product", size=(WIDE + 0.2, 2.2), aspect="auto", alt=ALT)
def the_product(c):
    c.axes(0, 16.5, -0.06, 0.5, xlabel="t", ylabel="", xticks=[5, 10], yticks=[0.1, 0.2, 0.3, 0.4, 0.5], over=0.05,
           zero="0")
    for n, color, dash in ((5, "series3", "dotted"), (20, "series4", "dash dot"), (100, "series2", "dashed")):
        c.curve(list(zip(T, product(T, n))), color=color, dash=dash, width=1.1)
    c.curve(list(zip(T, XI)), color="series1", width=1.3)
    c.point((14.134725, 0), color="ink", r=1.6)
    c.label((14.1, 0.035), "14.13", pos="center", size="footnotesize")
    c.label((3.0, 0.27), r"\xi(\frac{1}{2} + it)", pos="center", size="small", color="series1")
    c.label((9.3, 0.21), "5", pos="center", size="footnotesize", color="series3")
