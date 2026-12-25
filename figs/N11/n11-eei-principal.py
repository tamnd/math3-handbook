"""N11, Chapter 8, fig:eei-principal. The positive eigenfunctions e^(bx/2) sin(pi x) of -u'' + b u' on (0, 1)."""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def shape(b):
    """The largest value is 1. It is at the point with tan(pi x) = -2 pi / b."""
    top = 0.5 if b == 0 else 1 - math.atan(2 * PI / b) / PI
    m = math.exp(b * top / 2) * math.sin(PI * top)
    return top, lambda x: math.exp(b * x / 2) * math.sin(PI * x) / m


for BB, W in ((0, 9.870), (4, 13.870), (12, 45.870)):
    T, F = shape(BB)
    assert all(F(i / 500) <= 1 + 1e-12 for i in range(501)) and abs(PI ** 2 + BB ** 2 / 4 - W) < 1e-3
    HH, X = 1e-4, 0.37
    LHS = -(F(X + HH) - 2 * F(X) + F(X - HH)) / HH ** 2 + BB * (F(X + HH) - F(X - HH)) / (2 * HH)
    assert abs(LHS / F(X) - W) < 1e-2

ALT = ("Three arches over (0, 1) of the height 1. The one for b = 0 is symmetric. For b = 4 the top is to the right of "
       "the middle, and for b = 12 it is near the right end and the arch is narrow.")


@figure("n11-eei-principal", size=(FULL * 0.8, 2.1), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=[r"\frac12", "1"], yticks=[1], over=0.08)
    xs = [i / 200 for i in range(201)]
    for b, color, dash, at, pos in ((0, "ink", "dashed", 0.22, "above left"), (4, "ink", "solid", 0.36, "above left"),
                                    (12, "accent", "solid", 0.66, "below right")):
        f = shape(b)[1]
        c.path([(x, f(x)) for x in xs], color=color, width=1.2, dash=dash)
        c.label((at, f(at)), f"b = {b}", pos=pos, size="footnotesize")
