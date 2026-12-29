"""F11, Chapter 2, fig:pths-naturality. The naturality square of a homotopy H : f ~ g over a path p : x = y.

The path p in A is drawn below. The top side is ap_f(p) from f(x) to f(y), the bottom side is ap_g(p) from g(x) to
g(y), and the vertical sides are H(x) : f(x) = g(x) and H(y) : f(y) = g(y). The program checks the ends of each
side, and that the two ways around, H(x) then ap_g(p) and ap_f(p) then H(y), both run from f(x) to g(y), as the two
sides of the path of naturality.
"""

import numpy as np

from f11pths import bezier, mid_arrow, trans
from mhb.figlib import figure

W, H = 3.25, 2.45
FX, FY, GX, GY = (0.55, 2.0), (2.7, 2.0), (0.55, 0.95), (2.7, 0.95)
X, Y = (0.55, 0.2), (2.7, 0.2)
apf = bezier(FX, (1.6, 2.2), FY)
apg = bezier(GX, (1.6, 1.12), GY)
hx = bezier(FX, (0.4, 1.475), GX)
hy = bezier(FY, (2.85, 1.475), GY)
p = bezier(X, (1.6, 0.4), Y)
assert np.allclose(trans(hx, apg)[0], FX) and np.allclose(trans(hx, apg)[-1], GY)
assert np.allclose(trans(apf, hy)[0], FX) and np.allclose(trans(apf, hy)[-1], GY)
assert np.allclose(apf[:, 0], apg[:, 0]) and np.allclose(apf[:, 0], p[:, 0])    # f and g move over p
ALT = ("A square with corners f of x at the upper left, f of y at the upper right, g of x at the lower left and g of "
       "y at the lower right. The top side is ap f of p, the bottom side ap g of p, the left side H of x and the "
       "right side H of y; the inside is shaded. Below the square, a path p from x to y.")


@figure("f11-pths-naturality", size=(W, H), alt=ALT)
def naturality(c):
    c.view(0, W, 0, H)
    c.region(np.vstack([hx, apg[1:], hy[::-1][1:], apf[::-1][1:]]), color="series1", k=0.85)
    sides = ((apf, r"\mathrm{ap}_f(p)", "above", "series1"), (apg, r"\mathrm{ap}_g(p)", "below", "series1"),
             (hx, "H(x)", "left", "series2"), (hy, "H(y)", "right", "series2"))
    for cur, t, pos, col in sides:
        c.curve(cur, color=col, width=0.9)
        mid_arrow(c, cur, color=col)
        c.label(cur[len(cur) // 2], t, pos=pos, color=col, size="footnotesize")
    c.points([FX, FY, GX, GY], ["f(x)", "f(y)", "g(x)", "g(y)"],
             pos=["above left", "above right", "below left", "below right"])
    c.curve(p, color="ink", width=0.8)
    mid_arrow(c, p)
    c.label(p[len(p) // 2], "p", pos="above", size="footnotesize")
    c.points([X, Y], ["x", "y"], pos=["left", "right"])
