"""C8, Chapter 8, fig:cano-darboux-planar. Canonical coordinates for (1 + x^2 + y^2) dx dy.

X = x and Y = (1 + x^2) y + y^3/3. The program asserts dY/dy = f, and that the shaded cell 0.5 <= X <= 1,
0.5 <= Y <= 1 has the sigma-area 1/4.
"""

import numpy as np

from mhb.figlib import figure, style


def big(x, y):
    return (1 + x * x) * y + y**3 / 3


def small(x, c):
    """The y with Y(x, y) = c, by Newton's method for an increasing function."""
    y = c / (1 + x * x)
    for _ in range(50):
        y -= (big(x, y) - c) / (1 + x * x + y * y)
    assert abs(big(x, y) - c) < 1e-12
    return y


for x, y in ((0.3, 0.7), (-1.1, 0.4)):
    assert abs((big(x, y + 1e-5) - big(x, y - 1e-5)) / 2e-5 - (1 + x * x + y * y)) < 1e-8
gx, gw = np.polynomial.legendre.leggauss(12)
area = 0.0
for s, w in zip(gx, gw):
    x = 0.75 + 0.25 * s
    y0, y1 = small(x, 0.5), small(x, 1.0)
    ys = (y0 + y1) / 2 + (y1 - y0) / 2 * gx
    area += 0.25 * w * (y1 - y0) / 2 * np.sum(gw * (1 + x * x + ys**2))
assert abs(area - 0.25) < 1e-12
XS, YS = np.arange(-1.5, 1.6, 0.5), np.arange(-2, 2.1, 0.5)

ALT = ("Left: vertical lines at equal distances and curves across them. The curves are far apart near the vertical axis "
       "and close together at the sides. Right: the same grid as equal squares. One cell is shaded in each picture.")


@figure("c8-cano-darboux-planar", size=(5.0, 2.6), panels=2, share=True, alt=ALT)
def darboux(a, b):
    side = np.linspace(0.5, 1, 15)
    a.region([(x, small(x, 0.5)) for x in side] + [(x, small(x, 1.0)) for x in side[::-1]], color="accent", k=0.55)
    b.region([(0.5, 0.5), (1, 0.5), (1, 1), (0.5, 1)], color="accent", k=0.55)
    for c, f, names in ((a, small, "xy"), (b, lambda x, v: v, "XY")):
        c.view(-1.75, 2.1, -2.3, 2.75)
        c.axes(-1.5, 1.5, -2, 2, xlabel=names[0], ylabel=names[1], xticks=(), yticks=(), over=0.35, zero="")
        for x in XS:
            c.segment((x, f(x, -2)), (x, f(x, 2)), color="ink", width=style.CTRL)
        for v in YS:
            c.path([(x, f(x, v)) for x in np.linspace(-1.5, 1.5, 61)], color="ink", width=style.CTRL)
