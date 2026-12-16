"""S24, Chapter 12, fig:rfc-strip (03-rfc-slope-area.md).

Why the slope of the area function is the height. A(x) is the area under the rising curve y = f(x) from 0 to x
(light). Moving x to x + h adds a thin strip (darker) of width h. The strip lies between the rectangle of height f(x)
and the rectangle of height f(x + h), so A(x + h) - A(x) is between h f(x) and h f(x + h). Here f(x) = 2^x, x = 0.9
and h = 0.25.
"""
from mhb.figlib import WIDE, figure

f = lambda x: 2 ** x
X, H = 0.9, 0.25
assert f(X) < f(X + H)

ALT = ("The rising curve y = 2 to the x for x from 0 to 1.5. The region under it from 0 to x = 0.9 is shaded "
       "lightly and labelled A of x. Next to it, a thin strip from 0.9 to 1.15 under the curve is shaded darker. A "
       "dashed horizontal segment at the height f of x and another at the height f of x plus h mark the low and the "
       "high rectangle around the strip.")


@figure("s24-rfc-strip", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def strip(c):
    c.axes(0, 1.55, 0, 3.0, xticks=[X, X + H], yticks=(), over=0.1, xticklabels=["x", "x + h"], zero="")
    pts = [(t / 100 * X, f(t / 100 * X)) for t in range(101)]
    c.region([(0, 0)] + pts + [(X, 0)], k=0.85)
    top = [(X + t / 50 * H, f(X + t / 50 * H)) for t in range(51)]
    c.region([(X, 0)] + top + [(X + H, 0)], k=0.55)
    c.function(f, 0, 1.55, color="ink")
    c.segment((X, f(X)), (X + H, f(X)), color="ink", dash="dashed", width=0.6)
    c.segment((X, f(X + H)), (X + H, f(X + H)), color="ink", dash="dashed", width=0.6)
    c.segment((X, 0), (X, f(X + H)), color="ink", width=0.5)
    c.label((0.45, 0.6), "A(x)")
    c.label((X + H, f(X)), "f(x)", pos="right", size="footnotesize")
    c.label((X, f(X + H)), "f(x + h)", pos="left", size="footnotesize")
