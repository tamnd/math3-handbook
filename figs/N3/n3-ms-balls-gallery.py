"""N3, Chapter 1, fig:ms-balls-gallery.

Open balls in three metrics. (a) The discrete metric on the plane: B(x, 1) is the point x alone, and B(x, 2) is the
whole plane. (b) The French railway metric on the plane with the hub P at the origin: the ball B(x, 2) about a point x
with |x| = 1 is a disc of radius 1 about P together with a segment of the line through P and x. (c) The 3-adic metric
on the integers: B(0, 1) is the set of the multiples of 3.

The method: (b) the railway distance is |x - y| when y lies on the line through P and x, and |x| + |y| otherwise; the
program checks on a grid of points that the drawn set is the ball. (c) The program checks |n|_3 < 1 exactly for the
multiples of 3 between -6 and 9.
"""

import math
from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure

X = np.array([0.8, 0.6])
R = 2.0
U = X / np.linalg.norm(X)
assert abs(np.linalg.norm(X) - 1) < 1e-12


def rail(x, y):
    if abs(x[0] * y[1] - x[1] * y[0]) < 1e-12:     # y on the line through the hub and x
        return float(np.linalg.norm(x - y))
    return float(np.linalg.norm(x) + np.linalg.norm(y))


def drawn(y):
    on_line = abs(X[0] * y[1] - X[1] * y[0]) < 1e-12
    return np.linalg.norm(y) < R - 1 or (on_line and abs((y - X) @ U) < R)


for a in np.linspace(-1.47, 3.03, 46):          # a grid that misses the boundary circle
    for b in np.linspace(-1.47, 3.03, 46):
        y = np.array([a, b])
        assert (rail(X, y) < R) == drawn(y)
for t in np.linspace(-3, 3, 61):                      # the points on the line itself
    y = t * U
    assert (rail(X, y) < R) == drawn(y)


def abs3(n):
    if n == 0:
        return Fraction(0)
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return Fraction(1, 3 ** k)


N = list(range(-6, 10))
assert [n for n in N if abs3(n) < 1] == [-6, -3, 0, 3, 6, 9]
ALT = ("Three panels. The first shows a lightly shaded rectangle, the whole plane, with one point x marked; the ball "
       "of radius 1 about x is the point x alone, and the ball of radius 2 is the whole plane. The second shows the "
       "hub P at the origin, a point x at distance 1 from it, a shaded disc of radius 1 about P and a thick segment "
       "along the line through P and x, from distance 1 behind P to distance 3 beyond it; together they form the "
       "ball of radius 2 about x. The third shows a number line from -6 to 9 with the multiples of 3 filled and the "
       "other integers hollow; the filled points form the 3-adic ball of radius 1 about 0.")


@figure("n3-ms-balls-gallery", size=(FULL, 1.9), panels=3, share=False, ratios=(1, 1.1, 1.5), alt=ALT)
def gallery(a, b, c):
    a.view(-1.6, 1.6, -1.4, 1.4)
    a.region([(-1.5, -1.3), (1.5, -1.3), (1.5, 1.3), (-1.5, 1.3)], k=0.9)
    a.point((0, 0), "x", pos="above", color="accent", r=2.2)
    a.label((0, -0.75), r"B(x, 2) = X", pos="center", size="footnotesize")
    a.label((0, 0.75), r"B(x, 1) = \{x\}", pos="center", size="footnotesize")
    a.caption = "discrete metric"

    b.view(-1.6, 2.8, -1.6, 2.2)
    circ = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)]
    b.region(circ)
    b.path(circ, color="accent", width=0.8, dash="dashed", closed=True)
    p0, p1 = X - R * U, X + R * U
    b.line((-1.5 * U[0], -1.5 * U[1]), (2.6 * U[0] * 1.3, 2.6 * U[1] * 1.3), color="muted", width=0.4)
    b.segment(p0, p1, color="accent", width=1.8)
    b.point(p0, color="accent", hollow=True)
    b.point(p1, color="accent", hollow=True)
    b.point((0, 0), "P", pos="below right")
    b.point(X, "x", pos="below right")
    b.caption = "French railway metric"

    c.view(-6.8, 9.8, -1.2, 1.6)
    c.number_line(-6, 9, step=1, labels=False)
    for n in N:
        c.point((n, 0), color="accent" if abs3(n) < 1 else "muted", hollow=abs3(n) >= 1, r=2.0)
        if n % 3 == 0:
            c.label((n, 0), str(n), pos="below", size="footnotesize", gap=3.5)
    c.label((1.5, 1.2), r"B(0, 1) = 3\mathbb{Z}", pos="center", size="footnotesize")
    c.caption = "3-adic metric on $\\mathbb{Z}$"
