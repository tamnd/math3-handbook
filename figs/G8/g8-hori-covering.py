"""G8, Chapter 6, fig:hori-covering.

The covering of the torus R^2/Z^2 by the plane. (b) The ball B of radius 0.33 around q = (1/2, 1/2) in the square, and
the ray from F(x) = (0.68, 0.64) to q. (a) The four sheets over B in [0, 2]^2, and the lift of the ray from the point
x = (1.68, 0.64), which ends in the centre (3/2, 1/2) of the sheet that contains x.

The program checks that F(x) is in B and that the other three centres are farther than 0.33 from x.
"""

import math

from mhb.figlib import FULL, figure

E, Q, FX, X, AL = 0.33, (0.5, 0.5), (0.68, 0.64), (1.68, 0.64), (1.5, 0.5)
assert math.dist(FX, Q) < E and abs(math.dist(FX, Q) - math.dist(X, AL)) < 1e-12
assert all(math.dist(X, (i + 0.5, j + 0.5)) > E for i in (0, 1) for j in (0, 1) if (i, j) != (1, 0))
ALT = ("On the left four squares with a disc around the centre of each. In one disc an arrow leads from a point x to the "
       "centre alpha. On the right one square with one disc and the same arrow from the image of x to the centre q.")


def disc(ax, c):
    ax.region([(c[0] + E * math.cos(2 * math.pi * k / 90), c[1] + E * math.sin(2 * math.pi * k / 90)) for k in range(90)],
              color="series1", k=0.8, edge="series1", width=0.8)


@figure("g8-hori-covering", size=(FULL, 2.5), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def picture(a, b):
    for k in (0, 1, 2):
        a.path([(k, -0.12), (k, 2.12)], color="muted", width=0.6)
        a.path([(-0.12, k), (2.12, k)], color="muted", width=0.6)
    for i in (0, 1):
        for j in (0, 1):
            disc(a, (i + 0.5, j + 0.5))
            a.point((i + 0.5, j + 0.5), r=1.5)
    a.arrow(X, AL, color="series2", width=1.2)
    a.point(X, "x", pos="above left")
    a.label(AL, r"\alpha", pos="left")
    a.label((1.5, 0.5 - E), r"U_\alpha", pos="below", color="series1", size="footnotesize")
    b.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="muted", width=0.8)
    disc(b, Q)
    b.arrow(FX, Q, color="series2", width=1.2)
    b.point(Q, "q", pos="left")
    b.point(FX, "F(x)", pos="above")
    b.label((0.59, 0.57), r"\sigma", pos="below right", color="series2")
    b.label((0.5, 0.5 - E), "B", pos="below", color="series1")
