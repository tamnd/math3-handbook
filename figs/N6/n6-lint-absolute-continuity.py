"""N6, Chapter 5, fig:lint-absolute-continuity. Small sets carry small integrals.

f(x) = x^(-1/2) near 0, drawn on (0, 0.2] and cut off at the height 8. The area over (0, delta) is 2 sqrt(delta):
0.4 for delta = 0.04 and 0.2 for delta = 0.01. The darker region is (0, 0.01). The program checks the two areas by
midpoint sums on a fine grid.
"""

import math

from mhb.figlib import FULL, figure

YMAX = 8.0


def f(x):
    return x ** -0.5


def area(d, m=200000):
    return sum(f(d * (i + 0.5) / m) for i in range(m)) * d / m


assert abs(area(0.04) - 0.4) < 2e-3 and abs(area(0.01) - 0.2) < 1e-3


def under(d):
    x0 = min(1 / YMAX ** 2, d)
    pts = [(0, 0), (0, YMAX), (x0, YMAX)]
    return pts + [(x0 + (d - x0) * i / 80, min(f(x0 + (d - x0) * i / 80), YMAX)) for i in range(81)] + [(d, 0)]


ALT = ("A curve that falls steeply from the top of the picture near x = 0 and flattens out towards x = 0.2. The area "
       "under it from 0 to 0.04 is shaded, and the area from 0 to 0.01 is shaded darker. The curve is cut off at "
       "height 8.")


@figure("n6-lint-absolute-continuity", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def absolute(p):
    p.axes(0, 0.21, 0, 9.0, xlabel="x", ylabel="", xticks=[0.01, 0.04, 0.1, 0.2],
           xticklabels=["0.01", "0.04", "0.1", "0.2"], yticks=[2, 4, 6, 8], over=0.01)
    p.region(under(0.04), color="accent", k=0.8)
    p.region(under(0.01), color="accent", k=0.5)
    p.function(f, 1 / YMAX ** 2, 0.2, n=300, color="ink", width=1.2)
    p.label((0.12, f(0.12)), "x^{-1/2}", pos="above right", size="footnotesize")
