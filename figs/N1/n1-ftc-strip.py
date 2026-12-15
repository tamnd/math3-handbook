"""N1, Chapter 11, fig:ftc-strip. The thin strip of width h under the graph has an area close to f(x) h.

The function f(t) = 0.6 + 0.8 t - 0.15 t^2, with x = 1.4 and h = 0.7; the width is large so that the parts show.
The shaded strip from x to x + h has the area F(x + h) - F(x) = 21483/20000, about 1.0742. The dashed rectangle of
height f(x) = 1.426 has the area f(x) h = 0.9982. The program checks with fractions that the strip lies between the
rectangles of heights f(x) and f(x + h), since f increases on [x, x + h].
"""

from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure, style

X, H = 1.4, 0.7


def f(t):
    return 0.6 + 0.8 * t - 0.15 * t * t


def fr(t):
    return Fr(3, 5) + Fr(4, 5) * t - Fr(3, 20) * t * t


def prim(t):
    return Fr(3, 5) * t + Fr(2, 5) * t ** 2 - Fr(1, 20) * t ** 3


x, h = Fr(7, 5), Fr(7, 10)
STRIP = prim(x + h) - prim(x)
assert STRIP == Fr(21483, 20000) and fr(x) == Fr(713, 500)
assert fr(x) * h < STRIP < fr(x + h) * h


@figure("n1-ftc-strip", size=(WIDE, 2.0), aspect="auto", alt="A curve rising slowly. A thin strip under it from x to x plus h is shaded, and a dashed rectangle of height f(x) over the same base nearly fills it; a small sliver above the rectangle shows the difference.")
def strip(c):
    c.axes(0, 3.3, 0, 1.9, xlabel="t", ylabel="y", xticks=[X, X + H], xticklabels=[r"$x$", r"$x + h$"], yticks=[f(X)], yticklabels=[r"$f(x)$"])
    ts = [X + H * i / 60 for i in range(61)]
    c.region([(X, 0)] + [(t, f(t)) for t in ts] + [(X + H, 0)], k=0.7)
    c.polygon([(X, 0), (X + H, 0), (X + H, f(X)), (X, f(X))], color="ink", width=style.CTRL, dash="dashed")
    c.segment((0, f(X)), (X, f(X)), color="muted", width=style.CONSTR, dash="dotted")
    c.function(f, 0.05, 3.2)
    c.brace((X + H, -0.02), (X, -0.02), r"h")
    c.label((X + H / 2, 0.6), r"\approx f(x) h", pos="center", size="footnotesize")
    c.label((3.1, f(3.1)), r"y = f(t)", pos="above", size="footnotesize")
