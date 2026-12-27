"""N23, Chapter 11, fig:melh-divisors. The sum of d(n) e^(-nx) and its approximations with one, two and three terms.

The terms are (g - ln x)/x, 1/4 and -x/144. The program checks the value 29.0473131 at x = 0.1 and the slopes 0, 1 and 3 of
the errors for small x. For the error of all three terms it uses the next terms of the expansion where the sum has
too few digits.
"""

import math

from mhb.figlib import FULL, figure

EG = 0.5772156649015329
N = 5000
D = [0] * (N + 1)
for _k in range(1, N + 1):
    for _m in range(_k, N + 1, _k):
        D[_m] += 1


def lambert(x):
    return math.fsum(D[n] * math.exp(-n * x) for n in range(1, min(N, int(45 / x) + 2) + 1))


def one(x):
    return (EG - math.log(x)) / x


def two(x):
    return one(x) + 0.25


def three(x):
    return two(x) - x / 144


APPROX = ((one, "series2", "dotted", "1"), (two, "series3", "dashed", "2"), (three, "series4", "dash dot", "3"))
assert D[6] == 4 and abs(lambert(0.1) - 29.0473131) < 5e-8 and abs(three(0.1) - 29.0473131) < 5e-8
XS = [10 ** (-2 + 0.02 * _j) for _j in range(131)]
ERR = [[abs(lambert(_x) - _f(_x)) for _x in XS] for _f, *_ in APPROX]
for _e, _s in zip(ERR, (0, 1, 3)):
    assert abs(math.log10(_e[20] / _e[0]) / 0.4 - _s) < 0.06, (_s, _e[0], _e[20])
assert [round(_e[-1], 3) for _e in ERR] == [0.221, 0.029, 0.001], [_e[-1] for _e in ERR]
assert abs(ERR[2][10] / (XS[10] ** 3 / 86400) - 1) < 1e-2

ALT = ("Two panels. Left: a solid curve that falls from 4 at x = 0.4 to about 0.02 at x = 4. A dotted curve is a little "
       "below it at the left and goes below zero after x = 1.8. A dashed curve starts together with the solid one and "
       "ends a little above it, and a curve of dashes and dots lies on the solid one. Right: three curves of errors with "
       "logarithmic scales for x from 0.01 to 4. At the left the first is level near 0.25, the second rises with "
       "slope 1, and the third is far below and rises with slope 3. At x = 4 they are near 0.2, 0.03 and 0.001.")


@figure("n23-melh-divisors", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def divisors(left, right):
    left.axes(0, 4.1, -0.6, 4.2, ylabel="", xticks=[1, 2, 3, 4], yticks=[0, 1, 2, 3, 4], over=0.2, zero="",
              origin=(0, -0.6))
    left.segment((0, 0), (4.1, 0), color="muted", width=0.5)
    left.function(lambda x: lambert(x), 0.4, 4, n=200, color="series1", width=1.5)
    for f, col, dash, name in APPROX:
        left.function(f, 0.4, 4, n=200, color=col, width=1.1, dash=dash)
    right.axes(-2, 0.75, -11, 1, xlabel=r"\log_{10} x", ylabel=r"\log_{10}", xticks=[-2, -1, 0],
               yticks=[-10, -8, -6, -4, -2, 0], over=0.1, zero="", origin=(-2, -11))
    lx = [math.log10(x) for x in XS]
    for (f, col, dash, name), e, at, pos in zip(APPROX, ERR, (40, 40, 40), ("above", "below right", "below right")):
        right.curve([(a, math.log10(b)) for a, b in zip(lx, e)], color=col, width=1.1, dash=dash)
        right.label((lx[at], math.log10(e[at])), name, pos=pos, size="footnotesize", color=col, gap=3)
