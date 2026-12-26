"""P6, Chapter 3, fig:itof-product. The change of xy over one step as three added areas.

A schematic: the rectangle with the sides x_k = 2 and y_k = 1.4 grows to the sides x_{k+1} = 2.8 and y_{k+1} = 2. The
program checks that the three added pieces make up the difference of the two areas.
"""

from mhb.figlib import figure

XK, YK, DX, DY = 2.0, 1.4, 0.8, 0.6
assert abs((XK + DX) * (YK + DY) - XK * YK - (XK * DY + YK * DX + DX * DY)) < 1e-12

ALT = ("A rectangle in the corner of two axes, with the width x sub k and the height y sub k, labelled x sub k y sub "
       "k. A strip on its right side, of width delta x, is labelled y sub k delta x. A strip on its top, of height "
       "delta y, is labelled x sub k delta y. A small rectangle sits in the upper right corner, labelled delta x "
       "delta y just outside it. The axes are marked x sub k, x sub k plus 1, y sub k and y sub k plus 1.")


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


@figure("p6-itof-product", size=(3.2, 2.4), alt=ALT)
def product(c):
    X1, Y1 = XK + DX, YK + DY
    c.region(box(0, 0, XK, YK), color="muted", k=0.15, edge="ink", width=0.6)
    c.region(box(XK, 0, X1, YK), color="series1", k=0.35, edge="ink", width=0.6)
    c.region(box(0, YK, XK, Y1), color="series2", k=0.35, edge="ink", width=0.6)
    c.region(box(XK, YK, X1, Y1), color="series3", k=0.6, edge="ink", width=0.6)
    c.arrow((0, 0), (X1 + 0.4, 0), color="muted", width=0.4)
    c.arrow((0, 0), (0, Y1 + 0.4), color="muted", width=0.4)
    c.label((XK / 2, YK / 2), r"x_k y_k")
    c.label((XK + DX / 2, YK / 2), r"y_k \Delta_k x", pos=90, size="footnotesize")
    c.label((XK / 2, YK + DY / 2), r"x_k \Delta_k y", size="footnotesize")
    c.label((X1, Y1), r"\Delta_k x \, \Delta_k y", pos="above right", size="footnotesize")
    c.label((XK, 0), r"x_k", pos="below")
    c.label((X1, 0), r"x_{k+1}", pos="below")
    c.label((0, YK), r"y_k", pos="left")
    c.label((0, Y1), r"y_{k+1}", pos="left")
