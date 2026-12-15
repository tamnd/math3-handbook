"""N1, Chapter 11, fig:ftc-area-function. The area under the graph from a to x, as a function of x.

The function f(t) = 0.7 + 0.9 t - 0.2 t^2 on [a, 4] with a = 0.5. Panel (a) shades the region from a to x = 2.2, and
the light strip from x to x + h with h = 0.6 is the area that F gains when x moves to x + h. Panel (b) draws the
integral function F(x) = (the integral of f from a to x), with F(a) = 0, and marks the points at x and at x + h. The
program computes F with fractions and checks the two values, F(x) = 76619/30000, about 2.554, and the gain
2541/2500 = 1.0164.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style

A, X, H = 0.5, 2.2, 0.6


def f(t):
    return 0.7 + 0.9 * t - 0.2 * t * t


def prim(t):
    return Fr(7, 10) * t + Fr(9, 20) * t ** 2 - Fr(1, 15) * t ** 3


def F(x):
    return float(prim(Fr(x).limit_denominator(1000)) - prim(Fr(1, 2)))


FX = prim(Fr(11, 5)) - prim(Fr(1, 2))
FXH = prim(Fr(14, 5)) - prim(Fr(1, 2))
assert FX == Fr(76619, 30000) and FXH - FX == Fr(2541, 2500)


@figure("n1-area-function", size=(FULL, 2.0), panels=2, aspect="auto", alt="Left: the region under a curve from a to x is shaded, and a light strip from x to x plus h is added. Right: the graph of the area function F, which starts at 0 at a and rises, with two marked points at x and x plus h.")
def area_function(p, q):
    p.axes(0, 4.2, 0, 2.0, xlabel="t", ylabel="y", xticks=[A, X, X + H], xticklabels=[r"$a$", r"$x$", r"$x + h$"], yticks=[1])
    xs = [A + (X - A) * i / 100 for i in range(101)]
    p.region([(A, 0)] + [(t, f(t)) for t in xs] + [(X, 0)], k=0.7)
    ys = [X + H * i / 40 for i in range(41)]
    p.region([(X, 0)] + [(t, f(t)) for t in ys] + [(X + H, 0)], color="grey", k=0.75)
    p.function(f, 0.1, 4.0)
    p.label((1.35, 0.6), r"F(x)", pos="center", size="footnotesize")
    p.caption = r"the area from $a$ to $x$"
    q.axes(0, 4.2, 0, 5.6, xlabel="x", ylabel="y", xticks=[A, X, X + H], xticklabels=[r"$a$", r"$x$", r"$x + h$"], yticks=[2, 4])
    q.function(F, A, 4.0)
    q.point((A, 0), r=1.6)
    for x in (X, X + H):
        q.segment((x, 0), (x, F(x)), color="muted", width=style.CONSTR, dash="dotted")
        q.point((x, F(x)), r=1.6)
    q.label((X + H, F(X + H)), r"y = F(x)", pos="above left", size="footnotesize")
    q.caption = r"the integral function $F$"
