"""G9, Chapter 2, fig:trnv-extension. A push that is switched off near a closed set.

X = [0, 4], Z = {0}, C = [0, 1.4], f(x) = 0.3 (x - 0.7)(x - 2.9)^2, s = -0.3. The factor gamma is 0 for x <= 1.5 and 1 for
x >= 2.8. The program checks that f has a simple zero at 0.7 and a double zero at 2.9, and that g = f + s gamma^2 has
three zeros, all with g' != 0, and equals f for x <= 1.5.
"""

import numpy as np

from mhb.figlib import FULL, figure

XS = np.linspace(0, 4, 401)


def f(x):
    return 0.3 * (x - 0.7) * (x - 2.9) ** 2


def bump(t):
    return np.where(t > 0, np.exp(-1 / np.maximum(t, 1e-9)), 0.0)


def gamma(x):
    t = (np.asarray(x, float) - 1.5) / 1.3
    return bump(t) / (bump(t) + bump(1 - t))


def g(x):
    return f(x) - 0.3 * gamma(x) ** 2


def slope(h, x):
    return (h(x + 1e-6) - h(x - 1e-6)) / 2e-6


assert abs(f(0.7)) < 1e-12 and abs(slope(f, 0.7)) > 1 and abs(f(2.9)) < 1e-12 and abs(slope(f, 2.9)) < 1e-6
GX = np.linspace(0, 4, 40000)
ROOTS = GX[:-1][np.diff(np.sign(g(GX))) != 0]
assert len(ROOTS) == 3 and all(abs(slope(g, x)) > 0.2 for x in ROOTS)
assert np.array_equal(g(GX[GX <= 1.5]), f(GX[GX <= 1.5]))

ALT = ("Three graphs over the same interval, whose left part is marked C. In the first, a curve crosses the level zero in C and "
       "touches it once further to the right. In the second, a curve is zero over C and rises to 1. In the third, the curve "
       "is unchanged over C, and to the right it dips below zero and crosses the level at two points.")


@figure("g9-trnv-extension", size=(FULL, 1.75), panels=3, alt=ALT)
def extension(a, b, c):
    for ax in (a, b, c):
        ax.view(-0.25, 4.25, -1.95, 1.75)
        ax.segment((0, 0), (4, 0), color="muted", width=0.7)
        ax.segment((0, 0), (1.4, 0), color="series2", width=3.0)
        ax.label((0.95, 0), "C", pos="below", color="series2", gap=5)
    a.curve(list(zip(XS, f(XS))), color="series1")
    a.point((0.7, 0), color="ink")
    a.point((2.9, 0), color="ink")
    a.label((3.72, f(3.72)), "f", pos="left", color="series1", gap=6)
    b.curve(list(zip(XS, gamma(XS))), color="series4")
    b.segment((0, 1), (2.5, 1), color="muted", width=0.5, dash="dashed")
    b.label((0, 1), "1", pos="above right", size="footnotesize")
    b.label((3.5, 1), r"\gamma", pos="above", color="series4", gap=4)
    late = XS[XS >= 1.8]
    c.path(list(zip(late, f(late))), color="muted", width=0.8, dash="dashed")
    c.curve(list(zip(XS, g(XS))), color="series1")
    for x in ROOTS:
        c.point((x, 0), color="ink")
    c.label((2.75, -0.3), "g", pos="below", color="series1", gap=5)
