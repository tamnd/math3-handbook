"""F11, Chapter 4, fig:uafe-choice. The two sides of the type-theoretic choice map.

The base A is a line with five points x. Over each point stands a column B(x). An element of the product of the
sums marks one point y in each column, with a small tick for its witness of R(x, y). Read along the marked points,
the same data give a function f through the columns. The program checks that each marked point lies in its column
and that the curve of f meets each column exactly at the marked point.
"""

import numpy as np

from mhb.figlib import figure

W, H = 4.4, 2.5
XS = [0.6, 1.3, 2.0, 2.7, 3.4]
Y0, Y1, BASE = 0.85, 2.15, 0.45
YS = [1.25, 1.75, 1.45, 1.9, 1.35]
MARKS = np.array(list(zip(XS, YS)))
assert len(MARKS) == len(XS) and all(Y0 < y < Y1 for y in YS)


def f_curve(n=200):
    """A smooth curve through the marked points: the piecewise cubic Hermite curve with flat tangents."""
    pts = []
    for (x0, y0), (x1, y1) in zip(MARKS[:-1], MARKS[1:]):
        t = np.linspace(0, 1, n // (len(XS) - 1), endpoint=False)
        h = 3 * t ** 2 - 2 * t ** 3
        pts.extend(zip(x0 + (x1 - x0) * t, y0 + (y1 - y0) * h))
    pts.append(tuple(MARKS[-1]))
    return np.array(pts)


CURVE = f_curve()
for x, y in MARKS:
    k = np.argmin(abs(CURVE[:, 0] - x))
    assert abs(CURVE[k, 0] - x) < 1e-9 and abs(CURVE[k, 1] - y) < 1e-9
ALT = ("A horizontal line labelled A with five points on it. Over each point stands a vertical column; one "
       "column is labelled B of x, over the point x. Each column has one marked point. In the column B of x it "
       "is labelled y, and a short tick beside it is labelled R of x, y. A smooth curve labelled f runs through "
       "the five marked points.")


@figure("f11-uafe-choice", size=(W, H), alt=ALT)
def choice(c):
    c.view(0, W, 0, H)
    c.segment((0.3, BASE), (3.75, BASE), color="ink", width=0.8)
    c.label((3.75, BASE), "A", pos="right", size="footnotesize")
    for x in XS:
        c.segment((x, Y0), (x, Y1), color="light", width=3.0)
        c.point((x, BASE), r=1.4)
    c.label((XS[3], Y1), "B(x)", pos="above", size="scriptsize")
    c.label((XS[3], BASE), "x", pos="below", size="scriptsize")
    c.curve(CURVE, color="series2", width=0.8)
    c.label(CURVE[len(CURVE) * 5 // 8], "f", pos="above left", color="series2", size="scriptsize")
    for p in MARKS:
        c.point(p, color="series1", r=1.8)
    x, y = MARKS[3]
    c.segment((x + 0.08, y - 0.06), (x + 0.2, y - 0.06), color="series1", width=1.2)
    c.label((x + 0.2, y - 0.06), "R(x, y)", pos="right", color="series1", size="scriptsize")
    c.label(MARKS[3], "y", pos="above left", color="series1", size="scriptsize")
