"""D4, Chapter 12, fig:kkc-sunflower-bounds. The sunflower bounds for r = 3 petals, as the w-th root of the number of
sets of size w, against w, on logarithmic axes.

The method: for r = 3 the program plots the w-th roots of the Erdos-Rado bound w! (r-1)^w, of the lower example
(r-1)^w, of the form (C r^3 ln w ln ln w)^w of Alweiss, Lovett, Wu and Zhang and of the form (C r ln w)^w of Bell,
Chueluecha and Warnke, both with C = 1, for w from 3 to 10^4 on a grid of step 0.01 in log10 w. The w-th root of w!
is computed with math.lgamma. The constants of the last two are not known explicitly, so the two curves show only
the growth in w. The program finds the least w at which the curve of Alweiss, Lovett, Wu and Zhang with C = 1 lies
below the Erdos-Rado curve for w >= 4, and checks the values of the caption.
"""

import math

from mhb.figlib import WIDE, figure

R = 3


def er(w):
    return math.exp(math.lgamma(w + 1) / w) * (R - 1)


def alwz(w):
    return R ** 3 * math.log(w) * math.log(math.log(w))


def bcw(w):
    return R * math.log(w)


CROSS = next(w for w in range(4, 10 ** 5) if alwz(w) < er(w))
assert CROSS == 387, CROSS
assert alwz(3) < er(3) and all(alwz(w) >= er(w) for w in range(4, CROSS))
assert f"{er(10):.2f}" == "9.06" and f"{alwz(10):.1f}" == "51.9"
assert all(bcw(w) < er(w) for w in range(3, 10 ** 4 + 1))
XS = [math.log10(3) + k * 0.01 for k in range(int((4 - math.log10(3)) / 0.01) + 1)]


def ws(f):
    return [(x, math.log10(f(10 ** x))) for x in XS]


ALT = ("Logarithmic axes: w from 3 to 10000, and the w-th root of the number of sets from 1 to 10000. A flat line at "
       "2 is the lower example. The Erdos-Rado curve rises steeply, like w. A dashed curve, the form of Alweiss, "
       "Lovett, Wu and Zhang with C = 1, lies above it from w = 4 and crosses below it at w = 387. A dotted curve, the form of Bell, "
       "Chueluecha and Warnke with C = 1, stays low and rises slowly.")


@figure("d4-kkc-sunflower-bounds", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def bounds(c):
    c.axes(math.log10(3), 4.1, 0, 4, xlabel="w", ylabel="", xticks=[math.log10(3), 1, 2, 3, 4],
           yticks=[0, 1, 2, 3, 4], xticklabels=["3", "10", "10^2", "10^3", "10^4"],
           yticklabels=["1", "10", "10^2", "10^3", "10^4"], origin=(math.log10(3), 0), zero="", over=0.15)
    c.curve(ws(er), color="series1")
    c.curve(ws(alwz), color="series2", dash="dashed")
    c.curve(ws(bcw), color="series3", dash="dotted")
    c.curve([(x, math.log10(R - 1)) for x in XS], color="series4")
    c.label((3.2, math.log10(er(10 ** 3.2))), r"(w!)^{1/w} (r - 1)", pos="above left", size="footnotesize",
            color="series1")
    c.label((1.6, math.log10(alwz(10 ** 1.6))), r"r^3 \ln w \ln \ln w", pos="above left", size="footnotesize", color="series2")
    c.label((3.3, math.log10(bcw(10 ** 3.3))), r"r \ln w", pos="above", size="footnotesize", color="series3")
    c.label((3.3, math.log10(R - 1)), r"r - 1", pos="below", size="footnotesize", color="series4")
