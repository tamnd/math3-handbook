"""F8, Chapter 10, fig:morr-fibers. The real points of y^2 = x^3 - x over the line.

The program computes the fibers over x = -1/2, 1/2, 1 and 3/2: two points, none, one and two real points. It checks
that the drawn points satisfy the equation. The y axis is drawn at half of the scale of the x axis.
"""

from math import cos, pi, sqrt

from mhb.figlib import FULL, figure


def f(x):
    return x ** 3 - x


def fiber(x):
    v = f(x)
    return [] if v < 0 else [0.0] if v == 0 else [sqrt(v), -sqrt(v)]


FIB = {x: fiber(x) for x in (-0.5, 0.5, 1.0, 1.5)}
assert [len(FIB[x]) for x in (-0.5, 0.5, 1.0, 1.5)] == [2, 0, 1, 2]
assert all(abs(y * y - f(x)) < 1e-12 for x, ys in FIB.items() for y in ys)

N = 60
OVAL = [-0.5 - 0.5 * cos(pi * k / N) for k in range(N + 1)]
OVAL = [(x, sqrt(max(f(x), 0))) for x in OVAL]
OVAL = OVAL + [(x, -y) for x, y in reversed(OVAL)]
XMAX = 1.72
BR = [1 + (XMAX - 1) * (k / N) ** 2 for k in range(N + 1)]
BRANCH = [(x, -sqrt(max(f(x), 0))) for x in reversed(BR)] + [(x, sqrt(max(f(x), 0))) for x in BR]
LINE, S = -1.4, 0.5       # the place of the line, and the scale of the y axis

ALT = ("Above: a closed oval and an open branch to the right of it. Below: a horizontal line with four marked points. "
       "Dashed vertical lines go from the points -1/2, 1 and 3/2 to two, one and two dots of the curve. Above the "
       "point 1/2, which is hollow, there is no dot.")


@figure("f8-morr-fibers", size=(FULL * 0.72, 2.5), alt=ALT)
def fibers(c):
    c.curve([(x, S * y) for x, y in OVAL], color="accent", width=1.3)
    c.curve([(x, S * y) for x, y in BRANCH], color="accent", width=1.3)
    c.segment((-1.5, LINE), (2.1, LINE), color="ink", width=0.9)
    names = {-0.5: r"-\frac{1}{2}", 0.5: r"\frac{1}{2}", 1.0: "1", 1.5: r"\frac{3}{2}"}
    for x, ys in FIB.items():
        if ys:
            c.segment((x, LINE), (x, S * max(ys)), color="muted", width=0.6, dash="dashed")
        for y in ys:
            c.point((x, S * y), r=2.3)
        c.point((x, LINE), r=2.1, hollow=not ys)
        c.label((x, LINE), names[x], pos="below", size="footnotesize", gap=4)
    c.label((2.1, LINE), "x", pos="right", size="small", gap=3)
    c.label((-1.0, 0.2), "X", pos="left", color="accent", gap=5)
