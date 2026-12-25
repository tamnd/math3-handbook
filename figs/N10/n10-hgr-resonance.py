"""N10, Chapter 2, fig:hgr-resonance. Conjugacies that are not smooth.

(a) h(x) = x|x| conjugates x/2 to x/4: h(x/2) = h(x)/4, and h'(0) = 0. (b) For the resonant map
f(x, y) = (2x, 4y + x^2), the C^1 conjugacy h(x, y) = (x, y + g(x)) with g(x) = -x^2 log|x| / (4 log 2) sends the
curve y = c - g(x) = c + x^2 log2|x| / 4 to the line y = c. The program checks the functional equation
g(2x) = 4 g(x) - x^2, and that f maps the curve of c onto the curve of 4c.
"""

import math

from n10tick import halo_ticks

from mhb.figlib import FULL, figure, style


def h1(x):
    return x * abs(x)


def g(x):
    return 0.0 if x == 0 else -x * x * math.log(abs(x)) / (4 * math.log(2))


XS = [i / 50 for i in range(-60, 61)]
assert all(abs(h1(x / 2) - h1(x) / 4) < 1e-15 for x in XS)
assert all(abs(g(2 * x) - (4 * g(x) - x * x)) < 1e-12 for x in XS)
for c in (-0.5, 0.1, 0.3):
    for x in XS:
        y = c - g(x)
        X, Y = 2 * x, 4 * y + x * x
        assert abs(Y - (4 * c - g(X))) < 1e-12

CS = [k / 4 for k in range(-4, 5)]

ALT = ("Two panels. Left: the graph of x times |x| through the origin, flat at 0, beside the dashed diagonal. Right: "
       "nine curves, the middle one in accent, each nearly a horizontal line with a shallow dip: they dip near x = "
       "plus and minus 0.6 come back to their level at 0 and at plus and minus 1, and rise by about a third towards "
       "both ends.")


@figure("n10-hgr-resonance", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def resonance(a, b):
    a.axes(-1.2, 1.2, -1.2, 1.2, xticks=[-1, 1], yticks=[-1, 1], zero="")
    a.function(lambda x: x, -1.2, 1.2, color="muted", width=style.CTRL, dash="dashed")
    a.function(h1, -1.09, 1.09, n=201, color="accent", width=style.CURVE)
    a.caption = r"$h(x) = x|x|$"
    b.axes(-1.5, 1.5, -1.2, 1.2, xticks=[-1, 1], yticks=[-1, 1], zero="")
    for c in CS:
        b.function(lambda x, c=c: c - g(x), -1.5, 1.5, n=301, color="accent" if c == 0 else "muted",
                   width=style.CURVE if c == 0 else style.VECTOR)
    halo_ticks(b)
    b.caption = r"$y = c + x^2 \log_2|x| / 4$"
