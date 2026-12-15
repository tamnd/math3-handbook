"""N2, Chapter 10, fig:mult-fubini-slices.

(a) The solid under the graph of f(x, y) = 1.2 + 0.4x - 0.6y^2 over the rectangle [0, 2] x [0, 1], with the slice at
x = 1.2. The slice is the region under the curve y -> f(1.2, y), and its area is A(1.2) = 1.48. (b) The area
A(x) = integral of f(x, y) over y in [0, 1] = 1 + 0.4x. The volume of the solid is the integral of A over [0, 2],
which is 2.8.

The method: the program computes A(x) with Simpson's rule in y at several x and compares it with 1 + 0.4x, and
checks the volume 2.8 with the midpoint rule in two variables.
"""

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return 1.2 + 0.4 * x - 0.6 * y * y


def simpson(g, a, b, n=200):
    t = np.linspace(a, b, n + 1)
    w = np.ones(n + 1)
    w[1:-1:2], w[2:-1:2] = 4, 2
    return (b - a) / n / 3 * (w * g(t)).sum()


def area(x):
    return 1 + 0.4 * x


for x in np.linspace(0, 2, 9):
    assert abs(simpson(lambda y: f(x, y), 0, 1) - area(x)) < 1e-12
m = (np.arange(400) + 0.5) / 400
X, Y = np.meshgrid(2 * m, m)
assert abs(f(X, Y).mean() * 2 - 2.8) < 1e-5
X0 = 1.2
VIEW = (-60, 22)
ALT = ("Left: a solid over a rectangle in the xy-plane, with a curved top that falls as y grows. A shaded vertical "
       "slice at x = 1.2 cuts it; the slice is the region under a curve, with area A(1.2). Right: the graph of the "
       "area A(x) = 1 + 0.4x for x from 0 to 2, a straight line, with the point at x = 1.2 marked. The volume is "
       "the area under this line.")


@figure("n2-fubini-slices", size=(5.0, 2.3), panels=2, share=False, ratios=(1.3, 1), view=VIEW, alt=ALT)
def slices(a, b):
    a.axes3(length=(2.5, 1.5, 2.2))
    ys = np.linspace(0, 1, 21)
    for x in (0.0, 2.0):
        for k in range(20):
            a.segment3((x, ys[k], f(x, ys[k])), (x, ys[k + 1], f(x, ys[k + 1])), color="ink", width=0.6)
        a.segment3((x, 0, 0), (x, 0, f(x, 0)), color="muted", width=0.4)
        a.segment3((x, 1, 0), (x, 1, f(x, 1)), color="muted", width=0.4)
    for y in (0.0, 1.0):
        a.segment3((0, y, f(0, y)), (2, y, f(2, y)), color="ink", width=0.6)
    a.segment3((2, 0, 0), (2, 1, 0), color="muted", width=0.4)
    a.segment3((0, 1, 0), (2, 1, 0), color="muted", width=0.4)
    sl = [(X0, 0.0, 0.0), (X0, 1.0, 0.0)] + [(X0, y, f(X0, y)) for y in ys[::-1]]
    a.polygon3(sl, k=0.55, opacity=0.85, edge="accent", width=0.7)
    a.label((X0, 0.5, 0.55), "A(x)", pos="center", size="small", color="accent")
    a.label((X0, 0.0, 0.0), "x", pos="below", size="small")
    a.caption = "a slice at fixed $x$"
    b.axes(0, 2.2, 0, 2.0, xlabel="x", ylabel="A", xticks=[1, 2], yticks=[1])
    b.function(area, 0, 2, color="accent", width=1.0)
    b.region([(0, 0), (2, 0), (2, area(2)), (0, area(0))], color="accent", k=0.85)
    b.segment((X0, 0), (X0, area(X0)), color="muted", dash="dashed", width=0.5)
    b.point((X0, area(X0)), color="accent")
    b.caption = "the areas $A(x)$"
