"""N23, Chapter 1, fig:gmfn-erfc. The complementary error function and its two elementary bounds.

The bounds are x e^{-x^2} / (sqrt(pi) (x^2 + 1/2)) from below and e^{-x^2} / (x sqrt(pi)) from above, for x > 0. Left: log10
of the three functions on 0.3 <= x <= 4. Right: the quotients of the bounds by erfc. The program checks the two
inequalities on a grid, that both quotients move toward 1, and that they differ from 1 by less than 0.04 at x = 4.
"""

import math

from mhb.figlib import FULL, figure

RP = math.sqrt(math.pi)


def lower(x):
    return x * math.exp(-x * x) / (RP * (x * x + 0.5))


def upper(x):
    return math.exp(-x * x) / (x * RP)


def qlow(x):
    return lower(x) / math.erfc(x)


def qup(x):
    return upper(x) / math.erfc(x)


XS = [0.3 + 0.01 * _i for _i in range(371)]
assert all(lower(_x) < math.erfc(_x) < upper(_x) for _x in XS)
assert all(qlow(_a) < qlow(_b) and qup(_a) > qup(_b) for _a, _b in zip(XS, XS[1:]))
assert 0.96 < qlow(4) < 1 < qup(4) < 1.04

ALT = ("Two panels. Left: the logarithm to the base 10 of erfc and of two bounds, for x between 0.3 and 4. All three "
       "curves fall to about -8; the curve of the lower bound starts near -0.6 and first rises slightly. The dashed "
       "curves are above and below the solid one, and from x = 2 on the three are close together. Right: the "
       "quotients of the two bounds by erfc. One curve falls to 1 from above, and one rises to 1 from below.")


@figure("n23-gmfn-erfc", size=(FULL * 0.92, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def erfc(left, right):
    left.axes(0, 4.1, -8.2, 0.8, ylabel=r"\log_{10}", xticks=[1, 2, 3, 4], yticks=[-8, -6, -4, -2, 0], over=0.25,
              zero="", origin=(0, -8.2))
    for f, col in ((lower, "series3"), (upper, "series2")):
        left.function(lambda x, f=f: math.log10(f(x)), 0.3, 4, n=200, color=col, width=0.9, dash="dashed")
    left.function(lambda x: math.log10(math.erfc(x)), 0.3, 4, n=200, color="series1", width=1.2)
    left.label((2.6, math.log10(math.erfc(2.6))), r"\operatorname{erfc}(x)", pos="above right", size="scriptsize",
               color="series1", gap=4)
    left.caption = r"$\operatorname{erfc}$ and its bounds"
    right.axes(0, 4.1, 0, 2.6, ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2], over=0.25)
    right.segment((0, 1), (4.1, 1), color="muted", width=0.6)
    right.function(qup, 0.3, 4, n=200, color="series2", width=1.1, dash="dashed")
    right.function(qlow, 0.3, 4, n=200, color="series3", width=1.1, dash="dashed")
    right.label((0.9, qup(0.9)), r"\text{upper bound}", pos="above right", size="scriptsize", color="series2", gap=3)
    right.label((1.0, qlow(1.0)), r"\text{lower bound}", pos="below right", size="scriptsize", color="series3", gap=3)
    right.caption = r"the bounds divided by $\operatorname{erfc}$"
