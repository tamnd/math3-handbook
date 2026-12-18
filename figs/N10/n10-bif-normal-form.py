"""N10, Chapter 5, fig:bif-normal-form. Straightening the fold x' = mu - x^2 + x^3 (ex:bif-straighten-fold).

The equilibria lie on mu = x^2 - x^3 = y^2 with y = x sqrt(1 - x); the eigenvalue -2x + 3x^2 is negative for
0 < x < 2/3 (attracting) and positive for x < 0 (repelling). The program finds by bisection the x at which y takes
the values -0.6, -0.4, ..., 0.2, checks that y is increasing on the drawn range x < 2/3, and that the points of the
curve go to the parabola mu = y^2. It draws (a) the curve with the lines x = x_k and (b) the parabola with y = y_k.
"""

import math

from mhb.figlib import FULL, figure, style

X0, X1 = -0.52, 0.6
YS = (-0.6, -0.4, -0.2, 0.0, 0.2)


def y_of(x):
    return x * math.sqrt(1 - x)


def x_of(y):
    a, b = X0, 2 / 3
    for _ in range(80):
        m = (a + b) / 2
        if y_of(m) < y:
            a = m
        else:
            b = m
    return (a + b) / 2


XS = [x_of(y) for y in YS]
for x, y in zip(XS, YS):
    assert abs(y_of(x) - y) < 1e-12
assert y_of(2 / 3) < 0.4                                 # 0.4 is not a value of y: the maximum is 0.3849
for k in range(200):
    x = X0 + (X1 - X0) * k / 199
    assert (2 - 3 * x) / (2 * math.sqrt(1 - x)) > 0       # dy/dx > 0
    assert abs((x * x - x ** 3) - y_of(x) ** 2) < 1e-14   # the curve goes to the parabola
    lam = -2 * x + 3 * x * x
    assert (lam < 0) == (x > 0) or abs(x) < 1e-12

ALT = ("Two panels with mu across and the state up. (a) A curve of equilibria shaped like a parabola opening to "
       "the right but lopsided, solid above the axis and dashed below, crossed by five horizontal lines that are "
       "unevenly spaced. (b) The parabola mu = y squared, solid above and dashed below, with five evenly spaced "
       "horizontal lines.")


@figure("n10-bif-normal-form", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def normal_form(a, b):
    M = 0.42
    for c, lab, lines, lo, hi, curve in (
            (a, "x", XS, X0, X1, lambda t: t * t - t ** 3),
            (b, "y", YS, y_of(X0), y_of(X1), lambda t: t * t)):
        c.view(-0.03, M + 0.06, lo - 0.05, hi + 0.1)
        c.axes(0, M, lo, hi, xlabel=r"\mu", ylabel=lab, xticks=(0.2,), yticks=(), zero="", over=0.03)
        for v in lines:
            c.path([(0, v), (M, v)], color="muted", width=style.CONSTR)
        up = [(curve(t), t) for t in (hi * k / 200 for k in range(201))]
        dn = [(curve(t), t) for t in (lo * k / 200 for k in range(201))]
        c.path(up, color="accent", width=style.CURVE)
        c.path(dn, color="ink", width=style.VECTOR, dash="dashed")
        c.point((0, 0), r=1.6, hollow=True)
    a.caption = r"$x' = \mu - x^2 + x^3$"
    b.caption = r"$y' = k(y)(\mu - y^2)$"
